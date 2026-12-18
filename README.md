# Anti-Refusal API examples

[日本語](README.ja.md) · [Rates, eligibility and availability](https://antirefusal.com/en/pricing?utm_source=github&utm_medium=referral&utm_campaign=pilot&utm_content=readme-en)

We operate Anti-Refusal, a prepaid Chat Completions API for individual developers, including freelancers. Only you may use your API credit. Never distribute a key with an app or let customers generate responses using your credit. The pilot is limited to five accounts. The Responses API is not supported.

## Check the cost offline

```sh
python cost.py 10000 100 --cached 9000
```

At **$0.075 per million standard input tokens** and **$0.37 per million output tokens**, this example comes to $0.000788 after rounding. Cached tokens are already part of the first argument and cost the same as fresh input. Include reasoning in output. The calculator does not check whether a request fits the model or your balance. For a session, calculate each request separately before adding charges.

## Choose a model

Both DeepSeek V4.1 Flash 1214 models use the same API key and rates. Each HTTP example makes a single request to the Abliterated model. To try the original, change only the `model` value before running the example.

| Model | `model` | Conversation handling |
|---|---|---|
| Abliterated | `deepseek-v4.1-flash-uncensored` | Refuseless may use partners at peak times and requires zero retention. |
| Original | `deepseek-v4.1-flash-1214` | A partner processes every request and may retain conversations. |

The Abliterated model is tuned for fewer refusals. Requests may still be declined. Version pinning is unconfirmed. Keep personal and confidential information out of both models. [Compare data handling](https://antirefusal.com/en/pricing#faq).

## Send one paid request

Check availability, eligibility and usage limits. Register and verify your email before your first top-up. Prepay from $5, valid for 150 days per top-up. Set `ANTI_REFUSAL_API_KEY` via your local secret manager. Pick **one** example; each invocation can incur a separate charge.

```sh
python chat.py
```

Alternatively, use `node chat.mjs` with built-in fetch or `bash chat.sh` with curl. Python and JavaScript print the first reply and usage; curl prints the full JSON. After a disconnect, check recent usage before retrying. For HTTP 402 check `error.required_usd`; for 429 check `error.code` before retrying. Never publish a key, a full error dump or a request log.

## OpenCode V2

In an empty project save [opencode.example.json](opencode.example.json) as `opencode.json`. In an existing project merge just `providers.antirefusal`. With the key available in the environment, use `/models` to select `antirefusal/deepseek-v4.1-flash-uncensored` or `antirefusal/deepseek-v4.1-flash-1214`. Ask for an OK reply in a new conversation. Agent history and tool results may count as input.

Verified on 2026-12-18 with simulated replies, including OpenCode 2.6.1 streaming to a local test endpoint. Sources: [rates and setup](https://antirefusal.com/en/pricing#connect), [model](https://antirefusal.com/en/), OpenCode [providers](https://opencode.ai/docs/providers) and [config](https://opencode.ai/docs/config).
