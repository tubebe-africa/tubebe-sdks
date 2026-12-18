# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The Go engine's fixtures pass with the Python engine: one tree of fixtures, three engines."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from tubebe_connect.fixtures import run_dir  # noqa: E402

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
# The tests that read the platform's connector templates, catalogue and test data run in the Tubebe platform repository
# only; in the public SDK repository they are skipped.
PLATFORM_ONLY = unittest.skipUnless(
    os.path.isdir(os.path.join(os.path.dirname(__file__), "..", "..", "..", "internal", "connectkit")),
    "needs the Tubebe platform repository's connector test data")

TREES = [os.path.join(REPO, "internal", "connectkit", "mapping", "testdata", "templates"),
         os.path.join(REPO, "internal", "connectkit", "templates")]


@PLATFORM_ONLY
class Conformance(unittest.TestCase):
    def test_trees(self) -> None:
        for root in TREES:
            reports = run_dir(root)
            if root == TREES[0]:
                self.assertTrue(reports and sum(len(r.fixtures) for r in reports) >= 8, "the Go engine's fixtures are found")
            for r in reports:
                self.assertTrue(r.passed, f"{r.dir}: " + "\n".join(r.failures))


if __name__ == "__main__":
    unittest.main()


class Hooks(unittest.TestCase):
    """The hooks the UBL renderings use, with the Go engine's results (internal/connectkit/mapping, TestHooks)."""

    def test_local_date(self) -> None:
        from tubebe_connect.mapping import local_date
        self.assertEqual(local_date(["2026-11-08T22:30:00Z", "Africa/Nairobi"], {}), "2026-11-09")
        self.assertEqual(local_date(["2026-11-08T22:30:00Z"], {"zone": "Africa/Nairobi"}), "2026-11-09")
        self.assertEqual(local_date(["2026-11-08T22:30:00Z", None], {"zone": "Europe/London"}), "2026-11-08")
        self.assertEqual(local_date(["2026-11-09T01:00:00+03:00", "America/New_York"], {"zone": "Africa/Nairobi"}), "2026-11-08")
        self.assertIsNone(local_date([None, "Africa/Nairobi"], {}))
        for bad in (["2026-11-08T22:30:00Z"], ["2026-11-08T22:30:00Z", "Mars/Olympus"], ["2026-11-08T22:30:00Z", "Local"],
                    ["2026-11-08", "Africa/Nairobi"], ["2026-11-08T22:30:00Z", "../../etc/passwd"]):
            with self.assertRaises(ValueError, msg=str(bad)):
                local_date(bad, {})

    def test_difference_if_present_and_lines(self) -> None:
        from tubebe_connect.mapping import JsonNumber, difference, if_present, number_lines, order_response_lines
        m = lambda a: {"amount": a, "currency": "KES"}  # noqa: E731
        q = lambda v: {"value": v, "unit": "CT"}  # noqa: E731
        self.assertEqual(difference([m("40174.00"), m("4024")], {}), m("36150.00"))
        self.assertEqual(difference([q("40"), q("38")], {"positive_only": True}), q("2"))
        self.assertIsNone(difference([q("40"), q("40")], {"positive_only": True}))
        with self.assertRaises(ValueError):
            difference([q("40"), {"value": "1", "unit": "EA"}], {})
        self.assertEqual(if_present(["0616"], {"value": "0160"}), "0160")
        self.assertIsNone(if_present([None], {"value": "0160"}))
        self.assertEqual(if_present(["129.45", "USD"], {}), "USD")
        with self.assertRaises(ValueError):
            if_present(["x"], {})
        doc = lambda state: {"state": state, "order": {"lines": [  # noqa: E731
            {"line_id": "1", "quantity": q("10"), "accepted_quantity": q("4")}, {"line_id": "2", "quantity": q("5")}]}}
        got, consumed = order_response_lines(doc("accepted"), {})
        self.assertEqual((got["outcome"], got["lines"][1]["accepted_quantity"], consumed), ("conditionally_accepted", q("5"), ["order.lines"]))
        got, _ = order_response_lines(doc("rejected"), {})
        self.assertEqual(got["outcome"], "rejected")
        self.assertNotIn("lines", got)
        with self.assertRaises(ValueError):
            order_response_lines(doc("pending"), {})
        got, _ = number_lines({"lines": [{}, {}]}, {})
        self.assertEqual(got["lines"][1]["position"], JsonNumber("2"))


class IndividualPartyConsent(unittest.TestCase):
    """The Go engine's TestIndividualPartyConsent, case for case: a sole trader (its name is C3) is rendered only with
    the partner profile's consent flag for that party; refused when the flag is false and when it is absent."""

    BUYER = "org_01JBUYR00000000000000000ZZ"

    def template(self, fields: str, extra: str = ""):
        from tubebe_connect.mapping import Engine
        return Engine().load('{"format": "tubebe.mapping/1", "id": "test/doc/out", "version": "1.0.0", '
                             '"canonical": {"document": "order", "triggers": ["order.created"]}, '
                             '"target": {"standard": "test", "document": "Doc"}' + extra + ', "fields": ' + fields + '}')

    def codes(self, fn) -> list[str]:
        from tubebe_connect.mapping import RefusedError
        try:
            fn()
        except RefusedError as e:
            return [f"{r.field}:{r.code}" for r in e.refusals]
        return []

    def test_consent(self) -> None:
        from tubebe_connect.mapping import Engine, individual_parties
        e = Engine()
        t = self.template('[{"target": "id", "source": "number", "disposition": "mapped", "class": "C2"},'
                          ' {"target": "buyer.name", "source": "buyer.legal_name", "disposition": "mapped", "class": "C2"},'
                          ' {"target": "buyer.pin", "source": "buyer.kra_pin", "disposition": "mapped", "class": "C2"},'
                          ' {"target": "buyer.tax_id", "source": "buyer_tax_id", "disposition": "mapped", "class": "C2"}]',
                          ', "ignore": [{"path": "buyer.id", "reason": "carried as a party"}]')
        b = self.BUYER
        sole = '{"number": "1", "buyer": {"id": "%s", "legal_name": "A. Mwangi", "kra_pin": "A000000000Z", "is_individual": true}}' % b
        by_pin = '{"number": "1", "buyer": {"id": "%s", "legal_name": "A. Mwangi", "kra_pin": "A000000000Z"}}' % b
        by_tax_id = '{"number": "1", "buyer_tax_id": "A000000000Z", "buyer": {"id": "%s", "legal_name": "A. Mwangi", "kra_pin": "A000000000Z"}}' % b
        for doc in (sole, by_pin, by_tax_id):
            ok = e.run(t, doc, profile={"individual_name_consent": {b: True}})
            self.assertEqual((ok.output["buyer"]["name"], ok.output["buyer"]["pin"]), ("A. Mwangi", "A000000000Z"))
            for profile in ({"individual_name_consent": {b: False}}, {"individual_name_consent": {"org_01JOTHER0000000000000000ZZ": True}}, None):
                self.assertEqual(self.codes(lambda: e.run(t, doc, profile=profile, allow_partial=True, personal_data_enabled=True)),
                                 ["buyer:individual_party_not_consented"], profile)
        self.assertEqual(self.codes(lambda: e.run(t, '{"number": "1", "buyer": {"legal_name": "A. Mwangi", "is_individual": true}}',
                                                  profile={"individual_name_consent": {b: True}})), ["buyer:individual_party_not_consented"])
        company = '{"number": "1", "buyer": {"id": "%s", "legal_name": "Duka Bora Limited", "kra_pin": "P000000000Z", "is_individual": false}}' % b
        self.assertEqual(self.codes(lambda: e.run(t, company)), [])
        other = self.template('[{"target": "id", "source": "number", "disposition": "mapped", "class": "C2"}]',
                              ', "ignore": [{"path": "buyer", "reason": "not carried", "critical_reviewed": "the test document carries no party"}]')
        self.assertEqual(self.codes(lambda: e.run(other, sole)), [])
        ps = individual_parties({"seller_tax_id": "a000000000z", "seller": {"id": "org_x"}, "lines": [{"kra_pin": "P000000000Z"}]})
        self.assertEqual([(p.path, p.individual, p.id) for p in ps], [("seller", True, "org_x")])
