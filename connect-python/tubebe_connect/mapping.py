# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""The mapping engine for ``tubebe.mapping/1`` templates: the same engine as the API's (Go) and @tubebe/connect's
(TypeScript). The format is in docs/integrations/MAPPING_ENGINE.md; the conformance tests run the Go engine's
fixtures, so the same template and input give the same output, dropped fields and refusals in all three.

Refuse by default: after a document is mapped, every populated value of the source must have been read by a field
or covered by an ignore entry. A value of a field the template declares unsupported refuses the message
(``unsupported_field``) unless ``allow_partial``, and then ``dropped_fields`` lists it exactly; a value the template
does not declare refuses it even with ``allow_partial`` (``undeclared_field``); a compliance-critical value (KRA PIN,
VAT, eTIMS references, tax, currency, the credit-note link and reason, batch, expiry, serial, GTIN, quantities) is
never dropped, defaulted or invented.

Numbers are kept as written (``JsonNumber``), decimals are exact (``decimal.Decimal``), and output keys are sorted.
"""

from __future__ import annotations

import copy
import json
import re
import unicodedata
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Any, Callable

FORMAT = "tubebe.mapping/1"


# --------------------------------------------------------------------------------------------- JSON


class JsonNumber:
    """A JSON number as written in its source."""

    __slots__ = ("text",)

    def __init__(self, text: str) -> None:
        if not re.fullmatch(r"-?(0|[1-9][0-9]*)(\.[0-9]+)?([eE][+-]?[0-9]+)?", text):
            raise ValueError(f"{text!r} is not a JSON number")
        self.text = text

    def __eq__(self, other: object) -> bool:
        return isinstance(other, JsonNumber) and other.text == self.text

    def __hash__(self) -> int:
        return hash(self.text)

    def __repr__(self) -> str:
        return f"JsonNumber({self.text})"


def _reject(name: str) -> Any:
    raise ValueError(f"{name} is not JSON")


def parse_json(text: str) -> Any:
    """JSON text with every number kept as written."""
    return json.loads(text, parse_float=JsonNumber, parse_int=JsonNumber, parse_constant=_reject)


def dumps(v: Any) -> str:
    """JSON text with sorted keys and numbers as written (the Go encoder's output)."""
    if v is None:
        return "null"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, JsonNumber):
        return v.text
    if isinstance(v, (int, float, Decimal)) and not isinstance(v, bool):
        return str(v)
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        return "[" + ",".join(dumps(e) for e in v) + "]"
    if isinstance(v, dict):
        return "{" + ",".join(json.dumps(k, ensure_ascii=False) + ":" + dumps(v[k]) for k in sorted(v)) + "}"
    raise TypeError(f"a {type(v).__name__} is not JSON")


# --------------------------------------------------------------------------------------------- paths


@dataclass
class Seg:
    key: str
    each: bool = False


@dataclass
class PathExpr:
    raw: str
    root: bool = False
    self_: bool = False
    segs: list[Seg] = field(default_factory=list)


def _glob_regex(pattern: str) -> re.Pattern[str]:
    out, i = "", 0
    while i < len(pattern):
        c = pattern[i]
        if c == "*":
            out += "[^/]*"
        elif c == "?":
            out += "[^/]"
        elif c == "[":
            end = pattern.find("]", i + 1)
            if end < 0:
                raise ValueError("syntax error in pattern")
            cls = pattern[i + 1 : end]
            if cls in ("", "^"):
                raise ValueError("syntax error in pattern")
            if cls.startswith("^"):
                cls = "^" + re.sub(r"([\\\]])", r"\\\1", cls[1:])
            else:
                cls = re.sub(r"([\\\]^])", r"\\\1", cls)
            out += f"[{cls}]"
            i = end
        elif c == "\\":
            i += 1
            if i >= len(pattern):
                raise ValueError("syntax error in pattern")
            out += re.escape(pattern[i])
        else:
            out += re.escape(c)
        i += 1
    return re.compile("^" + out + "$")


def glob_match(pattern: str, name: str) -> bool:
    try:
        return bool(_glob_regex(pattern).match(name))
    except ValueError:
        return False


def parse_path(p: str, kind: str) -> PathExpr:
    x = PathExpr(raw=p)
    if p == "." and kind == "plain":
        x.self_ = True
        return x
    if p.startswith("$.") and kind == "plain":
        x.root = True
        p = p[2:]
    if p == "":
        raise ValueError("empty path")
    for part in p.split("."):
        s = Seg(key=part)
        if part.endswith("[]"):
            if kind != "pattern":
                raise ValueError(f"path {x.raw!r}: [] is allowed only in unsupported and ignore entries (use an each group)")
            s.each, s.key = True, part[:-2]
        if s.key == "" or re.search(r"[\[\]$]", s.key):
            raise ValueError(f"path {x.raw!r}: {part!r} is not a key")
        if "*" in s.key:
            if kind != "pattern":
                raise ValueError(f"path {x.raw!r}: * is allowed only in unsupported and ignore entries")
            _glob_regex(s.key)
        x.segs.append(s)
    return x


def norm_string(segs: list[Seg]) -> str:
    b = ""
    for i, s in enumerate(segs):
        if s.key == "":
            b += "[]"
            continue
        if i > 0:
            b += "."
        b += s.key + ("[]" if s.each else "")
    return b


def _concat(scope: list[Seg] | None, rel: list[Seg]) -> list[Seg]:
    return [Seg(s.key, s.each) for s in (scope or [])] + [Seg(s.key, s.each) for s in rel]


def _each_of(segs: list[Seg]) -> list[Seg]:
    out = [Seg(s.key, s.each) for s in segs]
    if not out or out[-1].each:
        out.append(Seg("", True))
        return out
    out[-1].each = True
    return out


def esc_key(k: str) -> str:
    return re.sub(r"([\\.\[\]])", r"\\\1", k) if re.search(r"[.\[\]\\]", k) else k


def join_key(base: str, k: str) -> str:
    return esc_key(k) if base == "" else f"{base}.{esc_key(k)}"


def populated(v: Any) -> bool:
    if v is None:
        return False
    if isinstance(v, (str, list, dict)):
        return len(v) > 0
    return True


@dataclass
class Leaf:
    concrete: str
    ancestors: list[str]
    norm: list[Seg]
    value: Any


def leaves(doc: dict[str, Any]) -> list[Leaf]:
    out: list[Leaf] = []

    def walk(v: Any, concrete: str, anc: list[str], norm: list[Seg]) -> None:
        if isinstance(v, dict):
            for k in sorted(v):
                c = join_key(concrete, k)
                walk(v[k], c, anc + [c], [Seg(s.key, s.each) for s in norm] + [Seg(k)])
        elif isinstance(v, list):
            for i, e in enumerate(v):
                c = f"{concrete}[{i}]"
                walk(e, c, anc + [c], _each_of(norm))
        elif populated(v):
            out.append(Leaf(concrete, anc, norm, v))

    walk(doc, "", [], [])
    return out


def matches(pattern: list[Seg], norm: list[Seg]) -> bool:
    if len(pattern) > len(norm):
        return False
    for p, n in zip(pattern, norm):
        if p.each and not n.each:
            return False
        if p.key == n.key:
            continue
        if not glob_match(p.key, n.key):
            return False
    return True


def _get(sc: tuple[Any, str], root: tuple[Any, str], x: PathExpr) -> tuple[Any, str, bool]:
    if x.self_:
        return sc[0], sc[1], populated(sc[0])
    cur, c = root if x.root else sc
    for s in x.segs:
        if not isinstance(cur, dict) or s.key not in cur:
            return None, "", False
        cur, c = cur[s.key], join_key(c, s.key)
    return cur, c, populated(cur)


def _set(out: dict[str, Any], x: PathExpr, v: Any) -> None:
    m = out
    for i, s in enumerate(x.segs):
        if i == len(x.segs) - 1:
            if s.key in m:
                raise ValueError(f"target {x.raw!r} is written twice")
            m[s.key] = v
            return
        if s.key not in m:
            m[s.key] = {}
        elif not isinstance(m[s.key], dict):
            raise ValueError(f"target {x.raw!r} crosses a value that is not an object")
        m = m[s.key]


def key_text(v: Any) -> str | None:
    if isinstance(v, str):
        return v
    if isinstance(v, JsonNumber):
        return v.text
    if v is True:
        return "true"
    if v is False:
        return "false"
    return None


# --------------------------------------------------------------------------------------------- critical

_CONCEPTS = [("kra_pin", ["kra"]), ("kra_pin", ["krapin"]), ("vat_registration", ["vat"]), ("tax", ["tax"]), ("tax", ["taxes"]),
             ("etims", ["etims"]), ("etims", ["sdc"]), ("etims", ["mrc"]), ("etims", ["rcpt"]), ("etims", ["intrl"]), ("etims", ["invc"]),
             ("etims", ["receipt", "number"]), ("etims", ["receipt", "signature"]), ("etims", ["internal", "data"]),
             ("etims", ["invoice", "sequence"]), ("etims", ["control", "unit"]), ("currency", ["currency"]),
             ("credit_note", ["credit", "note"]), ("credit_note", ["credit", "reason"]), ("credit_note", ["billing", "reference"]),
             ("batch", ["batch"]), ("batch", ["lot"]), ("expiry", ["expiry"]), ("expiry", ["expiration"]), ("serial", ["serial"]),
             ("gtin", ["gtin"]), ("gtin", ["ean"]), ("gtin", ["upc"]), ("gtin", ["barcode"]), ("quantity", ["quantity"]), ("quantity", ["qty"])]


def _cat(r: str) -> str:
    return unicodedata.category(r)


def tokens(name: str) -> list[str]:
    """Lower-case words of a name: namespace prefix dropped, breaks at non-alphanumerics and camelCase."""
    if ":" in name:
        name = name[name.rfind(":") + 1 :]
    rs = list(name)
    out: list[str] = []
    cur: list[str] = []
    for i, r in enumerate(rs):
        if not (_cat(r).startswith("L") or _cat(r) == "Nd"):
            if cur:
                out.append("".join(cur).lower())
                cur = []
            continue
        if _cat(r) == "Lu" and cur:
            prev = cur[-1]
            next_lower = i + 1 < len(rs) and _cat(rs[i + 1]) == "Ll"
            if _cat(prev) == "Ll" or _cat(prev) == "Nd" or (_cat(prev) == "Lu" and next_lower):
                out.append("".join(cur).lower())
                cur = []
        cur.append(r)
    if cur:
        out.append("".join(cur).lower())
    return out


def critical_name(name: str) -> str | None:
    if name == "" or "*" in name:
        return None
    have = set(tokens(name))
    for concept, toks in _CONCEPTS:
        if all(t in have for t in toks):
            return concept
    return None


def critical_segs(segs: list[Seg]) -> str | None:
    for s in segs:
        c = critical_name(s.key)
        if c:
            return c
    return None


def is_critical(path: str) -> str | None:
    for part in path.split("."):
        c = critical_name(part[:-2] if part.endswith("[]") else part)
        if c:
            return c
    return None


CERTIFICATION_CRITICAL: dict[str, list[str]] = {
    "order": ["currency", "lines[].quantity"],
    "order_response": ["lines[].accepted_quantity"],
    "despatch_advice": ["lines[].quantity", "lines[].gtin", "lines[].batch", "lines[].expiry_date"],
    "receipt_advice": ["lines[].received_quantity", "lines[].damaged_quantity", "lines[].batch"],
    "invoice": ["currency", "tax_total", "tax_breakdown", "lines[].quantity", "lines[].tax_amount", "etims", "seller.kra_pin", "buyer.kra_pin"],
    "credit_note": ["currency", "tax_total", "tax_breakdown", "lines[].quantity", "lines[].tax_amount", "etims", "seller.kra_pin", "buyer.kra_pin",
                    "credit_note_for", "credited_invoice.number", "credit_reason_code"],
    "product": ["gtin", "tax_code"],
}
_NO_CRITICAL_LIST = "no compliance-critical field list for this canonical document yet; it cannot be certified until one is added"


def _carries(carried: str, required: str) -> bool:
    return carried == required or any(carried.startswith(required + s) or required.startswith(carried + s) for s in (".", "["))


# --------------------------------------------------------------------------------------------- hooks

FieldHook = Callable[[list[Any], dict[str, Any]], Any]
PrepareHook = Callable[[dict[str, Any], dict[str, Any]], tuple[dict[str, Any], list[str]]]


class Registry:
    """Reviewed code hooks: deterministic, no clock, randomness, network or file access."""

    def __init__(self) -> None:
        self.field: dict[str, FieldHook] = {}
        self.prepare: dict[str, PrepareHook] = {}

    def add_field(self, name: str, h: FieldHook) -> "Registry":
        if name in self.field:
            raise ValueError(f"mapping: field hook {name} registered twice")
        self.field[name] = h
        return self

    def add_prepare(self, name: str, h: PrepareHook) -> "Registry":
        if name in self.prepare:
            raise ValueError(f"mapping: prepare hook {name} registered twice")
        self.prepare[name] = h
        return self


def _arg_string(args: dict[str, Any], name: str, default: str) -> str:
    if name not in args:
        return default
    v = args[name]
    if not isinstance(v, str) or v == "":
        raise ValueError(f"argument {name} is not a non-empty string")
    return v


def _lookup(doc: dict[str, Any], p: str) -> tuple[Any, bool]:
    cur: Any = doc
    for k in p.split("."):
        if not isinstance(cur, dict) or k not in cur:
            return None, False
        cur = cur[k]
    return cur, True


def _set_dotted(doc: dict[str, Any], p: str, v: Any) -> None:
    keys = p.split(".")
    m = doc
    for k in keys[:-1]:
        if not isinstance(m.get(k), dict):
            if k in m:
                raise ValueError(f"{p} is not an object")
            m[k] = {}
        m = m[k]
    m[keys[-1]] = v


def _delete_dotted(doc: dict[str, Any], p: str) -> None:
    keys = p.split(".")

    def walk(m: dict[str, Any], i: int) -> None:
        if i == len(keys) - 1:
            m.pop(keys[i], None)
            return
        nxt = m.get(keys[i])
        if not isinstance(nxt, dict):
            return
        walk(nxt, i + 1)
        if not nxt:
            m.pop(keys[i], None)

    walk(doc, 0)


def expand_order_lines(doc: dict[str, Any], args: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    order_path = _arg_string(args, "order_lines", "order.lines")
    lines_path = _arg_string(args, "lines", "lines")
    order, ok = _lookup(doc, order_path)
    if not ok:
        raise ValueError(f"{order_path} is absent: every order line is needed to answer each one")
    if not isinstance(order, list):
        raise ValueError(f"{order_path} is not an array")
    answers: dict[str, dict[str, Any]] = {}
    resp, ok = _lookup(doc, lines_path)
    if ok and resp is not None:
        if not isinstance(resp, list):
            raise ValueError(f"{lines_path} is not an array")
        for i, e in enumerate(resp):
            if not isinstance(e, dict):
                raise ValueError(f"{lines_path}[{i}] is not an object")
            lid = key_text(e.get("line_id"))
            if not lid:
                raise ValueError(f"{lines_path}[{i}] has no line_id")
            if lid in answers:
                raise ValueError(f"{lines_path} answers line {lid} twice")
            answers[lid] = e
    seen: set[str] = set()
    merged = []
    for i, e in enumerate(order):
        if not isinstance(e, dict):
            raise ValueError(f"{order_path}[{i}] is not an object")
        lid = key_text(e.get("line_id"))
        if not lid:
            raise ValueError(f"{order_path}[{i}] has no line_id")
        line = copy.deepcopy(e)
        if lid in answers:
            for k, v in answers[lid].items():
                line[k] = copy.deepcopy(v)
            seen.add(lid)
        elif "quantity" in e:
            line["accepted_quantity"] = copy.deepcopy(e["quantity"])
        merged.append(line)
    for lid in answers:
        if lid not in seen:
            raise ValueError(f"{lines_path} answers line {lid}, which is not a line of the order")
    _delete_dotted(doc, order_path)
    _set_dotted(doc, lines_path, merged)
    return doc, [order_path]


def _decimal(v: Any) -> tuple[Decimal, str]:
    unit = ""
    if isinstance(v, dict):
        unit = v.get("unit") if isinstance(v.get("unit"), str) else ""
        if unit == "" and isinstance(v.get("currency"), str):
            unit = v["currency"]
        v = v["amount"] if "amount" in v else v.get("value")
    s = key_text(v)
    if not s:
        raise ValueError("not a decimal")
    try:
        return Decimal(s), unit
    except InvalidOperation:
        raise ValueError(f"{s!r} is not a decimal") from None


def quantity_outcome(inputs: list[Any], _args: dict[str, Any]) -> Any:
    if len(inputs) != 2:
        raise ValueError("quantity_outcome takes [quantity, accepted_quantity]")
    try:
        q, qu = _decimal(inputs[0])
    except ValueError as e:
        raise ValueError(f"quantity: {e}") from None
    try:
        a, au = _decimal(inputs[1])
    except ValueError as e:
        raise ValueError(f"accepted_quantity: {e}") from None
    if qu and au and qu != au:
        raise ValueError(f"the accepted quantity is in {au}, the ordered one in {qu}")
    if a == 0:
        return "none"
    return "full" if a >= q else "partial"


def round_decimal(inputs: list[Any], args: dict[str, Any]) -> Any:
    if len(inputs) != 1:
        raise ValueError("round_decimal takes one input")
    if inputs[0] is None:
        return None
    places = 2
    if "places" in args:
        p = args["places"]
        if not isinstance(p, JsonNumber):
            raise ValueError("argument places is not a number")
        if not re.fullmatch(r"[0-9]+", p.text) or int(p.text) > 18:
            raise ValueError("argument places is not an integer from 0 to 18")
        places = int(p.text)
    d, _ = _decimal(inputs[0])
    q = d.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)  # halves away from zero, as Go's FloatString
    s = f"{q:f}"
    if d < 0 and not s.startswith("-"):
        s = "-" + s
    return s


def utc_date(inputs: list[Any], _args: dict[str, Any]) -> Any:
    if len(inputs) != 1:
        raise ValueError("utc_date takes one input")
    s = inputs[0]
    if s is None:
        return None
    if not isinstance(s, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(\.\d+)?([Zz]|[+-]\d{2}:\d{2})", s):
        raise ValueError(f"{s!r} is not an RFC 3339 instant")
    try:
        t = datetime.fromisoformat(s.replace("z", "Z").replace("Z", "+00:00").replace("t", "T"))
    except ValueError:
        raise ValueError(f"{s!r} is not an RFC 3339 instant") from None
    return t.astimezone(timezone.utc).date().isoformat()


_ZONE = re.compile(r"UTC|[A-Z][A-Za-z_+-]*(/[A-Za-z0-9_+-]+){1,2}")


def local_date(inputs: list[Any], args: dict[str, Any]) -> Any:
    """[instant] or [instant, IANA zone] give the date at that place; the zone input wins over args.zone; never guessed."""
    if len(inputs) not in (1, 2):
        raise ValueError("local_date takes [instant] or [instant, time_zone]")
    s = inputs[0]
    if s is None:
        return None
    if not isinstance(s, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(\.\d+)?([Zz]|[+-]\d{2}:\d{2})", s):
        raise ValueError(f"{s!r} is not an RFC 3339 instant")
    try:
        t = datetime.fromisoformat(s.replace("z", "Z").replace("Z", "+00:00").replace("t", "T"))
    except ValueError:
        raise ValueError(f"{s!r} is not an RFC 3339 instant") from None
    zone = ""
    if len(inputs) == 2 and inputs[1] is not None:
        if not isinstance(inputs[1], str):
            raise ValueError("the time zone is not a string")
        zone = inputs[1]
    if zone == "":
        zone = _arg_string(args, "zone", "")
    if zone == "":
        raise ValueError("no time zone: the second input is absent and there is no zone argument")
    if not _ZONE.fullmatch(zone) or zone == "Local":
        raise ValueError(f"{zone!r} is not an IANA time zone")
    try:
        tz = ZoneInfo(zone)
    except (ZoneInfoNotFoundError, ValueError):
        raise ValueError(f"{zone!r} is not an IANA time zone") from None
    return t.astimezone(tz).date().isoformat()


def order_response_lines(doc: dict[str, Any], args: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    """Every order line answered (unanswered ones accepted in full) and the outcome; a rejection has no lines."""
    order_path = _arg_string(args, "order_lines", "order.lines")
    lines_path = _arg_string(args, "lines", "lines")
    state_path = _arg_string(args, "state", "state")
    outcome_path = _arg_string(args, "outcome", "outcome")
    if _lookup(doc, lines_path)[1]:
        raise ValueError(f"{lines_path} is already present: the response lines are the order's own")
    if _lookup(doc, outcome_path)[1]:
        raise ValueError(f"{outcome_path} is already present")
    state, _ = _lookup(doc, state_path)
    order, ok = _lookup(doc, order_path)
    if not ok:
        raise ValueError(f"{order_path} is absent: every order line is needed to answer each one")
    if not isinstance(order, list):
        raise ValueError(f"{order_path} is not an array")
    if state == "rejected":
        _delete_dotted(doc, order_path)
        _set_dotted(doc, outcome_path, "rejected")
        return doc, [order_path]
    if state != "accepted":
        raise ValueError(f"{state_path} is {state}, not accepted or rejected")
    full = True
    lines = []
    for i, e in enumerate(order):
        if not isinstance(e, dict):
            raise ValueError(f"{order_path}[{i}] is not an object")
        line = copy.deepcopy(e)
        if line.get("accepted_quantity") is None:
            if "quantity" not in e:
                raise ValueError(f"{order_path}[{i}] has no quantity")
            line["accepted_quantity"] = copy.deepcopy(e["quantity"])
        try:
            outcome = quantity_outcome([line.get("quantity"), line["accepted_quantity"]], {})
        except ValueError as err:
            raise ValueError(f"{order_path}[{i}]: {err}") from None
        full = full and outcome == "full"
        lines.append(line)
    _delete_dotted(doc, order_path)
    _set_dotted(doc, lines_path, lines)
    _set_dotted(doc, outcome_path, "accepted_in_full" if full else "conditionally_accepted")
    return doc, [order_path]


def number_lines(doc: dict[str, Any], args: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    """position 1, 2, 3 ... on every element of args.lines (default lines)."""
    p = _arg_string(args, "lines", "lines")
    raw, ok = _lookup(doc, p)
    if not ok or raw is None:
        return doc, []
    if not isinstance(raw, list):
        raise ValueError(f"{p} is not an array")
    for i, e in enumerate(raw):
        if not isinstance(e, dict):
            raise ValueError(f"{p}[{i}] is not an object")
        if "position" in e:
            raise ValueError(f"{p}[{i}] already has a position")
        e["position"] = JsonNumber(str(i + 1))
    return doc, []


def _scale(v: Any) -> int:
    if isinstance(v, dict):
        v = v["amount"] if "amount" in v else v.get("value")
    s = key_text(v) or ""
    i = s.find(".")
    return len(s) - i - 1 if i >= 0 and "e" not in s.lower() else 0


def difference(inputs: list[Any], args: dict[str, Any]) -> Any:
    """a - b, in the shape and with the decimals of the inputs; positive_only gives nothing at or below zero."""
    if len(inputs) != 2:
        raise ValueError("difference takes [a, b]")
    if inputs[0] is None or inputs[1] is None:
        return None
    try:
        a, au = _decimal(inputs[0])
    except ValueError as e:
        raise ValueError(f"a: {e}") from None
    try:
        b, bu = _decimal(inputs[1])
    except ValueError as e:
        raise ValueError(f"b: {e}") from None
    if au != bu:
        raise ValueError(f"a is in {au!r} and b in {bu!r}")
    positive_only = False
    if "positive_only" in args:
        if not isinstance(args["positive_only"], bool):
            raise ValueError("argument positive_only is not a boolean")
        positive_only = args["positive_only"]
    d = a - b
    if positive_only and d <= 0:
        return None
    places = max(_scale(inputs[0]), _scale(inputs[1]))
    text = f"{d.quantize(Decimal(1).scaleb(-places)):f}"
    first = inputs[0]
    if isinstance(first, dict):
        return {"amount": text, "currency": au} if "amount" in first else {"value": text, "unit": au}
    return text


def if_present(inputs: list[Any], args: dict[str, Any]) -> Any:
    """[x] gives args.value when x has a value; [x, v] gives v when x has a value. Never a qualifier alone."""
    if len(inputs) == 2:
        if "value" in args:
            raise ValueError("if_present with two inputs writes the second: it takes no value argument")
        return None if inputs[0] is None else inputs[1]
    if len(inputs) != 1:
        raise ValueError("if_present takes [x] with the argument value, or [x, v]")
    v = _arg_string(args, "value", "")
    if v == "":
        raise ValueError("if_present needs the argument value")
    return None if inputs[0] is None else v


def builtins() -> Registry:
    return (Registry().add_prepare("expand_order_lines", expand_order_lines).add_field("quantity_outcome", quantity_outcome)
            .add_field("round_decimal", round_decimal).add_field("utc_date", utc_date).add_field("local_date", local_date)
            .add_prepare("order_response_lines", order_response_lines).add_prepare("number_lines", number_lines)
            .add_field("difference", difference).add_field("if_present", if_present))


# --------------------------------------------------------------------------------------------- templates

_CANONICAL = {"order", "order_response", "despatch_advice", "shipment_status", "receipt_advice", "invoice", "credit_note", "inventory_report",
              "catalogue", "product", "party", "location"}
_EVENT = re.compile(r"[a-z][a-z_]*(\.[a-z][a-z_]*)+")
_SYSTEM = re.compile(r"[a-z0-9]+([.-][a-z0-9]+)*")
_OBJECT = re.compile(r"[A-Za-z0-9]+([._-][A-Za-z0-9]+)*")
_SEMVER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-((0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*)(\.(0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*))*))?")
_CLASSES = ("C0", "C1", "C2", "C3", "C4", "secret")


def class_rank(c: str) -> int:
    return ["C0", "C1", "C2", "C3", "C4"].index(c) if c in ("C0", "C1", "C2", "C3", "C4") else 5


@dataclass
class Problem:
    code: str
    field: str
    detail: str


class InvalidTemplateError(Exception):
    def __init__(self, template: str, problems: list[Problem]) -> None:
        super().__init__(f"template {template} is invalid:" + "".join(f"\n  {p.field}: {p.detail} ({p.code})" for p in problems))
        self.template = template
        self.problems = problems


_SHAPES: dict[str, dict[str, str]] = {
    "template": {"format": "str", "id": "str", "version": "str", "title": "str", "canonical": "obj", "target": "obj", "legal_basis": "str",
                 "document_number": "str", "deprecation": "obj", "prepare": "list", "code_lists": "obj", "ignore": "list", "fields": "list"},
    "canonical": {"document": "str", "triggers": "strs"},
    "target": {"standard": "str", "document": "str", "version": "str", "profile": "str"},
    "deprecation": {"deprecated_on": "str", "expires_on": "str"},
    "step": {"hook": "str", "args": "obj"},
    "code_list": {"description": "str", "overridable": "bool", "entries": "obj"},
    "ignore": {"path": "str", "reason": "str", "critical_reviewed": "str"},
    "field": {"target": "str", "disposition": "str", "source": "str", "default": "any", "code_list": "str", "hook": "str", "inputs": "strs",
              "args": "obj", "class": "str", "required": "bool", "reason": "str", "canonical": "str", "each": "str", "fields": "list"},
}


def _strict(v: Any, shape: str, at: str) -> dict[str, Any]:
    if not isinstance(v, dict):
        raise ValueError(f"{at or 'template'}: want an object")
    out: dict[str, Any] = {}
    for k, x in v.items():
        kind = _SHAPES[shape].get(k)
        if kind is None:
            raise ValueError(f'json: unknown field "{k}" at {at or "template"}')
        if x is None:
            continue
        ok = {"str": isinstance(x, str), "bool": isinstance(x, bool), "obj": isinstance(x, dict), "list": isinstance(x, list),
              "strs": isinstance(x, list) and all(isinstance(e, str) for e in x), "any": True}[kind]
        if not ok:
            raise ValueError(f"{at + '.' if at else ''}{k}: want a {kind}")
        out[k] = x
    return out


def _decode(v: Any) -> dict[str, Any]:
    t = _strict(v, "template", "")
    if "canonical" in t:
        t["canonical"] = _strict(t["canonical"], "canonical", "canonical")
    if "target" in t:
        t["target"] = _strict(t["target"], "target", "target")
    if "deprecation" in t:
        t["deprecation"] = _strict(t["deprecation"], "deprecation", "deprecation")
    t["prepare"] = [_strict(s, "step", f"prepare[{i}]") for i, s in enumerate(t.get("prepare", []))]
    cls = {}
    for n, cl in t.get("code_lists", {}).items():
        c = _strict(cl, "code_list", f"code_lists.{n}")
        if not all(isinstance(e, str) for e in c.get("entries", {}).values()):
            raise ValueError(f"code_lists.{n}.entries: want an object of strings")
        cls[n] = c
    t["code_lists"] = cls
    t["ignore"] = [_strict(g, "ignore", f"ignore[{i}]") for i, g in enumerate(t.get("ignore", []))]

    def fields(fs: list[Any], at: str) -> list[dict[str, Any]]:
        out = []
        for i, f in enumerate(fs):
            d = _strict(f, "field", f"{at}[{i}]")
            if "fields" in d:
                d["fields"] = fields(d["fields"], f"{at}[{i}].fields")
            out.append(d)
        return out

    t["fields"] = fields(t.get("fields", []), "fields")
    return t


def _valid_date(s: str) -> date | None:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s or ""):
        return None
    try:
        return date.fromisoformat(s)
    except ValueError:
        return None


class Template:
    """A loaded, validated template."""

    def __init__(self, raw: dict[str, Any], hooks: Registry) -> None:
        self.raw = raw
        self.id: str = raw.get("id", "")
        self.version: str = raw.get("version", "")
        self.canonical_document: str = raw.get("canonical", {}).get("document", "")
        self.triggers: list[str] = raw.get("canonical", {}).get("triggers", [])
        self.legal_basis: str = raw.get("legal_basis", "")
        self.document_number: str = raw.get("document_number", "")
        self.prepare: list[dict[str, Any]] = raw.get("prepare", [])
        self.code_lists: dict[str, dict[str, Any]] = raw.get("code_lists", {})
        self.direction = ""
        self.system = ""
        self.object = ""
        self.ignores: list[tuple[list[Seg], bool]] = []
        self.unsupported: list[tuple[list[Seg], str]] = []
        self._coverage: dict[str, list[str]] = {k: [] for k in ("mapped", "defaulted", "computed", "unsupported", "ignored",
                                                                  "targets_without_source", "critical_reviewed")}
        self._highest = ""
        self._personal: list[str] = []
        self._hooks = hooks
        self._problems: list[Problem] = []
        self.fields = self._load()

    @property
    def ref(self) -> str:
        return f"{self.id}@{self.version}"

    def _add(self, code: str, f: str, detail: str) -> None:
        self._problems.append(Problem(code, f, detail))

    def _load(self) -> list[dict[str, Any]]:
        t = self.raw
        if t.get("format") != FORMAT:
            self._add("unknown_format", "format", f'format is "{t.get("format", "")}", not "{FORMAT}"')
        parts = self.id.split("/")
        if len(parts) != 3:
            self._add("invalid_id", "id", f"template name {self.id!r} is not <system>/<object>/<direction>")
        elif not (len(parts[0]) <= 64 and _SYSTEM.fullmatch(parts[0])) or not (len(parts[1]) <= 64 and _OBJECT.fullmatch(parts[1])) or parts[2] not in ("in", "out"):
            self._add("invalid_id", "id", f"template name {self.id!r} is not a valid <system>/<object>/<in|out>")
        else:
            self.system, self.object, self.direction = parts
        if not _SEMVER.fullmatch(self.version):
            self._add("invalid_version", "version", f"version {self.version!r} is not a semantic version")
        if self.canonical_document not in _CANONICAL:
            self._add("unknown_canonical_document", "canonical.document", f'"{self.canonical_document}" is not a canonical document')
        for i, e in enumerate(self.triggers):
            if not _EVENT.fullmatch(e):
                self._add("invalid_trigger", f"canonical.triggers[{i}]", f'"{e}" is not an event type')
        if self.direction == "out" and not self.triggers:
            self._add("no_trigger", "canonical.triggers", "an outbound template names the events that trigger it")
        if self.direction == "in" and self.triggers:
            self._add("trigger_inbound", "canonical.triggers", "an inbound template is triggered by the message it maps, not by events")
        tg = t.get("target", {})
        if not str(tg.get("standard", "")).strip() or not str(tg.get("document", "")).strip():
            self._add("no_target", "target", "the target names its standard or system and its document")
        d = t.get("deprecation")
        if d:
            a, b = _valid_date(d.get("deprecated_on", "")), _valid_date(d.get("expires_on", ""))
            if not a or not b:
                self._add("invalid_deprecation", "deprecation", "deprecated_on and expires_on are dates, YYYY-MM-DD")
            else:
                try:
                    floor = a.replace(year=a.year + 1)
                except ValueError:  # 29 February
                    floor = a.replace(year=a.year + 1, day=28) + (date(a.year + 1, 3, 1) - date(a.year + 1, 2, 28))
                if b < floor:
                    self._add("short_deprecation", "deprecation.expires_on", "a version expires at least 12 months after its deprecation notice")
        if self.document_number:
            try:
                parse_path(self.document_number, "plain")
            except ValueError as e:
                self._add("invalid_path", "document_number", str(e))
        for i, s in enumerate(self.prepare):
            if s.get("hook") not in self._hooks.prepare:
                self._add("unknown_hook", f"prepare[{i}].hook", f'"{s.get("hook", "")}" is not a registered prepare hook')
        for n in sorted(self.code_lists):
            if not self.code_lists[n].get("entries"):
                self._add("empty_code_list", f"code_lists.{n}", "a code list has at least one entry")
        for i, ig in enumerate(t.get("ignore", [])):
            f = f"ignore[{i}]"
            try:
                x = parse_path(ig.get("path", ""), "pattern")
            except ValueError as e:
                self._add("invalid_path", f + ".path", str(e))
                continue
            if not ig.get("reason", "").strip():
                self._add("no_reason", f + ".reason", "an ignore entry says why its values are not carried")
            reviewed = ig.get("critical_reviewed", "").strip() != ""
            c = critical_segs(x.segs)
            if c and not reviewed:
                self._add("compliance_critical_ignored", f + ".path", f"{ig.get('path')} is compliance-critical ({c}) and is never ignored without critical_reviewed")
            if reviewed:
                self._coverage["critical_reviewed"].append(f"{norm_string(x.segs)}: {ig['critical_reviewed']}")
            self.ignores.append((x.segs, reviewed))
            self._coverage["ignored"].append(norm_string(x.segs))
        targets: dict[str, str] = {}
        fields = [c for c in (self._field(f"fields[{i}]", f, None, None, targets) for i, f in enumerate(t.get("fields", []))) if c]
        if not t.get("fields"):
            self._add("no_fields", "fields", "a template maps at least one field")
        for k, v in self._coverage.items():
            self._coverage[k] = sorted(set(v))
        self._personal.sort()
        if self._problems:
            raise InvalidTemplateError(self.ref, self._problems)
        return fields

    def _abs(self, scope: list[Seg] | None, x: PathExpr) -> list[Seg]:
        if x.self_:
            return scope or []
        if x.root:
            return _concat([], x.segs)
        return _concat(scope, x.segs)

    def _field(self, at: str, f: dict[str, Any], src: list[Seg] | None, tgt: list[Seg] | None, targets: dict[str, str]) -> dict[str, Any] | None:
        out = self.direction == "out"
        cf = dict(f)
        if f.get("disposition") == "unsupported":
            self._unsupported(at, f, src)
            return cf
        try:
            target = parse_path(f.get("target", ""), "plain")
            if target.root or target.self_:
                raise ValueError("not plain")
        except ValueError:
            self._add("invalid_target", at + ".target", f"a target is a plain path of keys ({f.get('target', '')!r})")
            return None
        cf["_target"] = target
        key = norm_string(target.segs)
        for other, where in targets.items():
            if other == key or other.startswith(key + ".") or key.startswith(other + "."):
                self._add("duplicate_target", at + ".target", f"{key} overlaps the target of {where}")
        targets[key] = at
        tgt_segs = _concat(tgt, target.segs)
        if f.get("each") or "fields" in f:
            return self._group(at, cf, src, tgt_segs)
        cls = f.get("class", "")
        if cls == "":
            self._add("no_class", at + ".class", "every field that writes output declares the data class it writes")
        elif cls not in _CLASSES:
            self._add("unknown_class", at + ".class", f'"{cls}" is not C0 to C4 or secret')
        elif out and cls == "secret":
            self._add("secret_outbound", at + ".class", "a secret is never written into an outbound document")
        elif out and class_rank(cls) >= 3 and not self.legal_basis.strip():
            self._add("personal_data_without_legal_basis", at + ".class", f"a template that writes {cls} data outbound declares its legal basis")
        if f.get("code_list") and f["code_list"] not in self.code_lists:
            self._add("unknown_code_list", at + ".code_list", f'"{f["code_list"]}" is not a code list of this template')
        if f.get("reason") or f.get("canonical"):
            self._add("not_unsupported", at, "reason and canonical belong to unsupported fields")
        src_segs: list[Seg] = []
        if f.get("source"):
            try:
                cf["_source"] = parse_path(f["source"], "plain")
                src_segs = self._abs(src, cf["_source"])
            except ValueError as e:
                self._add("invalid_path", at + ".source", str(e))
        crit_t, crit_s = critical_segs(tgt_segs), critical_segs(src_segs)
        canonical = norm_string(src_segs if out else tgt_segs)
        has_default = f.get("default") is not None
        disp = f.get("disposition")
        cf["_inputs"] = []
        if disp == "mapped":
            if not f.get("source"):
                self._add("no_source", at + ".source", "a mapped field names its source")
            if has_default or f.get("hook") or "inputs" in f or "args" in f:
                self._add("mapped_extras", at, "a mapped field has a source only (use defaulted or computed)")
            self._coverage["mapped"].append(canonical)
        elif disp == "defaulted":
            if not has_default:
                self._add("no_default", at + ".default", "a defaulted field names its default")
            if f.get("hook") or "inputs" in f or "args" in f:
                self._add("defaulted_extras", at, "a defaulted field has a source and a default only")
            if crit_t:
                self._add("compliance_critical_defaulted", at + ".target", f"{f.get('target')} is compliance-critical ({crit_t}): it is mapped from its source, never defaulted")
            elif crit_s:
                self._add("compliance_critical_defaulted", at + ".source", f"{f.get('source')} is compliance-critical ({crit_s}): it is mapped from its source, never defaulted")
            if not f.get("source"):
                self._coverage["targets_without_source"].append(norm_string(tgt_segs))
            else:
                self._coverage["defaulted"].append(canonical)
        elif disp == "computed":
            if f.get("hook", "") not in self._hooks.field:
                self._add("unknown_hook", at + ".hook", f'"{f.get("hook", "")}" is not a registered field hook')
            if f.get("source") or has_default:
                self._add("computed_extras", at, "a computed field has a hook, inputs and arguments only")
            if not f.get("inputs"):
                self._add("no_inputs", at + ".inputs", "a computed field names the inputs it reads")
            for i, inp in enumerate(f.get("inputs", [])):
                try:
                    x = parse_path(inp, "plain")
                except ValueError as e:
                    self._add("invalid_path", f"{at}.inputs[{i}]", str(e))
                    continue
                cf["_inputs"].append(x)
                if out:
                    self._coverage["computed"].append(norm_string(self._abs(src, x)))
            if not out:
                self._coverage["computed"].append(canonical)
        else:
            self._add("unknown_disposition", at + ".disposition", f'"{disp or ""}" is not mapped, defaulted, computed or unsupported')
            return cf
        if cls in _CLASSES:
            if self._highest == "" or class_rank(cls) > class_rank(self._highest):
                self._highest = cls
            if class_rank(cls) >= 3:
                self._personal.append(norm_string(tgt_segs))
        return cf

    def _group(self, at: str, cf: dict[str, Any], src: list[Seg] | None, tgt_segs: list[Seg]) -> dict[str, Any]:
        if cf.get("disposition") and cf["disposition"] != "mapped":
            self._add("group_disposition", at + ".disposition", "an each group maps its elements; its fields carry their own dispositions")
        if cf.get("source") or cf.get("default") is not None or cf.get("hook") or cf.get("code_list") or cf.get("class"):
            self._add("group_extras", at, "an each group has a target, each, fields and required only")
        try:
            x = parse_path(cf.get("each", ""), "plain")
            if x.self_:
                raise ValueError("self")
        except ValueError:
            self._add("invalid_path", at + ".each", f"each names a source array ({cf.get('each', '')!r})")
            return cf
        cf["_each"] = x
        if not cf.get("fields"):
            self._add("no_fields", at + ".fields", "an each group maps at least one field")
        inner = _each_of(self._abs(src, x))
        targets: dict[str, str] = {}
        cf["_fields"] = [c for c in (self._field(f"{at}.fields[{i}]", g, inner, _each_of(tgt_segs), targets) for i, g in enumerate(cf.get("fields", []))) if c]
        return cf

    def _unsupported(self, at: str, f: dict[str, Any], src: list[Seg] | None) -> None:
        if f.get("target") or f.get("default") is not None or f.get("hook") or f.get("code_list") or f.get("each") or "fields" in f:
            self._add("unsupported_extras", at, "an unsupported field names its source and reason only")
        try:
            x = parse_path(f.get("source", ""), "pattern")
        except ValueError as e:
            self._add("invalid_path", at + ".source", f"an unsupported field names the source it cannot carry: {e}")
            return
        if not f.get("reason", "").strip():
            self._add("no_reason", at + ".reason", "an unsupported field says why the target cannot carry it")
        segs = _concat(src, x.segs)
        c = critical_segs(segs)
        if c:
            self._add("compliance_critical_unsupported", at + ".source", f"{f.get('source')} is compliance-critical ({c}): a template that cannot carry it cannot map this document")
        if f.get("canonical"):
            cc = is_critical(f["canonical"])
            if cc:
                self._add("compliance_critical_unsupported", at + ".canonical", f"{f['canonical']} is compliance-critical ({cc}): a template that cannot carry it cannot map this document")
        self.unsupported.append((segs, f.get("reason", "")))
        self._coverage["unsupported"].append(norm_string(segs))

    def coverage(self) -> dict[str, Any]:
        c: dict[str, Any] = {k: list(v) for k, v in self._coverage.items()}
        if self.canonical_document not in CERTIFICATION_CRITICAL:
            c["not_certifiable"] = _NO_CRITICAL_LIST
        return c

    def data_classes(self) -> dict[str, Any]:
        d: dict[str, Any] = {"highest": self._highest or "C0", "personal": list(self._personal)}
        if self.legal_basis:
            d["legal_basis"] = self.legal_basis
        return d

    def certify(self) -> dict[str, Any]:
        c: dict[str, Any] = {"document": self.canonical_document, "certifiable": False, "missing": [], "review": list(self._coverage["critical_reviewed"])}
        required = CERTIFICATION_CRITICAL.get(self.canonical_document)
        if required is None:
            c["note"] = _NO_CRITICAL_LIST
            return c
        carried = self._coverage["mapped"] + self._coverage["defaulted"] + self._coverage["computed"]
        c["missing"] = [r for r in required if not any(_carries(h, r) for h in carried)]
        c["certifiable"] = not c["missing"]
        if c["review"]:
            c["note"] = "reviewed ignore entries over compliance-critical fields need the certifier's review"
        return c


# --------------------------------------------------------------------------------------------- running


@dataclass
class Refusal:
    code: str
    template: str
    field: str
    detail: str
    document: str | None = None
    critical: bool = False


class RefusedError(Exception):
    def __init__(self, template: str, document: str | None, refusals: list[Refusal]) -> None:
        super().__init__(f"template {template} refused" + (f" document {document}" if document else "") + ": " +
                         "; ".join(f"{r.field} {r.code} ({r.detail})" for r in refusals))
        self.template, self.document, self.refusals = template, document, refusals


@dataclass
class Result:
    template: str
    output: dict[str, Any]
    dropped_fields: list[str]
    document: str | None = None


class Engine:
    """Loads and runs templates with one registry of code hooks (builtins() by default)."""

    def __init__(self, hooks: Registry | None = None) -> None:
        self.hooks = hooks or builtins()

    def load(self, raw: str | dict[str, Any]) -> Template:
        v = parse_json(raw) if isinstance(raw, str) else raw
        try:
            decoded = _decode(v)
        except ValueError as e:
            raise ValueError(f"template is not valid JSON for {FORMAT}: {e}") from None
        return Template(decoded, self.hooks)

    def run(self, t: Template, doc: str | dict[str, Any], *, allow_partial: bool = False, personal_data_enabled: bool = False,
            profile: dict[str, Any] | None = None) -> Result:
        data = parse_json(doc) if isinstance(doc, str) else doc
        if not isinstance(data, dict):
            raise ValueError("the input is not a JSON object")
        overrides = (profile or {}).get("code_lists", {}) or {}
        for n in sorted(overrides):
            cl = t.code_lists.get(n)
            if cl is None:
                raise ValueError(f"the partner profile overrides code list {n}, which template {t.ref} does not have")
            if not cl.get("overridable"):
                raise ValueError(f"the partner profile overrides code list {n}, which template {t.ref} does not let a profile override")
        r = _Run(self, t, allow_partial, personal_data_enabled, overrides)
        r.consent = (profile or {}).get("individual_name_consent", {}) or {}
        data = copy.deepcopy(data)
        if t.document_number:
            v, _, ok = _get((data, ""), (data, ""), parse_path(t.document_number, "plain"))
            if ok:
                r.doc = key_text(v)
        data = r.prepare(data)
        if r.refusals:
            raise r.refused()
        r.root = (data, "")
        out: dict[str, Any] = {}
        r.fields(t.fields, r.root, out)
        if t.direction == "out":
            r.individual_parties(data)
        dropped: list[str] = []
        for lf in leaves(data):
            if r.is_consumed(lf):
                continue
            concept = critical_segs(lf.norm)
            crit = concept is not None
            ig = None
            for pat, reviewed in t.ignores:
                if matches(pat, lf.norm) and (ig is None or reviewed):
                    ig = reviewed
            if ig is not None and (not crit or ig):
                continue
            us = next((reason for pat, reason in t.unsupported if matches(pat, lf.norm)), None)
            if us is not None:
                if crit:
                    r.refuse("unsupported_field", lf.concrete, f"the template cannot carry it ({us}), and it is compliance-critical ({concept}): never dropped, even with allow_partial", True)
                elif allow_partial:
                    dropped.append(lf.concrete)
                else:
                    r.refuse("unsupported_field", lf.concrete, f"the template cannot carry it ({us}); allow_partial would leave it out", False)
                continue
            r.refuse("undeclared_field", lf.concrete, f"the template does not declare this compliance-critical field ({concept}); it is never dropped"
                     if crit else "the template does not declare this field; it is refused even with allow_partial", crit)
        if r.refusals:
            raise r.refused()
        return Result(template=t.ref, output=out, dropped_fields=sorted(dropped), document=r.doc)


@dataclass
class Party:
    """A party of a document as the C3-name rule sees it (the Go engine's mapping.Party)."""
    path: str
    id: str = ""
    individual: bool = False
    flag: str = ""


def _individual_pin(pin: Any) -> bool:
    return isinstance(pin, str) and pin.strip().upper().startswith("A")


def individual_parties(doc: dict[str, Any]) -> list[Party]:
    """The parties of a document whose name is C3 personal data, and every is_individual flag, sorted by path (the Go
    engine's IndividualParties): an object with is_individual true, an individual's (A-prefixed) kra_pin, or named by
    an individual's <key>_tax_id in the object that holds it (an invoice's seller_tax_id for seller)."""
    by_path: dict[str, Party] = {}

    def party(path: str) -> Party:
        return by_path.setdefault(path, Party(path))

    def walk(v: Any, at: str) -> None:
        if isinstance(v, list):
            for i, x in enumerate(v):
                walk(x, f"{at}[{i}]")
            return
        if not isinstance(v, dict):
            return
        p = party(at)
        flag = v.get("is_individual")
        if isinstance(flag, bool):
            p.flag = join_key(at, "is_individual")
            p.individual = p.individual or flag
        if _individual_pin(v.get("kra_pin")):
            p.individual = True
        if isinstance(v.get("id"), str):
            p.id = v["id"]
        for k, x in v.items():
            role = k[: -len("_tax_id")] if k.endswith("_tax_id") else ""
            if role and _individual_pin(x) and isinstance(v.get(role), dict):
                party(join_key(at, role)).individual = True
            walk(x, join_key(at, k))

    walk(doc, "")
    return sorted((p for p in by_path.values() if p.individual or p.flag), key=lambda p: p.path.encode())


def _at(sc: tuple[Any, str], raw: str) -> str:
    if raw.startswith("$."):
        return raw[2:]
    if raw == ".":
        return sc[1]
    return raw if sc[1] == "" else f"{sc[1]}.{raw}"


class _Run:
    def __init__(self, e: Engine, t: Template, allow_partial: bool, personal: bool, overrides: dict[str, dict[str, str]]) -> None:
        self.e, self.t, self.allow_partial, self.personal, self.overrides = e, t, allow_partial, personal, overrides
        self.root: tuple[Any, str] = (None, "")
        self.doc: str | None = None
        self.consumed: set[str] = set()
        self.refusals: list[Refusal] = []
        self.consent: dict[str, Any] = {}

    def individual_parties(self, doc: dict[str, Any]) -> None:
        """The C3-name rule (the Go engine's individualParties): a party that is an individual or a sole trader is
        rendered only when the partner profile records the organisation's consent for that party; otherwise the
        message is refused (individual_party_not_consented). A party the template does not read needs no consent. The
        is_individual flags are the engine's to read."""
        parties = individual_parties(doc)
        flags = {p.flag for p in parties if p.flag}
        for p in parties:
            if p.flag:
                self.consumed.add(p.flag)
            if not p.individual or not self._reads(p.path, flags):
                continue
            if p.id and self.consent.get(p.id) is True:
                continue
            fld = p.path or "."
            if p.id:
                detail = (f"{fld} is an individual or a sole trader: its name is C3 personal data, rendered only when the connection's "
                          f"partner profile records the organisation's consent for this party (individual_name_consent for {p.id}); nothing was rendered")
            else:
                detail = (f"{fld} is an individual or a sole trader: its name is C3 personal data, and the party has no id, so no consent "
                          "in the connection's partner profile can name it; nothing was rendered")
            self.refuse("individual_party_not_consented", fld, detail, False)

    def _reads(self, path: str, flags: set[str]) -> bool:
        for c in self.consumed:
            if c in flags:
                continue
            if path == "" or c == path or c.startswith(path + ".") or c.startswith(path + "["):
                return True
        return False

    def refuse(self, code: str, f: str, detail: str, critical: bool) -> None:
        self.refusals.append(Refusal(code, self.t.ref, f, detail, self.doc, critical))

    def refused(self) -> RefusedError:
        return RefusedError(self.t.ref, self.doc, sorted(self.refusals, key=lambda r: (r.field.encode(), r.code.encode())))

    def prepare(self, doc: dict[str, Any]) -> dict[str, Any]:
        before = leaves(doc)
        for s in self.t.prepare:
            h = self.e.hooks.prepare.get(s["hook"])
            if h is None:
                self.refuse("hook_failed", "prepare:" + s["hook"], "the engine has no prepare hook of this name", False)
                return doc
            try:
                nxt, consumed = h(copy.deepcopy(doc), s.get("args", {}))
            except ValueError as e:
                self.refuse("hook_failed", "prepare:" + s["hook"], str(e), False)
                return doc
            try:
                pats = [parse_path(c, "pattern").segs for c in consumed]
            except ValueError as e:
                self.refuse("hook_failed", "prepare:" + s["hook"], f"the hook declared an invalid consumed path: {e}", False)
                return doc
            after = leaves(nxt)
            have = {norm_string(lf.norm) for lf in after}
            for lf in before:
                if any(matches(p, lf.norm) for p in pats) or norm_string(lf.norm) in have:
                    continue
                self.refuse("hook_dropped_field", lf.concrete, f"prepare hook {s['hook']} removed this value without consuming it", critical_segs(lf.norm) is not None)
            doc, before = nxt, after
        return doc

    def is_consumed(self, lf: Leaf) -> bool:
        return any(a in self.consumed for a in lf.ancestors)

    def fields(self, fs: list[dict[str, Any]], sc: tuple[Any, str], out: dict[str, Any]) -> None:
        for f in fs:
            disp = f.get("disposition")
            if disp == "unsupported":
                continue
            if f.get("each"):
                self.group(f, sc, out)
            elif disp == "mapped":
                v, c, ok = _get(sc, self.root, f["_source"])
                if not ok:
                    if f.get("required"):
                        self.refuse("missing_required", _at(sc, f["source"]), "the template requires this field", False)
                    continue
                self.consumed.add(c)
                self.write(f, out, v, c)
            elif disp == "defaulted":
                v, c, ok = (None, "", False)
                if f.get("_source"):
                    v, c, ok = _get(sc, self.root, f["_source"])
                if ok:
                    self.consumed.add(c)
                else:
                    v, c = copy.deepcopy(f.get("default")), f["target"]
                self.write(f, out, v, c)
            elif disp == "computed":
                ins: list[Any] = []
                first = f["target"]
                for i, x in enumerate(f["_inputs"]):
                    v, c, ok = _get(sc, self.root, x)
                    if ok:
                        self.consumed.add(c)
                    ins.append(v if ok else None)
                    if i == 0:
                        first = _at(sc, f["inputs"][0])
                h = self.e.hooks.field.get(f.get("hook", ""))
                if h is None:
                    self.refuse("hook_failed", first, f"the engine has no field hook {f.get('hook')}", False)
                    continue
                try:
                    v = h(ins, f.get("args", {}))
                except ValueError as e:
                    self.refuse("hook_failed", first, f"{f.get('hook')}: {e}", False)
                    continue
                if v is None:
                    if f.get("required"):
                        self.refuse("missing_required", first, "the template requires this field", False)
                    continue
                self.write(f, out, v, first)

    def group(self, f: dict[str, Any], sc: tuple[Any, str], out: dict[str, Any]) -> None:
        v, c, ok = _get(sc, self.root, f["_each"])
        if not ok:
            if f.get("required"):
                self.refuse("missing_required", _at(sc, f["each"]), "the template requires this field", False)
            return
        if not isinstance(v, list):
            self.refuse("type_mismatch", c, "each names an array", False)
            return
        items = []
        for i, e in enumerate(v):
            item: dict[str, Any] = {}
            self.fields(f.get("_fields", []), (e, f"{c}[{i}]"), item)
            items.append(item)
        try:
            _set(out, f["_target"], items)
        except ValueError as e:
            self.refuse("type_mismatch", c, str(e), False)

    def write(self, f: dict[str, Any], out: dict[str, Any], v: Any, fld: str) -> None:
        if f.get("code_list"):
            key = key_text(v)
            if key is None:
                self.refuse("type_mismatch", fld, f"code list {f['code_list']} translates text, numbers and booleans only", False)
                return
            cl = self.t.code_lists[f["code_list"]]
            code = None
            if cl.get("overridable") and key in self.overrides.get(f["code_list"], {}):
                code = self.overrides[f["code_list"]][key]
            elif key in cl.get("entries", {}):
                code = cl["entries"][key]
            if code is None:
                self.refuse("unmapped_code", fld, f"code {key!r} has no entry in code list {f['code_list']}; it is never guessed", is_critical(fld) is not None)
                return
            v = code
        if self.t.direction == "out" and class_rank(f.get("class", "")) >= 3 and not self.personal:
            self.refuse("personal_data_not_enabled", fld, f"{f.get('class')} data is written only when the connection's owner has enabled it", False)
            return
        try:
            _set(out, f["_target"], v)
        except ValueError as e:
            self.refuse("type_mismatch", fld, str(e), False)
