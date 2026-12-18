# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The SDK's manifest rules accept every manifest Tubebe has released and refuse a hand-written status (B1)."""

import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from tubebe_connect import validate_manifest  # noqa: E402

# The tests that read the platform's connector templates, catalogue and test data run in the Tubebe platform repository
# only; in the public SDK repository they are skipped.
PLATFORM_ONLY = unittest.skipUnless(
    os.path.isdir(os.path.join(os.path.dirname(__file__), "..", "..", "..", "internal", "connectkit")),
    "needs the Tubebe platform repository's connector test data")

DIR = os.path.join(os.path.dirname(__file__), "..", "..", "..", "internal", "connectkit", "catalogue", "connectors")


def released() -> list[tuple[str, dict]]:
    out = []
    for c in sorted(os.listdir(DIR)):
        d = os.path.join(DIR, c)
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                with open(os.path.join(d, f), encoding="utf-8") as fh:
                    out.append((f"{c}/{f}", json.load(fh)))
    return out


@PLATFORM_ONLY
class ReleasedManifests(unittest.TestCase):
    def test_all_pass(self) -> None:
        all_ = released()
        # Ten connectors; each release (1.0.0, 1.0.1, ...) keeps its own manifest file.
        self.assertEqual(len({name.split("/")[0] for name, _ in all_}), 10)
        self.assertGreaterEqual(len(all_), 10)
        for name, m in all_:
            self.assertEqual(validate_manifest(m), [], name)

    def test_status_is_tubebes(self) -> None:
        _, m = released()[0]
        r = m["readiness"]
        codes = lambda x: [c for _, c in validate_manifest(x)]  # noqa: E731
        self.assertIn("computed_by_tubebe", codes({**m, "readiness": {**r, "label": "Certified"}}))
        self.assertIn("derived_not_declared", codes({**m, "readiness": {**r, "state": "certified"}}))
        self.assertIn("must_be_tested_by_tubebe", codes({**m, "assurance": "certified"}))
        self.assertIn("needs_customer_system_run", codes({**m, "readiness": {**r, "state": "live_validated"}}))


    def test_scopes(self) -> None:
        _, m = released()[0]
        codes = lambda sc: [c for _, c in validate_manifest({**m, "scopes": sc})]  # noqa: E731
        self.assertEqual(codes(["events:read", "orders:write"]), [])
        self.assertIn("must_be_a_scope", codes(["orders:admin"]))
        self.assertIn("must_be_sorted_and_unique", codes(["orders:write", "events:read"]))
        self.assertIn("must_be_sorted_and_unique", codes(["events:read", "events:read"]))
        self.assertIn("must_be_a_list", codes("orders:read"))


if __name__ == "__main__":
    unittest.main()
