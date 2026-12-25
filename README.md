# Anti-Refusal API examples: Qwen4 35B, DeepSeek V4.1 Flash, GLM and Kimi

[日本語](README.ja.md) · [Pricing and eligibility](https://antirefusal.com/en/pricing?utm_source=github&utm_medium=referral&utm_campaign=pilot&utm_content=readme-en) · [Registration and top-up status](https://antirefusal.com/en/status)

**Qwen4 35B: $0.085 per million input tokens and $0.27 per million output tokens. DeepSeek V4.1 Flash: $0.075 and $0.37.** Cached input costs the same as fresh input. Output includes reasoning.

Anti-Refusal offers six text models through OpenAI-compatible Chat Completions, all with one key and one prepaid balance. If you’re looking for an uncensored API, choose an **Uncensored** or **Abliterated** model. These are tuned for fewer refusals, but requests can still be declined. Version pinning is unconfirmed.

| Model | Model ID | Input / output per 1M tokens | Balance needed to start: default output limit (`max_tokens=1`) |
|---|---|---|---|
| [DeepSeek V4.1 Flash 1214 Abliterated](https://antirefusal.com/en/models/deepseek-v4-1-flash-1214-abliterated) | `deepseek-v4.1-flash-uncensored` | $0.075 / $0.37 | $0.127140 ($0.078644) |
| [DeepSeek V4.1 Flash 1214](https://antirefusal.com/en/models/deepseek-v4-1-flash-1214) | `deepseek-v4.1-flash-1214` | $0.075 / $0.37 | $0.127140 ($0.078644) |
| [Qwen4 35B Uncensored](https://antirefusal.com/en/models/qwen4-35b-uncensored) | `qwen4-35b-uncensored` | $0.085 / $0.27 | $0.124520 ($0.089130) |
| [GLM 5.3 Flash Uncensored](https://antirefusal.com/en/models/glm-5-3-flash-uncensored) | `glm-5.3-flash-uncensored` | $0.20 / $0.83 | $0.318506 ($0.209718) |
| [Kimi K3.1 Pro Uncensored](https://antirefusal.com/en/models/kimi-k3-1-pro-uncensored) | `kimi-k3.1-pro-uncensored` | $2.32 / $4.65 | $2.129920 ($1.520440) |
| [Kimi K3.1 Pro](https://antirefusal.com/en/models/kimi-k3-1-pro) | `kimi-k3.1-pro` | $2.32 / $4.65 | $3.042182 ($2.432702) |

To try Qwen4 35B, set `model` to `qwen4-35b-uncensored`. [Rates, limits and data handling for every model](https://antirefusal.com/en/pricing). The original `qwen4-35b` has been unavailable since 2026-12-25: our upstream provider no longer lists it. Requests to it return HTTP 503 without a charge. `qwen4-35b-uncensored` is still available.

**Prepaid from $5.** Each top-up is valid for 150 days. No automatic top-ups. [Model IDs and rates (JSON)](https://antirefusal.com/models.json)

[Anti-Refusal](https://antirefusal.com/en/) is a prepaid API for individual developers. To use LiteLLM, [preview the request offline](LITELLM.md) or try one paid prompt through the OpenAI-compatible route. The [Python example](litellm_chat.py) sends nothing until you add `--send`.

## Set up a coding agent or the AI SDK

[OpenCode V2, Pi, Hermes Agent, OpenClaw and oh-my-pi](SETUP.md) · [OpenAPI specification](openapi.json)

Choose a model and [export settings offline](client_settings.py) without changing your current configuration. Preview one [AI SDK request](chat-ai-sdk.mjs) with `node chat-ai-sdk.mjs original`. Only `--send` uses paid credit. Check the [processing and retention policy for each model](SETUP.md) first.

## Use an uncensored model in OpenCode

Run DeepSeek V4.1 Flash 1214 Abliterated in OpenCode 1.x or 2.x over an OpenAI-compatible API. It costs $0.075 per million input tokens and $0.37 per million output tokens.

The two versions use different config formats, so check yours first.

```sh
opencode --version
```

### opencode.json for OpenCode 1.x

```json
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "antirefusal": {
      "name": "Anti-Refusal",
      "npm": "@ai-sdk/openai-compatible",
      "options": {
        "baseURL": "https://api.antirefusal.com/v1",
        "apiKey": "{env:ANTI_REFUSAL_API_KEY}"
      },
      "models": {
        "deepseek-v4.1-flash-uncensored": {
          "name": "DeepSeek V4.1 Flash 1214 Abliterated",
          "limit": {
            "context": 1048576,
            "output": 131072
          }
        }
      }
    }
  }
}
```

### opencode.json for OpenCode 2.x

```json
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "antirefusal": {
      "name": "Anti-Refusal",
      "env": [
        "ANTI_REFUSAL_API_KEY"
      ],
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "https://api.antirefusal.com/v1"
      },
      "models": {
        "deepseek-v4.1-flash-uncensored": {
          "name": "DeepSeek V4.1 Flash 1214 Abliterated",
          "limit": {
            "context": 1048576,
            "output": 131072
          }
        }
      }
    }
  }
}
```

Save one of them as `opencode.json` in your project folder and set `ANTI_REFUSAL_API_KEY` with your local secret manager. A prompt uses prepaid credit.

OpenCode 1.x:

```sh
opencode run --model antirefusal/deepseek-v4.1-flash-uncensored "Reply with OK."
```

OpenCode 2.x:

```sh
opencode --standalone run --title "API check" --model antirefusal/deepseek-v4.1-flash-uncensored "Reply with OK."
```

[All models, 1.x](https://antirefusal.com/settings/opencode-v1.json) · [All models, 2.x](opencode.example.json) · [Setup steps](https://antirefusal.com/en/guides/opencode)

## Connect OpenCode or Cline

Preview and copy a configuration for free. Sending a prompt uses prepaid credit.

| Client | Qwen4 35B Uncensored | DeepSeek Original | DeepSeek Abliterated |
|---|---|---|---|
| OpenCode V2 | [Qwen4](https://antirefusal.com/en/client-config?client=opencode&model=qwen4-35b-uncensored) | [Original](https://antirefusal.com/en/client-config?client=opencode&model=original) | [Abliterated](https://antirefusal.com/en/client-config?client=opencode) |
| Cline | [Qwen4](https://antirefusal.com/en/client-config?client=cline&model=qwen4-35b-uncensored) | [Original](https://antirefusal.com/en/client-config?client=cline&model=original) | [Abliterated](https://antirefusal.com/en/client-config?client=cline) |

One request with 10,000 fresh input tokens and 100 output tokens costs **$0.000788** after rounding.

We pause new registrations and top-ups when total top-ups across all accounts reach **$1,000**. Refunded amounts still count toward that total. You can keep using existing credit. Check availability before registering or adding credit.

[Rates and usage limits](https://antirefusal.com/en/pricing#limits) and registration policy as of 2026-12-20.

## Try a short prompt

1. Check [age and region requirements](https://antirefusal.com/en/pricing#regions). This API is for individual developers, including freelancers. Only you may use your credit. Keep keys out of apps you distribute and never let customers generate replies with your credit.
2. [Create an account or sign in](https://api.antirefusal.com/pay/?lang=en), verify your email and select **Add credit**. Once your balance updates, create a key under **API keys & setup**.
3. Start in an empty folder. Follow the steps for **one client and the model you selected**. Keep personal and confidential data out of prompts. A partner processes every Original request and may retain conversations.

### OpenCode V2 CLI

Save the OpenCode settings you selected above as `opencode.json`. For all six models, save [opencode.example.json](opencode.example.json) under that name. In an existing project, merge only `providers.antirefusal`. Set `ANTI_REFUSAL_API_KEY` with your local secret manager. Run **only the command for your configured model** in the project folder.

**Qwen4 35B Uncensored**

```sh
opencode --standalone run --title "API check" --model antirefusal/qwen4-35b-uncensored "Reply with OK."
```

**Original**

```sh
opencode --standalone run --title "API check" --model antirefusal/deepseek-v4.1-flash-1214 "Reply with OK."
```

**Abliterated**

```sh
opencode --standalone run --title "API check" --model antirefusal/deepseek-v4.1-flash-uncensored "Reply with OK."
```

[OpenCode setup guide (Abliterated example)](https://antirefusal.com/en/guides/opencode)

### Cline

Select **OpenAI Compatible** in Cline. Set **Base URL** to `https://api.antirefusal.com/v1` and put the key only in Cline’s API key field. Enter the **Model ID** for your selection:

- Qwen4 35B Uncensored: `qwen4-35b-uncensored`
- Original: `deepseek-v4.1-flash-1214`
- Abliterated: `deepseek-v4.1-flash-uncensored`

Turn off auto-approval. Start a new task and send `Reply with OK.` [Cline setup guide (Abliterated example)](https://antirefusal.com/en/guides/cline)

### Check the charge

After the reply, open **Activity → Recent API usage**. Check the model, token counts and charge before retrying. A single prompt can trigger several paid requests. History and tool results can add input tokens.

## Send one paid HTTP request

These OpenAI-compatible Chat Completions scripts use DeepSeek Abliterated by default, independently of your client settings. For another model, set `model` to its ID (for example `qwen4-35b-uncensored`) before running a script. The Responses API is unsupported. Set `ANTI_REFUSAL_API_KEY` with your local secret manager and run one example from this repository.

```sh
python chat.py
```

Alternatively, use `node chat.mjs` with built-in fetch or `bash chat.sh` with curl. Python and JavaScript print the first reply and usage; curl prints the full JSON. After a disconnect, check recent usage before retrying. For HTTP 402 check `error.required_usd`; for 429 check `error.code` before retrying. Never publish a key, a full error dump or a request log.

## Choose a model

All six models use the same API key. See the [table above](#anti-refusal-api-examples-qwen4-35b-deepseek-v41-flash-glm-and-kimi) for IDs, rates and the balance needed to start a request. Each HTTP example makes a single request; change only the `model` value.

| Models | Conversation handling |
|---|---|
| `deepseek-v4.1-flash-uncensored`, `qwen4-35b-uncensored`, `glm-5.3-flash-uncensored`, `kimi-k3.1-pro-uncensored` | The AI provider may use partners at peak times. It requires zero retention for these models. |
| `deepseek-v4.1-flash-1214`, `kimi-k3.1-pro` | A partner of the AI provider processes every request and may retain conversations. |

Uncensored and Abliterated models are tuned for fewer refusals. Requests may still be declined. Version pinning is unconfirmed. Kimi K3.1 Pro Uncensored accepts at most 655,360 tokens of input plus output. Keep personal and confidential information out of all models. [Compare data handling](https://antirefusal.com/en/pricing#faq).

## Compare costs and generate settings

**With DeepSeek, 100,000 input tokens + 1,000 output tokens cost $0.007870 on the first request.** Anti-Refusal charges $0.075 per million input tokens, even with zero cache hits. See how a different plan changes the total:

| Free tool | Try it without an API key |
|---|---|
| [LLM API cost comparison](https://antirefusal.com/en/compare) | Enter your own rates. Compare the first call with a reused prompt and find where the other plan costs less. |
| [OpenCode cost calculator](https://antirefusal.com/en/opencode-cost) | Add the calls in a turn, including retries. Check per-request rounding before summing. |
| [Client config generator](https://antirefusal.com/en/client-config) | Choose a model and a client. Copy the settings and keep the key in your own environment. |

**Offline (DeepSeek rates only, built 2026-12-20):** [Download the single HTML file](https://github.com/AntiRefusalAPI/chat-completions-examples/releases/download/v2026.12.20/anti-refusal-tools.html) and open it in a modern browser. All three tools run locally. Links to documentation open online. No installation, account or API key is needed to use the tools. Language options: English, 日本語, 简体中文, 繁體中文, 한국어, Español, Português.

[Download the code and cost demo](https://github.com/AntiRefusalAPI/chat-completions-examples/releases/download/v2026.12.20/try.html) to compare sample answers offline. The examples are scripted. The demo makes no API calls.

> The signup cap in v2026.12.18 has been removed. Downloads do not update automatically. [Check current availability and payment terms](https://antirefusal.com/en/pricing).

The comparison starts with a fictional plan. At the example rates, 31,625 reused tokens bring it level with our price. At 31,626 it costs less. [Check the math](https://antirefusal.com/en/guides/cache-break-even) or [browse 30 guides](https://antirefusal.com/en/guides).

Settings cover OpenCode, Cline, Aider, Continue, Goose, Kilo Code, Cherry Studio, Open WebUI, LibreChat and AnythingLLM. We checked six command-line clients and four connection components against a mock API. [Tested versions, scope and examples](CLIENTS.md).

## Check the cost offline

```sh
python cost.py 10000 100 --cached 9000
```

The default is DeepSeek: at **$0.075 per million standard input tokens** and **$0.37 per million output tokens**, this example comes to $0.000788 after rounding. Add `--model qwen4-35b-uncensored` for Qwen4 35B rates. Cached tokens are already part of the first argument and cost the same as fresh input. Include reasoning in output. The calculator does not check whether a request fits the model or your balance. For a session, calculate each request separately before adding charges.

Verified on 2026-12-18 with simulated replies, including OpenCode 2.6.1 streaming to a local test endpoint. Sources: [rates and setup](https://antirefusal.com/en/pricing#connect), [model](https://antirefusal.com/en/), OpenCode [providers](https://opencode.ai/docs/providers) and [config](https://opencode.ai/docs/config).

## Free examples for chat apps

[Four scripted scenes](https://antirefusal.com/en/roleplay) · [12 character cards and a comparison sheet](roleplay/README.md)
