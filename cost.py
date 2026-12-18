"""Estimate one request at https://antirefusal.com/en/pricing (2026-12-18)."""
import argparse
from decimal import Decimal


def estimate(input_tokens, output_tokens, cached=0):
    if not 0 <= cached <= input_tokens or output_tokens < 0:
        raise ValueError("Require 0 <= cached <= input and output >= 0.")
    # Cached tokens are a subset of input. 75 and 370 are nano-USD/token.
    nano = 75 * input_tokens + 370 * output_tokens
    units = max(1, (nano + 1000) // 2000)
    return Decimal(units * 2).scaleb(-6)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=int, help="All input, including cached tokens")
    parser.add_argument("output", type=int, help="All output, including reasoning")
    parser.add_argument("--cached", type=int, default=0, help="Subset of input; no discount")
    args = parser.parse_args()
    try:
        print(f"Estimated metered charge: ${estimate(args.input, args.output, args.cached):.6f}")
    except ValueError as exc:
        parser.error(str(exc))
