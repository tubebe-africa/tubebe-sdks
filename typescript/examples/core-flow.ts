// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
/**
 * The sandbox core flow with the TypeScript SDK: a supplier, a buyer and a carrier take one order from product to
 * issued invoice, with an electronic proof of delivery on the way (the same flow as the platform's smoke_flow.py).
 *
 * Creates synthetic data in the SANDBOX. It refuses any other environment. Needs three sandbox clients, one per role,
 * from the environment:
 *
 *   TUBEBE_SUPPLIER_CLIENT_ID / TUBEBE_SUPPLIER_CLIENT_SECRET
 *   TUBEBE_BUYER_CLIENT_ID    / TUBEBE_BUYER_CLIENT_SECRET
 *   TUBEBE_CARRIER_CLIENT_ID  / TUBEBE_CARRIER_CLIENT_SECRET
 *
 *   node examples/core-flow.ts          (Node 22.18+ runs TypeScript directly; from typescript/ after npm ci)
 *
 * TUBEBE_BASE_URL and TUBEBE_TOKEN_URL may point it at a mock server instead (never at production).
 */
import { Tubebe, isApiError, wasReplayed } from "../src/index.ts";

function role(name: "SUPPLIER" | "BUYER" | "CARRIER"): Tubebe {
  const clientId = process.env[`TUBEBE_${name}_CLIENT_ID`];
  const clientSecret = process.env[`TUBEBE_${name}_CLIENT_SECRET`];
  if (!clientId || !clientSecret) throw new Error(`set TUBEBE_${name}_CLIENT_ID and TUBEBE_${name}_CLIENT_SECRET`);
  const baseUrl = process.env.TUBEBE_BASE_URL || undefined;
  if (baseUrl?.includes("api.tubebe.africa")) throw new Error("this example creates data: sandbox or a mock server only");
  return new Tubebe({ environment: "sandbox", clientId, clientSecret, baseUrl, tokenUrl: process.env.TUBEBE_TOKEN_URL || undefined, userAgent: "core-flow-example" });
}

const supplier = role("SUPPLIER");
const buyer = role("BUYER");
const carrier = role("CARRIER");
const money = (amount: string) => ({ amount, currency: "KES" });
const qty = (value: string) => ({ value, unit: "EA" });
const stamp = new Date().toISOString().replace(/\D/g, "").slice(0, 14);

const { data: s } = await supplier.GET("/organizations/me");
const { data: b } = await buyer.GET("/organizations/me");
const { data: c } = await carrier.GET("/organizations/me");
console.log(`supplier ${s.id}, buyer ${b.id}, carrier ${c.id}`);

// Supplier: a warehouse, a product and a price list entry.
const { data: warehouse } = await supplier.POST("/locations", { body: { name: `Example warehouse ${stamp}`, kind: "warehouse" } });
const { data: product } = await supplier.POST("/products", {
  body: { name: `Example maize flour ${stamp}`, sku: `EX-${stamp}`, base_unit: "EA", tax_code: "B" },
});
await supplier.POST("/offers", { body: { product_id: product.id, unit_price: money("90.00"), buyer_id: b.id } });

// Buyer: a shop, then the order. A retried POST with the same Idempotency-Key is replayed, never applied twice.
const { data: shop } = await buyer.POST("/locations", {
  body: { name: `Example shop ${stamp}`, kind: "store", geo: { lat: -1.2921, lng: 36.8219 } },
});
const orderKey = `example-order-${stamp}`;
const orderBody = {
  supplier_id: s.id,
  currency: "KES",
  ship_to_location_id: shop.id,
  number: `PO-${stamp}`,
  lines: [{ line_id: "1", product_id: product.id, quantity: qty("10") }],
};
const { data: order } = await buyer.POST("/orders", { body: orderBody, params: { header: { "Idempotency-Key": orderKey } } });
const again = await buyer.POST("/orders", { body: orderBody, params: { header: { "Idempotency-Key": orderKey } } });
console.log(`order ${order.id} total ${order.total?.amount}; repeated POST replayed: ${wasReplayed(again.response)}`);

// Supplier accepts and books the carrier.
const { data: accepted } = await supplier.POST("/orders/{order_id}/accept", {
  params: { path: { order_id: order.id } },
  body: { promised_delivery_date: "2030-01-15" },
});
const { data: shipment } = await supplier.POST("/shipments", {
  body: {
    order_ids: [order.id],
    carrier_id: c.id,
    origin_location_id: warehouse.id,
    destination_location_id: shop.id,
    number: `DES-${stamp}`,
    lines: [{ order_id: order.id, line_id: "1", quantity: qty("10") }],
  },
});

// Carrier dispatches; the buyer reads the delivery code and gives it to the driver; the carrier records the ePOD.
await carrier.POST("/shipments/{shipment_id}/dispatch", { params: { path: { shipment_id: shipment.id } } });
const { data: deliveryCode } = await buyer.GET("/shipments/{shipment_id}/delivery-code", { params: { path: { shipment_id: shipment.id } } });
const { data: delivery } = await carrier.POST("/deliveries", {
  body: { shipment_id: shipment.id, status: "completed", proof: { otp: deliveryCode.code, geo: { lat: -1.29215, lng: 36.82195 } } },
});
console.log(`delivery ${delivery.id}: otp verified ${delivery.proof?.otp_verified}`);

// Typed problem errors: the carrier may not see the order.
try {
  await carrier.GET("/orders/{order_id}", { params: { path: { order_id: order.id } } });
} catch (err) {
  if (isApiError(err, "not_found")) console.log(`carrier cannot see the order (${err.status} ${err.code})`);
  else throw err;
}

// Supplier invoices the delivered goods and issues the invoice (KRA eTIMS validation is asynchronous: 202).
const { data: invoice } = await supplier.POST("/invoices", {
  body: {
    buyer_id: b.id,
    currency: "KES",
    number: `INV-${stamp}`,
    order_ids: [order.id],
    delivery_ids: [delivery.id],
    lines: [{ line_id: "1", product_id: product.id, order_id: order.id, order_line_id: "1", description: "Maize flour", quantity: qty("10"), unit_price: money("90.00") }],
  },
});
await supplier.POST("/invoices/{invoice_id}/issue", { params: { path: { invoice_id: invoice.id } } });
console.log(`invoice ${invoice.id}: total ${invoice.total?.amount} ${invoice.total?.currency}`);

// The trade, and its events, page by page.
if (accepted.trade_id) {
  const { data: trade } = await buyer.GET("/trades/{trade_id}", { params: { path: { trade_id: accepted.trade_id } } });
  console.log(`trade ${trade.id}: ${trade.status}`);
  const types = new Set<string>();
  for await (const event of supplier.paginate("/events", { params: { query: { trade_id: accepted.trade_id, limit: 100 } } })) types.add(event.type);
  console.log(`events: ${[...types].sort().join(", ")}`);
}
