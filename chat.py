"""Send one request using account credit. No automatic retries."""
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

key = os.environ.get("ANTI_REFUSAL_API_KEY")
if not key:
    raise SystemExit("Set ANTI_REFUSAL_API_KEY first.")
body = {
    "model": "deepseek-v4.1-flash-uncensored",
    "messages": [{"role": "user", "content": "Reply with OK."}],
    "max_tokens": 64,
    "stream": False,
}
request = Request(
    "https://api.antirefusal.com/v1/chat/completions",
    data=json.dumps(body).encode(),
    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
)
try:
    with urlopen(request, timeout=60) as response:
        result = json.load(response)
    print(result["choices"][0]["message"]["content"])
    print(result.get("usage"))
except HTTPError as exc:
    try:
        error = json.load(exc).get("error", {})
        print("HTTP", exc.code, error.get("code"), "required_usd:", error.get("required_usd"))
    except (ValueError, AttributeError):
        print("HTTP", exc.code)
    raise SystemExit(1) from None
except (URLError, TimeoutError, KeyError, IndexError, ValueError, TypeError):
    raise SystemExit("No valid reply. Check recent usage before retrying.") from None
