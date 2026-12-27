"""Preview a request locally. Only --send calls Anti-Refusal and uses account credit."""
import argparse
import os
import sys

BASE = "https://api.antirefusal.com/v1"
MODELS = {
    "deepseek-v4.1-flash-uncensored": "deepseek-v4.1-flash-uncensored",
    "deepseek-v4.1-flash-1214": "deepseek-v4.1-flash-1214",
    "qwen4-35b-uncensored": "qwen4-35b-uncensored",
    "glm-5.3-flash-uncensored": "glm-5.3-flash-uncensored",
    "glm-5.4-uncensored": "glm-5.4-uncensored",
    "kimi-k3.1-pro-uncensored": "kimi-k3.1-pro-uncensored",
    "kimi-k3.1-pro": "kimi-k3.1-pro",
    "abliterated": "deepseek-v4.1-flash-uncensored",
    "original": "deepseek-v4.1-flash-1214"
}
PROCESSING = {
    "deepseek-v4.1-flash-uncensored": "The AI provider may use partners at peak times. It requires zero retention for this model. Requests can still be refused.",
    "deepseek-v4.1-flash-1214": "A partner of the AI provider handles every original-model request and may retain conversations. Never send personal or confidential data.",
    "qwen4-35b-uncensored": "The AI provider may use partners at peak times. It requires zero retention for this model. Requests can still be refused.",
    "glm-5.3-flash-uncensored": "The AI provider may use partners at peak times. It requires zero retention for this model. Requests can still be refused.",
    "glm-5.4-uncensored": "The provider processes requests only on its own servers and states that it does not store prompts or outputs.",
    "kimi-k3.1-pro-uncensored": "The AI provider may use partners at peak times. It requires zero retention for this model. Requests can still be refused. Input plus max output cannot exceed 655,360 tokens combined. A byte limit may also reject smaller requests.",
    "kimi-k3.1-pro": "A partner of the AI provider handles every original-model request and may retain conversations. Never send personal or confidential data."
}


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--model", choices=MODELS, default="abliterated")
    parser.add_argument("--stream", action="store_true", help="print chunks as they arrive")
    parser.add_argument("--send", action="store_true", help="send one prompt using account credit")
    args = parser.parse_args()
    model = MODELS[args.model]
    print(f"POST {BASE}/chat/completions | {model} | stream={args.stream}")
    print(PROCESSING[model])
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
