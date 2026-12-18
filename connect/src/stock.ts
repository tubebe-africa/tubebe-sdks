// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The stock of record per outlet. A connector writes stock for an outlet ONLY when that outlet's stock of record is
// this connection's system, as the outlet itself says (Location.stock_of_record and stock_of_record_config): set by an
// audited stock-authority switch, never inferred from the fact that a system is connected. Tubebe enforces the same
// rule (409 stock_of_record_external or not_the_authority); checking first keeps a connector from sending what will be
// refused, and tells it why.

import type { Location } from "./gateway.ts";

export type AuthorityDecision = { authoritative: true } | { authoritative: false; why: string };

/** Whether this connection may write the outlet's stock now. */
export function stockAuthority(location: Location, connectionId: string): AuthorityDecision {
  const sor = location.stock_of_record;
  if (sor === undefined) return { authoritative: false, why: "the outlet does not show its stock of record (the connector kit is off for its organisation, or it is not yours): Tubebe is its stock of record" };
  if (sor !== "external") return { authoritative: false, why: "Tubebe's ledger is the outlet's stock of record" };
  if (location.stock_of_record_status === "switching") return { authoritative: false, why: "the outlet's stock of record is being switched" };
  const cfg = location.stock_of_record_config;
  if (!cfg || cfg.connection_id !== connectionId) return { authoritative: false, why: `the outlet's stock of record is another connection (${cfg?.connection_id ?? "none"})` };
  return { authoritative: true };
}

/** Whether a balance read from Tubebe may be shown or used as available stock (never when stale or unknown). */
export function usableBalance(item: { freshness?: string }): boolean {
  return item.freshness === undefined || item.freshness === "live" || item.freshness === "synced";
}
