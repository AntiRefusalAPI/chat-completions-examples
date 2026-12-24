# Anti-Refusal for DeepSeek Harness

[日本語](README.ja.md) · [Pricing and eligibility](https://antirefusal.com/en/pricing) · [API guide](https://antirefusal.com/en/docs)

Adds **Anti-Refusal** to the model picker in the `web` profile of [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) **0.3.0-rc.4**. This configuration bundle uses the built-in pi-ai adapter. It has no install scripts, tools or background tasks.

## Install and check without a key

1. Stop DSH. Back up the profile and check for an existing `antirefusal` provider or `llm-pi-ai-antirefusal` entry. If one exists, keep only one configuration. Inspect `package.json` and `cordis.patch.yml` before installing.
2. With Git, `dsh` and pnpm available, run:

   ```sh
   git clone --depth 1 https://github.com/AntiRefusalAPI/chat-completions-examples.git
   cd chat-completions-examples
   dsh plugin --profile web add file:./dsh-plugin-antirefusal
   dsh web --dump-config
   ```

   Keep `file:` in the command so that removal is complete, and keep the checkout in place for future reinstalls.
3. In the local output, find `llm-pi-ai-antirefusal`. Check `https://api.antirefusal.com/v1`, `ANTI_REFUSAL_API_KEY` and the seven IDs below. Keep the dump private. This checks the profile without sending a prompt. The picker may stay empty until a key is present. Skip **Fetch available models**: the bundle already lists the seven models and this API has no `/v1/models` endpoint.

## Choose a model before sending

| Model ID | Processing by the external AI provider |
|---|---|
| `deepseek-v4.1-flash-uncensored` | Abliterated. The provider requires zero retention, including at peak-time partners. Actual deletion is unverified. Refusals are possible. |
| `deepseek-v4.1-flash-1214` | Original. A partner processes every request and may retain conversations. |
| `qwen4-35b-uncensored` | Tuned for fewer refusals. The provider requires zero retention, including at peak-time partners. Actual deletion is unverified. Input / output per 1M tokens: $0.085 / $0.27. |
| `qwen4-35b` | Original. A partner processes every request and may retain conversations. Input / output per 1M tokens: $0.085 / $0.27. |
| `glm-5.3-flash-uncensored` | Tuned for fewer refusals. The provider requires zero retention, including at peak-time partners. Actual deletion is unverified. Input / output per 1M tokens: $0.20 / $0.83. |
| `kimi-k3.1-pro-uncensored` | Tuned for fewer refusals. The provider requires zero retention, including at peak-time partners. Actual deletion is unverified. Input / output per 1M tokens: $2.32 / $4.65. |
| `kimi-k3.1-pro` | Original. A partner processes every request and may retain conversations. Input / output per 1M tokens: $2.32 / $4.65. |

Version pinning is unconfirmed for every model. **Requests are paid**, even if DSH displays zero cost. The adapter has no price field for custom models. DeepSeek, per million tokens: **$0.075 input** (including cached input at the same rate) and **$0.37 output** (including reasoning). Check the account's usage history for actual charges after per-request rounding. [Model and price data](https://antirefusal.com/models.json), checked 2026-12-24.

Set `ANTI_REFUSAL_API_KEY` through a secret manager in the environment that launches `dsh web`. Keep it out of shell history, shared files and prompts. A key saved in DSH takes precedence. Under **Settings → Models**, check **Anti-Refusal** and the base URL. In a new session, select the intended model and check its ID. Selecting a model can change the default for new sessions.

DSH sends text, history, tool definitions and tool results to `https://api.antirefusal.com/v1/chat/completions`. A turn can trigger multiple paid requests. Review file and tool access; keep personal and confidential data out of the session. DSH controls local history and stored credentials. Tests used simulated responses with the two DeepSeek models. On 2026-12-24, each of the five other models answered one short request sent directly to our provider. Those five models have not been tested through the Anti-Refusal API.

## Remove

Select a different default. Clear any key saved specifically for this provider in DSH and remove the environment variable if unused. Stop DSH, run `dsh plugin --profile web remove dsh-plugin-antirefusal`, then check `dsh web --dump-config` again. If you edited the provider, restore only your related profile overrides from backup.
