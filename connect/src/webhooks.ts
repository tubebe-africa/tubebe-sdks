// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Webhooks wake the runner early; the /events log stays the source of truth (a missed webhook loses nothing, the next
// pass reads the log from its cursor). The signature check is @tubebe/sdk's: raw body, 5-minute tolerance,
// constant-time comparison, both v1 values during a secret rotation.

import { verifyWebhook, WebhookVerificationError, type ParsedEvent, type VerifyWebhookOptions } from "./sdk.ts";

export { verifyWebhook, WebhookVerificationError };
export type { ParsedEvent, VerifyWebhookOptions };

/**
 * A receiver for one endpoint: verifies each delivery, ignores events already seen (by ID; delivery is at least
 * once), and calls wake() so the runner runs a pass. It resolves to the HTTP status to answer: 204 accepted, 400
 * refused.
 */
export function webhookReceiver(options: { secrets: string[]; wake: (event: ParsedEvent) => void; seen?: Set<string>; verify?: VerifyWebhookOptions }) {
  const seen = options.seen ?? new Set<string>();
  return async (rawBody: string | Uint8Array, signatureHeader: string | null | undefined): Promise<{ status: 204 | 400; error?: string }> => {
    try {
      const event = await verifyWebhook(rawBody, signatureHeader, options.secrets, options.verify ?? {});
      if (!seen.has(event.id)) {
        seen.add(event.id);
        options.wake(event);
      }
      return { status: 204 };
    } catch (err) {
      if (err instanceof WebhookVerificationError) return { status: 400, error: err.message };
      throw err;
    }
  };
}
