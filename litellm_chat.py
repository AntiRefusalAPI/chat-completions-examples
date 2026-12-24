"""Preview a request locally. Only --send calls Anti-Refusal and uses prepaid credit."""
import argparse
import os
import sys

BASE = "https://api.antirefusal.com/v1"
MODELS = {
    "abliterated": "deepseek-v4.1-flash-uncensored",
    "original": "deepseek-v4.1-flash-1214",
    "qwen4-35b-uncensored": "qwen4-35b-uncensored",
    "qwen4-35b": "qwen4-35b",
    "glm-5.3-flash-uncensored": "glm-5.3-flash-uncensored",
    "kimi-k3.1-pro-uncensored": "kimi-k3.1-pro-uncensored",
    "kimi-k3.1-pro": "kimi-k3.1-pro",
}
# A partner processes every request to these models and may retain conversations.
ORIGINALS = {"deepseek-v4.1-flash-1214", "qwen4-35b", "kimi-k3.1-pro"}


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--model", choices=MODELS, default="abliterated")
    parser.add_argument("--stream", action="store_true", help="print chunks as they arrive")
    parser.add_argument("--send", action="store_true", help="send one paid prompt")
    args = parser.parse_args()
    model = MODELS[args.model]
    print(f"POST {BASE}/chat/completions | {model} | stream={args.stream}")
    if model in ORIGINALS:
        print("A partner processes every Original request and may retain conversations.")
    else:
        print("The AI provider may use partners at peak times and requires zero retention for this model.")
    if not args.send:
        print("Preview only. Nothing sent. Check eligibility and rates: https://antirefusal.com/en/pricing")
        return 0
    key = os.environ.get("ANTI_REFUSAL_API_KEY", "").strip()
    if not key:
        print("Set ANTI_REFUSAL_API_KEY in your environment first.", file=sys.stderr)
        return 2
    os.environ["LITELLM_LOCAL_MODEL_COST_MAP"] = "True"
    os.environ["LITELLM_TELEMETRY"] = "False"
    from litellm import completion

    try:
        response = completion(
            model="openai/" + model,
            api_base=BASE,
            api_key=key,
            messages=[{"role": "user", "content": "Reply with just OK."}],
            max_tokens=128,
            stream=args.stream,
            num_retries=0,
            timeout=45,
            **({"stream_options": {"include_usage": True}} if args.stream else {}),
        )
        if args.stream:
            usage = None
            for part in response:
                if part.choices:
                    print(part.choices[0].delta.content or "", end="", flush=True)
                usage = getattr(part, "usage", None) or usage
            print()
        else:
            print(response.choices[0].message.content or "")
            usage = response.usage
        if usage:
            print(f"Input: {usage.prompt_tokens} | Output (including reasoning): {usage.completion_tokens}")
        else:
            print("No token counts returned. Check Usage in your account.")
    except Exception as exc:
        code = getattr(exc, "status_code", None)
        status = f"HTTP {code}" if isinstance(code, int) else "Request interrupted"
        print(f"{status}. Check Usage before retrying. https://antirefusal.com/en/docs", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
