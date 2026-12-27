"""Estimate one request at https://antirefusal.com/en/pricing (2026-12-26)."""
import argparse
from decimal import Decimal


# Nano-USD per token: (input, output).
RATES = {
    "deepseek-v4.1-flash-uncensored": (75, 150),
    "deepseek-v4.1-flash-1214": (75, 370),
    "qwen4-35b-uncensored": (85, 270),
    "glm-5.3-flash-uncensored": (200, 830),
    "glm-5.4-uncensored": (2000, 3660),
    "kimi-k3.1-pro-uncensored": (2320, 4650),
    "kimi-k3.1-pro": (2320, 4650),
}


def estimate(input_tokens, output_tokens, cached=0, model="deepseek-v4.1-flash-uncensored"):
    if not 0 <= cached <= input_tokens or output_tokens < 0:
        raise ValueError("Require 0 <= cached <= input and output >= 0.")
    # Cached tokens are a subset of input.
    rate_in, rate_out = RATES[model]
    nano = rate_in * input_tokens + rate_out * output_tokens
    units = max(1, (nano + 1000) // 2000)
    return Decimal(units * 2).scaleb(-6)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=int, help="All input, including cached tokens")
    parser.add_argument("output", type=int, help="All output, including reasoning")
    parser.add_argument("--cached", type=int, default=0, help="Subset of input; no discount")
    parser.add_argument("--model", choices=RATES, default="deepseek-v4.1-flash-uncensored", help="Model ID")
    args = parser.parse_args()
    try:
        print(f"Estimated metered charge: ${estimate(args.input, args.output, args.cached, args.model):.6f}")
    except ValueError as exc:
        parser.error(str(exc))
