// Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
// SPDX-License-Identifier: Apache-2.0
// Exact decimals for quantities and money: Tubebe sends both as decimal strings (Money {amount, currency}, Quantity
// {value, unit}), and a connector must never round them through a float. Decimal is a BigInt with a scale.

export class Decimal {
  /** The value is units / 10^scale. */
  readonly units: bigint;
  readonly scale: number;

  private constructor(units: bigint, scale: number) {
    this.units = units;
    this.scale = scale;
  }

  /** Parses a decimal string ("12", "-0.5", "1.250", "2e3"); undefined when it is not one. */
  static parse(s: string): Decimal | undefined {
    const m = /^([+-]?)([0-9]+)(?:\.([0-9]*))?(?:[eE]([+-]?[0-9]+))?$/.exec(s.trim()) ?? /^([+-]?)()\.([0-9]+)(?:[eE]([+-]?[0-9]+))?$/.exec(s.trim());
    if (!m) return undefined;
    const frac = m[3] ?? "";
    let scale = frac.length - Number(m[4] ?? "0");
    let digits = `${m[2] ?? ""}${frac}` || "0";
    if (scale < 0) {
      digits += "0".repeat(-scale);
      scale = 0;
    }
    if (scale > 1000) return undefined;
    let units = BigInt(digits);
    if (m[1] === "-") units = -units;
    return new Decimal(units, scale);
  }

  static of(s: string): Decimal {
    const d = Decimal.parse(s);
    if (!d) throw new Error(`${JSON.stringify(s)} is not a decimal`);
    return d;
  }

  #at(scale: number): bigint {
    return this.units * 10n ** BigInt(scale - this.scale);
  }

  sign(): number {
    return this.units === 0n ? 0 : this.units < 0n ? -1 : 1;
  }

  cmp(o: Decimal): number {
    const s = Math.max(this.scale, o.scale);
    const a = this.#at(s);
    const b = o.#at(s);
    return a === b ? 0 : a < b ? -1 : 1;
  }

  add(o: Decimal): Decimal {
    const s = Math.max(this.scale, o.scale);
    return new Decimal(this.#at(s) + o.#at(s), s);
  }

  sub(o: Decimal): Decimal {
    const s = Math.max(this.scale, o.scale);
    return new Decimal(this.#at(s) - o.#at(s), s);
  }

  mul(o: Decimal): Decimal {
    return new Decimal(this.units * o.units, this.scale + o.scale);
  }

  /** Rounded to places decimals, halves away from zero (Go's big.Rat FloatString). */
  toFixed(places: number): string {
    let units: bigint;
    if (places >= this.scale) units = this.#at(places);
    else {
      const div = 10n ** BigInt(this.scale - places);
      const neg = this.units < 0n;
      const abs = neg ? -this.units : this.units;
      let q = abs / div;
      if ((abs % div) * 2n >= div) q += 1n;
      units = neg ? -q : q;
    }
    const neg = units < 0n;
    let digits = (neg ? -units : units).toString();
    if (places > 0) {
      digits = digits.padStart(places + 1, "0");
      digits = `${digits.slice(0, -places)}.${digits.slice(-places)}`;
    }
    // Go's FloatString keeps the sign of the value itself: -0.001 to two places is "-0.00".
    return `${neg || this.units < 0n ? "-" : ""}${digits}`;
  }

  /** The shortest exact decimal string (trailing zeros removed). */
  toString(): string {
    let s = this.toFixed(this.scale);
    if (s.includes(".")) s = s.replace(/0+$/, "").replace(/\.$/, "");
    return s === "-0" ? "0" : s;
  }
}
