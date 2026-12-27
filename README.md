# Anti-Refusal API examples

[日本語](README.ja.md) · [Pricing and eligibility](https://antirefusal.com/en/pricing?utm_source=github&utm_medium=referral&utm_campaign=pilot&utm_content=readme-en) · [Registration and top-up status](https://antirefusal.com/en/status)

**Before your first top-up**, check [free trial eligibility](https://antirefusal.com/en/trial-terms). If places are available, verify your email and claim the trial without a card. It covers text on `deepseek-v4.1-flash-uncensored` only, with a request body of up to 256 KB and up to 8,192 output tokens per request. Try `python chat.py` below for a short reply.

Use OpenAI-compatible Chat Completions. The credit requirements below apply after a top-up. Before that, the trial reservation depends on the request size and output limit. Input includes cached tokens; output includes reasoning.

| Model | Model ID | Input / output per 1M tokens | Required credit: default (`max_tokens=1`) | Function calling |
|---|---|---|---|---|
| [DeepSeek V4.1 Flash 1214 Abliterated](https://antirefusal.com/en/models/deepseek-v4-1-flash-1214-abliterated) | `deepseek-v4.1-flash-uncensored` | $0.075 / $0.15 | $0.098304 ($0.078644) | Supported |
| [DeepSeek V4.1 Flash 1214](https://antirefusal.com/en/models/deepseek-v4-1-flash-1214) | `deepseek-v4.1-flash-1214` | $0.075 / $0.37 | $0.127140 ($0.078644) | Supported |
| [Qwen4 35B Uncensored](https://antirefusal.com/en/models/qwen4-35b-uncensored) | `qwen4-35b-uncensored` | $0.085 / $0.27 | $0.124520 ($0.089130) | Supported |
| [GLM 5.3 Flash Uncensored](https://antirefusal.com/en/models/glm-5-3-flash-uncensored) | `glm-5.3-flash-uncensored` | $0.20 / $0.83 | $0.318506 ($0.209718) | Supported |
| [GLM 5.4 Uncensored](https://antirefusal.com/en/models/glm-5-4-uncensored) | `glm-5.4-uncensored` | $2.00 / $3.66 | $2.576876 ($2.097156) | Unconfirmed |
| [Kimi K3.1 Pro Uncensored](https://antirefusal.com/en/models/kimi-k3-1-pro-uncensored) | `kimi-k3.1-pro-uncensored` | $2.32 / $4.65 | $2.129920 ($1.520440) | Supported |
| [Kimi K3.1 Pro](https://antirefusal.com/en/models/kimi-k3-1-pro) | `kimi-k3.1-pro` | $2.32 / $4.65 | $3.042182 ($2.432702) | Supported |

[Public catalog](https://antirefusal.com/models.json), effective 2026-12-26. The API reserves credit at the start and charges for actual usage. Cached and fresh input have the same rate. [Processing, retention and verification scope](SETUP.md)

**Prepaid from $5.** Each top-up is valid for 150 days. No automatic top-ups. [Model IDs and rates (JSON)](https://antirefusal.com/models.json)

[Anti-Refusal](https://antirefusal.com/en/) is a prepaid API for individual developers. To use LiteLLM, [preview the request offline](LITELLM.md) or send a prompt through the OpenAI-compatible route. The [Python example](litellm_chat.py) sends nothing until you add `--send`.

## Set up a coding agent or the AI SDK

[OpenCode V2, Pi, Hermes Agent, OpenClaw and oh-my-pi](SETUP.md) · [OpenAPI specification](openapi.json)

Choose a model and [export settings offline](client_settings.py) without changing your current configuration. Preview one [AI SDK request](chat-ai-sdk.mjs) with `node chat-ai-sdk.mjs original`. Only `--send` sends a request. The original model requires a top-up. Check the [processing and retention policy for each model](SETUP.md) first.

## Use an uncensored model in OpenCode

Run DeepSeek V4.1 Flash 1214 Abliterated in OpenCode 1.x or 2.x over an OpenAI-compatible API. It costs $0.075 per million input tokens and $0.15 per million output tokens.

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

Save one of them as `opencode.json` in your project folder and set `ANTI_REFUSAL_API_KEY` with your local secret manager. Requests use valid trial credit first, then prepaid credit.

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

Preview and copy a configuration for free. Requests use unexpired trial credit first, then prepaid credit.

Choose a model for [OpenCode](https://antirefusal.com/en/client-config?client=opencode) or [Cline](https://antirefusal.com/en/client-config?client=cline). Check the resulting ID against the table above.

We pause new registrations and top-ups when total top-ups across all accounts reach **$1,000**. Refunded amounts still count toward that total. You can keep using existing credit. Check availability before registering or adding credit.

[Rates, limits and registration policy](https://antirefusal.com/en/pricing#limits)

## Try a short prompt

1. Check [age and region requirements](https://antirefusal.com/en/pricing#regions). This API is for individual developers, including freelancers. Only you may use your credit. Keep keys out of apps you distribute and never let customers generate replies with your credit.
2. [Create an account or sign in](https://api.antirefusal.com/pay/?lang=en), verify your email and claim trial credit or add funds. Create a key under **API keys & setup**. You can keep using the same key after a top-up.
3. Start in an empty folder. Follow the steps for **one client and the model you selected**. Keep personal and confidential data out of prompts. A partner processes every Original request and may retain conversations.

### OpenCode V2 CLI

For OpenCode 2.x, save [opencode.example.json](opencode.example.json) as `opencode.json`. In an existing project, merge only `providers.antirefusal`. For 1.x, use the [1.x settings](https://antirefusal.com/settings/opencode-v1.json).

Set `ANTI_REFUSAL_API_KEY` with your local secret manager. This example uses `deepseek-v4.1-flash-uncensored`. To change models, replace the ID after `antirefusal/`.

```sh
opencode --standalone run --title "API check" --model antirefusal/deepseek-v4.1-flash-uncensored "Reply with OK."
```

[OpenCode setup guide (Abliterated example)](https://antirefusal.com/en/guides/opencode)

### Cline

Select **OpenAI Compatible** in Cline. Set **Base URL** to `https://api.antirefusal.com/v1` and put the key only in Cline’s API key field. Enter the **Model ID** for your selection:

Example: `deepseek-v4.1-flash-uncensored`

Turn off auto-approval. Start a new task and send `Reply with OK.` [Cline setup guide (Abliterated example)](https://antirefusal.com/en/guides/cline)

### Check the charge

After the reply, open **Activity → Recent API usage**. Check the model, token counts and charge before retrying. A single prompt can trigger several paid requests. History and tool results can add input tokens.

## Send one HTTP request

These OpenAI-compatible Chat Completions scripts use DeepSeek Abliterated by default, independently of your client settings. For another model, set `model` to its ID from the table above before running a script. The Responses API is unsupported. Set `ANTI_REFUSAL_API_KEY` with your local secret manager and run one example from this repository.

```sh
python chat.py
```

Alternatively, use `node chat.mjs` with built-in fetch or `bash chat.sh` with curl. Python and JavaScript print the first reply and usage; curl prints the full JSON. After a disconnect, check recent usage before retrying. For HTTP 402 check `error.required_usd`; for 429 check `error.code` before retrying. Never publish a key, a full error dump or a request log.

## Compare costs and generate settings

Uncensored and Abliterated models are tuned for fewer refusals. They can still decline requests. Version pinning is unconfirmed. Check [model-specific processing and retention](SETUP.md) before use.

| Free tool | Try it without an API key |
|---|---|
| [LLM API cost comparison](https://antirefusal.com/en/compare) | Enter your own rates. Compare the first call with a reused prompt and find where the other plan costs less. |
| [OpenCode cost calculator](https://antirefusal.com/en/opencode-cost) | Add the calls in a turn, including retries. Check per-request rounding before summing. |
| [Client config generator](https://antirefusal.com/en/client-config) | Choose a model and a client. Copy the settings and keep the key in your own environment. |

For offline use, select [anti-refusal-tools.html](anti-refusal-tools.html), choose **Download raw file** on GitHub and open it in your browser. The comparison, calculator and settings generator share your model selection. Older releases retain their original rates and settings.

Earlier client tests used simulated replies with DeepSeek. [Versions, scope and cost examples](CLIENTS.md).

## Check the cost offline

```sh
python cost.py 10000 100 --cached 9000
```

The example uses **DeepSeek V4.1 Flash 1214 Abliterated** by default and costs **$0.000766** after rounding. To change rates, pass `--model` with an ID from the table. Cached tokens are part of total input. Include reasoning in output. The calculator does not check limits or available credit. Calculate each request separately before adding charges.

Earlier DeepSeek connection checks used simulated replies on 2026-12-18, including OpenCode 2.6.1 streaming to a local test endpoint. Sources: [rates and setup](https://antirefusal.com/en/pricing#connect), [model](https://antirefusal.com/en/), OpenCode [providers](https://opencode.ai/docs/providers) and [config](https://opencode.ai/docs/config).

## Free examples for chat apps

[Four scripted scenes](https://antirefusal.com/en/roleplay) · [12 character cards and a comparison sheet](roleplay/README.md)
