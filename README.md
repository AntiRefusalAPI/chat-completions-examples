# Anti-Refusal API examples

[日本語](README.ja.md) · [Pricing and eligibility](https://antirefusal.com/en/pricing?utm_source=github&utm_medium=referral&utm_campaign=pilot&utm_content=readme-en) · [Registration and top-up status](https://antirefusal.com/en/status)

An untouched breakfast comes back down the service lift every morning. The order slip says room nine. Ada’s hotel only goes up to eight. Do you check the dining room receipts or listen in on the next order?

**[Choose a reply](https://antirefusal.com/en/roleplay)** in four short scenes with Ada, Nina, Maura and Ivo. These are scripted stories with no live model calls. No API key, chat history or personal details needed. [Get all 12 character cards and the comparison sheet](roleplay/README.md).

## Use the API

Choose a client and a DeepSeek V4.1 Flash 1214 model. You can preview and copy the settings for free, without an account or API key. Sending a prompt to the API uses prepaid credit.

| Client | Original settings | Abliterated settings |
|---|---|---|
| OpenCode V2 | [Original](https://antirefusal.com/en/client-config?client=opencode&model=original) | [Abliterated](https://antirefusal.com/en/client-config?client=opencode) |
| Cline | [Original](https://antirefusal.com/en/client-config?client=cline&model=original) | [Abliterated](https://antirefusal.com/en/client-config?client=cline) |

**The minimum top-up is $5.** The full amount goes toward API usage and is valid for 150 days from the time it’s added. There’s no automatic top-up.

Both models cost **$0.075 per million input tokens** from the first request, including cached input, and **$0.37 per million output tokens**, including reasoning. For example, one request with 10,000 fresh input tokens and 100 output tokens costs **$0.000788** after rounding.

We pause new registrations and top-ups when total top-ups across all accounts reach **$1,000**. Refunded amounts still count toward that total. You can keep using existing credit. Check availability before registering or adding credit.

[Rates and usage limits](https://antirefusal.com/en/pricing#limits) and registration policy as of 2026-12-19.

## Try a short prompt

1. Check [age and region requirements](https://antirefusal.com/en/pricing#regions). This API is for individual developers, including freelancers. Only you may use your credit. Keep keys out of apps you distribute and never let customers generate replies with your credit.
2. [Create an account or sign in](https://api.antirefusal.com/pay/?lang=en), verify your email and select **Add credit**. Once your balance updates, create a key under **API keys & setup**.
3. Start in an empty folder. Follow the steps for **one client and the model you selected**. Keep personal and confidential data out of prompts. A partner processes every Original request and may retain conversations.

### OpenCode V2 CLI

Save the OpenCode settings you selected above as `opencode.json`. For both models, save [opencode.example.json](opencode.example.json) under that name. In an existing project, merge only `providers.antirefusal`. Set `ANTI_REFUSAL_API_KEY` with your local secret manager. Run **only the command for your configured model** in the project folder.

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

- Original: `deepseek-v4.1-flash-1214`
- Abliterated: `deepseek-v4.1-flash-uncensored`

Turn off auto-approval. Start a new task and send `Reply with OK.` [Cline setup guide (Abliterated example)](https://antirefusal.com/en/guides/cline)

### Check the charge

After the reply, open **Activity → Recent API usage**. Check the model, token counts and charge before retrying. A single prompt can trigger several paid requests. History and tool results can add input tokens.

## Send one paid HTTP request

These OpenAI-compatible Chat Completions scripts use Abliterated by default, independently of your client settings. For Original, set `model` to `deepseek-v4.1-flash-1214` before running a script. The Responses API is unsupported. Set `ANTI_REFUSAL_API_KEY` with your local secret manager and run one example from this repository.

```sh
python chat.py
```

Alternatively, use `node chat.mjs` with built-in fetch or `bash chat.sh` with curl. Python and JavaScript print the first reply and usage; curl prints the full JSON. After a disconnect, check recent usage before retrying. For HTTP 402 check `error.required_usd`; for 429 check `error.code` before retrying. Never publish a key, a full error dump or a request log.

## Choose a model

Both DeepSeek V4.1 Flash 1214 models use the same API key and rates. Each HTTP example makes a single request to the Abliterated model. To try the original, change only the `model` value before running the example.

| Model | `model` | Conversation handling |
|---|---|---|
| Abliterated | `deepseek-v4.1-flash-uncensored` | Refuseless may use partners at peak times and requires zero retention. |
| Original | `deepseek-v4.1-flash-1214` | A partner processes every request and may retain conversations. |

The Abliterated model is tuned for fewer refusals. Requests may still be declined. Version pinning is unconfirmed. Keep personal and confidential information out of both models. [Compare data handling](https://antirefusal.com/en/pricing#faq).

## Compare costs and generate settings

**100,000 input tokens + 1,000 output tokens cost $0.007870 on the first request.** Anti-Refusal charges $0.075 per million input tokens, even with zero cache hits. See how a different plan changes the total:

| Free tool | Try it without an API key |
|---|---|
| [LLM API cost comparison](https://antirefusal.com/en/compare) | Enter your own rates. Compare the first call with a reused prompt and find where the other plan costs less. |
| [OpenCode cost calculator](https://antirefusal.com/en/opencode-cost) | Add the calls in a turn, including retries. Check per-request rounding before summing. |
| [Client config generator](https://antirefusal.com/en/client-config) | Choose a model and a client. Copy the settings and keep the key in your own environment. |

**Offline:** [Download the single HTML file](https://github.com/AntiRefusalAPI/chat-completions-examples/releases/download/v2026.12.18/anti-refusal-tools.html) and open it in a modern browser. All three tools run locally. Links to documentation open online. No installation, account or API key is needed to use the tools. Language options: English, 日本語, 简体中文, 繁體中文, 한국어, Español, Português.

> The signup limit shown in the v2026.12.18 download is obsolete. We removed the account cap on December 19, 2026. [Check current availability and payment terms](https://antirefusal.com/en/pricing).

The comparison starts with a fictional plan. At the example rates, 31,625 reused tokens bring it level with our price. At 31,626 it costs less. [Check the math](https://antirefusal.com/en/guides/cache-break-even) or [browse 30 guides](https://antirefusal.com/en/guides).

Settings cover OpenCode, Cline, Aider, Continue, Goose, Kilo Code, Cherry Studio, Open WebUI, LibreChat and AnythingLLM. We checked six command-line clients and four connection components against a mock API. [Tested versions, scope and examples](CLIENTS.md).

## Check the cost offline

```sh
python cost.py 10000 100 --cached 9000
```

At **$0.075 per million standard input tokens** and **$0.37 per million output tokens**, this example comes to $0.000788 after rounding. Cached tokens are already part of the first argument and cost the same as fresh input. Include reasoning in output. The calculator does not check whether a request fits the model or your balance. For a session, calculate each request separately before adding charges.

Verified on 2026-12-18 with simulated replies, including OpenCode 2.6.1 streaming to a local test endpoint. Sources: [rates and setup](https://antirefusal.com/en/pricing#connect), [model](https://antirefusal.com/en/), OpenCode [providers](https://opencode.ai/docs/providers) and [config](https://opencode.ai/docs/config).
