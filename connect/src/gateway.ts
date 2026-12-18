// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The connector's side of the public contract: @tubebe/sdk with the connector rules on top.
//
//   - every write carries `Tubebe-Connection` (the object records its origin) and a derived `Idempotency-Key`;
//   - the connector runs only where the connector kit is on: GET /connections/{id} answers 404 while it is off for the
//     organisation, and the connector stops (gate);
//   - problems are classified: transient (network, 429, 5xx except not_configured) are retried by the runner; 401 stops
//     the connector; any other 4xx becomes an integration exception with Tubebe's code kept as source_code.
//
// Only /v1 operations of the public contract are used: a connector has no access a customer's own client lacks.

import { ApiError, NetworkError, Tubebe, type Schemas, type TubebeOptions } from "./sdk.ts";
import { ConnectorStopped, IntegrationProblem, TransientProblem, type ExceptionCode } from "./errors.ts";
import { pacedFetch } from "./pace.ts";
import { loggedFetch, requestRef } from "./requestid.ts";

export type { Schemas };
export type Order = Schemas["Order"];
export type Product = Schemas["Product"];
export type Invoice = Schemas["Invoice"];
export type Shipment = Schemas["Shipment"];
export type Delivery = Schemas["Delivery"];
export type Location = Schemas["Location"];
export type TubebeEvent = Schemas["Event"];
export type Connection = Schemas["Connection"];

export interface WriteOptions {
  idempotencyKey: string;
}

const CON_ID = /^con_[0-9A-HJKMNP-TV-Z]{26}$/;

/** What a failed call becomes: transient (retried), stopped (401), or an integration exception filed against Tubebe. */
export function classify(err: unknown, what: string, notFound: ExceptionCode = "other"): never {
  if (err instanceof NetworkError) throw new TransientProblem(`${what}: ${err.message}`, { source: "tubebe", cause: err });
  if (err instanceof ApiError) {
    // CC-07: every message a Tubebe problem becomes names the request it answered (requestid.ts)
    const ref = requestRef(err.requestId);
    if (err.status === 429 || (err.status >= 500 && err.code !== "not_configured")) {
      throw new TransientProblem(`${what}${ref}: ${err.message}`, { source: "tubebe", sourceCode: err.code, ...(err.retryAfter !== undefined ? { retryAfterSeconds: err.retryAfter } : {}), cause: err });
    }
    if (err.status === 401) throw new ConnectorStopped("auth_failed", `${what}${ref}: Tubebe refused the connector's credentials (401 ${err.code})`);
    if (err.code === "connection_contained") throw new ConnectorStopped("connection_contained", `${what}${ref}: the connection is contained by Tubebe security`);
    if (err.code === "probation_rate_limited") throw new TransientProblem(`${what}${ref}: ${err.message}`, { source: "tubebe", sourceCode: err.code, cause: err });
    // The organisation's spending cap is reached in pause mode: nothing was written; hold the item and send it again.
    if (err.code === "spending_cap_reached") throw new TransientProblem(`${what}${ref}: ${err.message}`, { source: "tubebe", sourceCode: err.code, held: true, cause: err });
    let code: ExceptionCode = "other";
    if (err.code === "duplicate_number" || err.code === "duplicate_sku") code = "duplicate_document";
    else if (err.code === "price_change_not_supported") code = "price_change_not_supported";
    else if (err.status === 409) code = "state_conflict";
    else if (err.status === 404) code = notFound;
    const fields = err.errors.map((e) => `${e.field} ${e.code}${e.detail ? ` (${e.detail})` : ""}`).join("; ");
    throw new IntegrationProblem({
      code,
      stage: "apply",
      source: "tubebe",
      sourceCode: err.code,
      detail: `${what}${ref}: Tubebe answered ${err.status} ${err.code}${err.detail ? `: ${err.detail}` : ""}${fields ? `. Fields: ${fields}` : ""}`.slice(0, 1000),
    });
  }
  throw err;
}

export class TubebeGateway {
  readonly api: Tubebe;
  readonly connectionId: string;

  constructor(options: TubebeOptions & { connectionId: string; api?: Tubebe; log?: (message: string) => void }) {
    const { connectionId, api, log, ...sdk } = options;
    if (!CON_ID.test(connectionId)) throw new ConnectorStopped("not_configured", `connection_id must be a con_ ID (GET /connections), not ${JSON.stringify(connectionId)}`);
    this.connectionId = connectionId;
    // Every call names the connection (Tubebe-Connection), reads included: Tubebe meters a connector's own traffic apart
    // from the business's application calls, the same for every publisher's connector.
    // After a 429 nothing at all is sent until its Retry-After has passed (CC-21; pace.ts).
    // Every answer of 400 or more is logged with its X-Request-Id (CC-07; requestid.ts), the connector's log by default.
    const say = log ?? ((m: string) => console.log(m));
    const send = loggedFetch(pacedFetch(sdk.fetch ?? ((input: Request) => globalThis.fetch(input)), { log: say }), say);
    this.api = api ?? new Tubebe({
      ...sdk,
      userAgent: `tubebe-connect${sdk.userAgent ? ` ${sdk.userAgent}` : ""}`,
      fetch: (input: Request) => {
        if (!input.headers.has("Tubebe-Connection")) input.headers.set("Tubebe-Connection", connectionId);
        return send(input);
      },
    });
  }

  /** The headers of a write through this connection. */
  writeHeaders(o: WriteOptions): Record<string, string> {
    return { "Tubebe-Connection": this.connectionId, "Idempotency-Key": o.idempotencyKey };
  }

  /** Runs one call and classifies its failure (see classify). */
  async call<T>(what: string, fn: () => Promise<{ data: T }>, notFound: ExceptionCode = "other"): Promise<T> {
    try {
      return (await fn()).data;
    } catch (err) {
      return classify(err, what, notFound);
    }
  }

  /**
   * The gate: the connection must exist, be the organisation's own and not be disabled, and the connector kit must be
   * on for the organisation. A 404 is the kit being off (or an unknown connection): the connector stops.
   */
  async gate(): Promise<Connection> {
    try {
      const { data } = await this.api.GET("/connections/{connection_id}", { params: { path: { connection_id: this.connectionId } } });
      if (data.status === "disabled") throw new ConnectorStopped("connection_disabled", `connection ${this.connectionId} is disabled (${data.disabled_reason ?? "no reason given"}): the connector stops`);
      if (data.contained_at) throw new ConnectorStopped("connection_contained", `connection ${this.connectionId} is contained by Tubebe security (since ${data.contained_at}): the connector stops`);
      return data;
    } catch (err) {
      if (err instanceof ApiError && err.status === 404) {
        throw new ConnectorStopped("kit_disabled", `GET /connections/${this.connectionId} answered 404: the connector kit is off for this organisation, or the connection is not yours. The connector does not run.`);
      }
      if (err instanceof ConnectorStopped) throw err;
      return classify(err, "GET /connections/{id}");
    }
  }

  /** Records a sync on the connection; with its duration, Tubebe measures the connection's latency and uptime. */
  async reportSync(status: "succeeded" | "partial" | "failed", at = new Date(), latencyMs?: number): Promise<void> {
    const body: Schemas["ConnectionUpdate"] = { last_sync_at: at.toISOString(), last_sync_status: status };
    if (latencyMs !== undefined) body.last_sync_latency_ms = Math.max(0, Math.min(86_400_000, Math.round(latencyMs)));
    await this.call("PATCH /connections/{id}", () =>
      this.api.PATCH("/connections/{connection_id}", { params: { path: { connection_id: this.connectionId } }, body, headers: { "Tubebe-Connection": this.connectionId } }));
  }

  /** What this connection does, declared and measured (GET /connections/{id}/capabilities). */
  capabilities(): Promise<Schemas["ConnectionCapabilities"]> {
    return this.call("GET /connections/{id}/capabilities", () =>
      this.api.GET("/connections/{connection_id}/capabilities", { params: { path: { connection_id: this.connectionId } } }));
  }

  async eventsPage(cursor: string | undefined, limit = 100): Promise<{ data: TubebeEvent[]; next_cursor: string | null; has_more: boolean }> {
    const page = await this.call("GET /events", () => this.api.GET("/events", { params: { query: { limit, ...(cursor ? { cursor } : {}) } } }));
    return { data: page.data, next_cursor: page.next_cursor ?? null, has_more: page.has_more };
  }

  getEvent(id: string): Promise<TubebeEvent> {
    return this.call(`GET /events/${id}`, () => this.api.GET("/events/{event_id}", { params: { path: { event_id: id } } }));
  }

  me(): Promise<Schemas["Organization"]> {
    return this.call("GET /organizations/me", () => this.api.GET("/organizations/me"));
  }

  getLocation(id: string): Promise<Location> {
    return this.call(`GET /locations/${id}`, () => this.api.GET("/locations/{location_id}", { params: { path: { location_id: id } } }));
  }

  getOrder(id: string): Promise<Order> {
    return this.call(`GET /orders/${id}`, () => this.api.GET("/orders/{order_id}", { params: { path: { order_id: id } } }), "order_not_found");
  }

  getProduct(id: string): Promise<Product> {
    return this.call(`GET /products/${id}`, () => this.api.GET("/products/{product_id}", { params: { path: { product_id: id } } }));
  }

  getInvoice(id: string): Promise<Invoice> {
    return this.call(`GET /invoices/${id}`, () => this.api.GET("/invoices/{invoice_id}", { params: { path: { invoice_id: id } } }));
  }

  getShipment(id: string): Promise<Shipment> {
    return this.call(`GET /shipments/${id}`, () => this.api.GET("/shipments/{shipment_id}", { params: { path: { shipment_id: id } } }));
  }

  getDelivery(id: string): Promise<Delivery> {
    return this.call(`GET /deliveries/${id}`, () => this.api.GET("/deliveries/{delivery_id}", { params: { path: { delivery_id: id } } }));
  }

  createOrder(body: Schemas["OrderCreate"], o: WriteOptions): Promise<Order> {
    return this.call("POST /orders", () => this.api.POST("/orders", { body, headers: this.writeHeaders(o) }));
  }

  acceptOrder(id: string, body: Schemas["OrderAccept"], o: WriteOptions): Promise<Order> {
    return this.call(`POST /orders/${id}/accept`, () => this.api.POST("/orders/{order_id}/accept", { params: { path: { order_id: id } }, body, headers: this.writeHeaders(o) }), "order_not_found");
  }

  rejectOrder(id: string, body: Schemas["OrderReject"], o: WriteOptions): Promise<Order> {
    return this.call(`POST /orders/${id}/reject`, () => this.api.POST("/orders/{order_id}/reject", { params: { path: { order_id: id } }, body, headers: this.writeHeaders(o) }), "order_not_found");
  }

  cancelOrder(id: string, body: Schemas["OrderCancel"], o: WriteOptions): Promise<Order> {
    return this.call(`POST /orders/${id}/cancel`, () => this.api.POST("/orders/{order_id}/cancel", { params: { path: { order_id: id } }, body, headers: this.writeHeaders(o) }), "order_not_found");
  }

  productBatch(body: Schemas["ProductBatch"], o: WriteOptions): Promise<Schemas["ProductBatchResult"]> {
    return this.call("POST /products/batches", () => this.api.POST("/products/batches", { body, headers: this.writeHeaders(o) }));
  }

  offerBatch(body: Schemas["OfferBatch"], o: WriteOptions): Promise<Schemas["OfferBatchResult"]> {
    return this.call("POST /offers/batches", () => this.api.POST("/offers/batches", { body, headers: this.writeHeaders(o) }));
  }

  createShipment(body: Schemas["ShipmentCreate"], o: WriteOptions): Promise<Shipment> {
    return this.call("POST /shipments", () => this.api.POST("/shipments", { body, headers: this.writeHeaders(o) }));
  }

  dispatchShipment(id: string, body: Schemas["ShipmentDispatch"], o: WriteOptions): Promise<Shipment> {
    return this.call(`POST /shipments/${id}/dispatch`, () => this.api.POST("/shipments/{shipment_id}/dispatch", { params: { path: { shipment_id: id } }, body, headers: this.writeHeaders(o) }));
  }

  movementBatch(body: Schemas["StockMovementBatch"], o: WriteOptions): Promise<Schemas["StockMovementBatchResult"]> {
    return this.call("POST /inventory/movement-batches", () => this.api.POST("/inventory/movement-batches", { body, headers: this.writeHeaders(o) }));
  }

  /** The opening balances of a stock-authority switch to this connection (its snapshot of the outlet). */
  openingBalances(switchId: string, body: Schemas["StockAuthorityOpeningBalances"], o: WriteOptions): Promise<Schemas["StockAuthoritySwitch"]> {
    return this.call(`POST /stock-authority-switches/${switchId}/opening-balances`, () =>
      this.api.POST("/stock-authority-switches/{switch_id}/opening-balances", { params: { path: { switch_id: switchId } }, body, headers: this.writeHeaders(o) }));
  }

  recordMessage(body: Schemas["IntegrationMessageCreate"], o: WriteOptions): Promise<Schemas["IntegrationMessage"]> {
    return this.call("POST /integration-messages", () => this.api.POST("/integration-messages", { body, headers: { "Idempotency-Key": o.idempotencyKey } }));
  }

  recordAttempt(messageId: string, body: Schemas["IntegrationMessageAttemptCreate"], o: WriteOptions): Promise<Schemas["IntegrationMessage"]> {
    return this.call(`POST /integration-messages/${messageId}/attempts`, () =>
      this.api.POST("/integration-messages/{message_id}/attempts", { params: { path: { message_id: messageId } }, body, headers: { "Idempotency-Key": o.idempotencyKey } }));
  }

  /** Messages of this connection in one state (for example replay_requested), one page. */
  async messagesInState(state: NonNullable<Schemas["IntegrationMessage"]["state"]>, limit = 100): Promise<Schemas["IntegrationMessage"][]> {
    const page = await this.call("GET /integration-messages", () =>
      this.api.GET("/integration-messages", { params: { query: { connection_id: this.connectionId, state, limit } } }));
    return page.data;
  }

  reportException(body: Schemas["IntegrationExceptionReport"], o: WriteOptions): Promise<Schemas["IntegrationException"]> {
    return this.call("POST /integration-exceptions", () => this.api.POST("/integration-exceptions", { body, headers: this.writeHeaders(o) }));
  }

  /** This connection's current partner profile (version 0, empty, before the first save). */
  partnerProfile(): Promise<Schemas["ConnectionPartnerProfile"]> {
    return this.call("GET /connections/{id}/partner-profile", () =>
      this.api.GET("/connections/{connection_id}/partner-profile", { params: { path: { connection_id: this.connectionId } } }));
  }

  /** The next control numbers of one of the profile's sequences, allocated by Tubebe (never twice). */
  controlNumbers(kind: string, count: number, o: WriteOptions): Promise<Schemas["ControlNumbers"]> {
    return this.call("POST /connections/{id}/control-numbers", () =>
      this.api.POST("/connections/{connection_id}/control-numbers", {
        params: { path: { connection_id: this.connectionId } },
        body: { kind, count },
        headers: { "Idempotency-Key": o.idempotencyKey },
      }));
  }
}
