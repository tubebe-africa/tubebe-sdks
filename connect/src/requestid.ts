// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Control CC-07 (docs/governance/api-certification-controls.md): a connector branches on a problem's `code`, never on
// its `title` or `detail`, and records the `X-Request-Id` of every answer that is not a success, so the business and
// Tubebe support can trace the call. Found missing by the ERPNext certification run 7 (2026-12-09, 1.0.5): the
// connector's log showed the problem but not the request it answered.
//
// The same rule is in the connector kit (connectors/kit/src/requestid.ts) and tubebe-connect for Python (Gateway).

/** An X-Request-Id as it may appear in a log line: Tubebe's IDs and harness IDs only, anything else is not echoed. */
const SAFE_ID = /^[A-Za-z0-9._:-]{1,128}$/;

/** A problem code as it may appear in a log line (the contract's codes are lower snake case). */
const SAFE_CODE = /^[a-z0-9_]{1,64}$/;

function safeId(id: string | null | undefined): string {
  if (!id) return "none";
  return SAFE_ID.test(id) ? id : "unreadable";
}

/** " (X-Request-Id <id>)", or "" when the answer carried none: added to the messages a Tubebe problem becomes. */
export function requestRef(id: string | null | undefined): string {
  return id ? ` (X-Request-Id ${safeId(id)})` : "";
}

/** One log line for an answer: status, the problem's code, method, path (no query) and X-Request-Id. */
export async function answerLine(input: Request, response: Response): Promise<string> {
  let code = `http_${response.status}`;
  if (/json/i.test(response.headers.get("Content-Type") ?? "")) {
    try {
      const body = (await response.clone().json()) as { code?: unknown } | null;
      if (typeof body?.code === "string" && SAFE_CODE.test(body.code)) code = body.code;
    } catch {
      // not a problem document: the status is enough
    }
  }
  return `Tubebe answered ${response.status} ${code} to ${input.method} ${new URL(input.url).pathname} (X-Request-Id ${safeId(response.headers.get("X-Request-Id"))})`;
}

/** A fetch that logs one line (answerLine) for every Tubebe answer of 400 or more, then hands the answer on unchanged. */
export function loggedFetch(send: (input: Request) => Promise<Response>, log: (message: string) => void): (input: Request) => Promise<Response> {
  return async (input: Request) => {
    const response = await send(input);
    if (response.status >= 400) log(await answerLine(input, response));
    return response;
  };
}
