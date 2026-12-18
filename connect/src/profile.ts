// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// The partner profile as the mapping engine applies it, the same rule as the Go one (internal/connectkit/profile,
// Profile.Engine): the profile's code-list overrides for this template, then its header codes, unit codes (list
// unit) and reason codes (list reason), each only for a code list the template has and lets a profile override; and the
// parties' individual_name_consent flags.
// Lists the template does not have are left out: one profile serves every template of the connection.

import type { Profile } from "./mapping/engine.ts";
import type { Template } from "./mapping/template.ts";

/** The partner profile content, as GET /connections/{id}/partner-profile returns it in `profile`. */
export interface PartnerProfileContent {
  code_lists?: Record<string, Record<string, Record<string, string>>>;
  unit_codes?: Record<string, string>;
  reason_codes?: Record<string, string>;
  header_codes?: Record<string, Record<string, string>>;
  /** Cross-references of parties; individual_name_consent is the organisation's consent flag for a sole trader. */
  parties?: { partner_ref: string; tubebe_id?: string; gln?: string; note?: string; individual_name_consent?: boolean }[];
}

export function engineProfile(p: PartnerProfileContent, t: Template): Profile {
  const lists: Record<string, Record<string, string>> = {};
  const put = (list: string, entries: Record<string, string> | undefined): void => {
    const cl = t.codeLists[list];
    if (!cl || !cl.overridable || !entries || Object.keys(entries).length === 0 || lists[list]) return;
    lists[list] = entries;
  };
  for (const [list, entries] of Object.entries(p.code_lists?.[t.id] ?? {})) put(list, entries);
  for (const [list, entries] of Object.entries(p.header_codes ?? {})) put(list, entries);
  put("unit", p.unit_codes);
  put("reason", p.reason_codes);
  const out: Profile = { code_lists: lists };
  // The parties' consent flags (the C3-name rule); when two entries name one party, a false one wins.
  for (const r of p.parties ?? []) {
    if (typeof r.individual_name_consent !== "boolean" || !r.tubebe_id) continue;
    const seen = out.individual_name_consent ??= {};
    const prev = seen[r.tubebe_id];
    seen[r.tubebe_id] = r.individual_name_consent && (prev === undefined || prev);
  }
  return out;
}
