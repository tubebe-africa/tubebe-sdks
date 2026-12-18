// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Retry-After pacing (control CC-21). A 429 asks the client to wait before it sends anything more to Tubebe, not only
// before it retries the refused call. pacedFetch wraps the transport of a connector's Tubebe client: after any 429 it
// holds every request, whatever its path, until the Retry-After has passed (seconds or an HTTP date; 1 s when absent;
// at most RETRY_AFTER_CAP_SECONDS, so a wrong header cannot stall a connector for hours).
//
// The same rule as the Tubebe connector kit (connectors/kit/src/pace.ts). Found by the ERPNext certification run 5, 2026-12-08: a 429 on PATCH /offers/{id} was followed 13 ms later by the
// pass's closing PATCH /connections/{id} (the sync report) — one request before Retry-After expired, CC-21 failed.

export const RETRY_AFTER_CAP_SECONDS = 300;

/** Seconds to wait from a Retry-After header: delay-seconds or an HTTP date; undefined when absent or unreadable. */
export function retryAfterSeconds(value: string | null | undefined, now: number = Date.now()): number | undefined {
  if (value === null || value === undefined) return undefined;
  const s = value.trim();
  if (s === "") return undefined;
  if (/^\d+(\.\d+)?$/.test(s)) return Number(s);
  const at = Date.parse(s);
  if (Number.isNaN(at)) return undefined;
  return Math.max(0, (at - now) / 1000);
}

export interface PaceOptions {
  /** The clock, in milliseconds (tests move it). */
  now?: () => number;
  /** How to wait (tests record the waits instead). */
  sleep?: (ms: number) => Promise<void>;
  log?: (message: string) => void;
}

/** A fetch that sends nothing to Tubebe until the Retry-After of the last 429 has passed. */
export function pacedFetch(send: (input: Request) => Promise<Response>, o: PaceOptions = {}): (input: Request) => Promise<Response> {
  const now = o.now ?? (() => Date.now());
  const sleep = o.sleep ?? ((ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms)));
  const log = o.log ?? (() => {});
  let notBefore = 0;
  return async (input: Request) => {
    const wait = notBefore - now();
    if (wait > 0) await sleep(wait);
    const response = await send(input);
    if (response.status === 429) {
      const t = now();
      const seconds = Math.min(RETRY_AFTER_CAP_SECONDS, retryAfterSeconds(response.headers.get("Retry-After"), t) ?? 1);
      notBefore = Math.max(notBefore, t + seconds * 1000);
      log(`Tubebe asked the connector to slow down (429): nothing is sent for ${seconds} s`);
    }
    return response;
  };
}
