"""Lagarias's inequality, checked by brute force.

Lagarias (2002) showed that the Riemann Hypothesis is equivalent to

    sigma(n) <= H_n + exp(H_n) * ln(H_n)      for every n >= 1,

with equality only at n = 1. sigma(n) is the sum of the divisors of n and
H_n = 1 + 1/2 + ... + 1/n.

This script checks the inequality for every n up to a limit and records how
close it comes to failing. A finite check proves nothing about the Riemann
Hypothesis. It shows what the statement says, and where it is tight.

Usage: python lagarias.py [limit]     (default 1_000_000)
Writes lagarias.json next to this file. Standard library only.
"""
import json
import math
import sys
import time
from pathlib import Path


def divisor_sums(limit: int) -> list[int]:
    sigma = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for multiple in range(d, limit + 1, d):
            sigma[multiple] += d
    return sigma


def main() -> None:
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    started = time.time()
    sigma = divisor_sums(limit)

    harmonic = 0.0
    violations = []
    records = []          # n where sigma(n)/bound reaches a new maximum (n >= 2)
    best_ratio = 0.0
    sample = []           # thinned points for the chart

    for n in range(1, limit + 1):
        harmonic += 1.0 / n
        bound = harmonic + math.exp(harmonic) * math.log(harmonic)
        ratio = sigma[n] / bound
        if n > 1 and sigma[n] >= bound:
            violations.append(n)
        if n > 1 and ratio > best_ratio:
            best_ratio = ratio
            records.append({"n": n, "sigma": sigma[n], "bound": round(bound, 3),
                            "ratio": round(ratio, 6)})
        if n <= 200 or n % max(1, limit // 2000) == 0:
            sample.append([n, sigma[n], round(bound, 2)])

    result = {
        "statement": "sigma(n) <= H_n + exp(H_n) * ln(H_n)",
        "source": "J. C. Lagarias, An Elementary Problem Equivalent to the "
                  "Riemann Hypothesis, Amer. Math. Monthly 109 (2002)",
        "limit": limit,
        "violations": violations,
        "tightest": records[-1] if records else None,
        "records": records,
        "sample": sample,
        "seconds": round(time.time() - started, 1),
    }
    out = Path(__file__).with_name("lagarias.json")
    out.write_text(json.dumps(result), encoding="utf-8")

    print(f"checked n = 1 .. {limit:,}")
    print(f"violations: {len(violations)}")
    print("record-tight n (sigma / bound):")
    for r in records:
        print(f"  n = {r['n']:>9,}  sigma = {r['sigma']:>10,}  "
              f"bound = {r['bound']:>14,.3f}  ratio = {r['ratio']:.6f}")
    print(f"{result['seconds']} s, wrote {out.name}")


if __name__ == "__main__":
    main()
