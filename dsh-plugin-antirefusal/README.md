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
3. In the local output, find `llm-pi-ai-antirefusal`. Check `https://api.antirefusal.com/v1`, `ANTI_REFUSAL_API_KEY` and the listed IDs. Keep the dump private. This checks the profile without sending a prompt. The picker may stay empty until a key is present. Skip **Fetch available models**: the bundle already lists the available models and this API has no `/v1/models` endpoint.

## Choose a model before sending

| Model ID | Processing and retention | Function calling |
|---|---|---|
| [deepseek-v4.1-flash-uncensored](https://antirefusal.com/en/models/deepseek-v4-1-flash-1214-abliterated) | The AI provider may use partners at peak times. It requires zero retention for this model. Requests can still be refused. | Supported |
| [deepseek-v4.1-flash-1214](https://antirefusal.com/en/models/deepseek-v4-1-flash-1214) | A partner of the AI provider handles every original-model request and may retain conversations. Never send personal or confidential data. | Supported |
| [qwen4-35b-uncensored](https://antirefusal.com/en/models/qwen4-35b-uncensored) | The AI provider may use partners at peak times. It requires zero retention for this model. Requests can still be refused. | Supported |
| [glm-5.3-flash-uncensored](https://antirefusal.com/en/models/glm-5-3-flash-uncensored) | The AI provider may use partners at peak times. It requires zero retention for this model. Requests can still be refused. | Supported |
| [glm-5.4-uncensored](https://antirefusal.com/en/models/glm-5-4-uncensored) | The provider processes requests only on its own servers and states that it does not store prompts or outputs. | Unconfirmed |
| [kimi-k3.1-pro-uncensored](https://antirefusal.com/en/models/kimi-k3-1-pro-uncensored) | The AI provider may use partners at peak times. It requires zero retention for this model. Requests can still be refused. Input plus max output cannot exceed 655,360 tokens combined. A byte limit may also reject smaller requests. | Supported |
| [kimi-k3.1-pro](https://antirefusal.com/en/models/kimi-k3-1-pro) | A partner of the AI provider handles every original-model request and may retain conversations. Never send personal or confidential data. | Supported |

**Requests use account credit even when DSH displays zero cost.** Unexpired trial credit is used first. Check [trial eligibility and limits](https://antirefusal.com/en/trial-terms) before your first top-up. The adapter has no price field for custom models. Check [rates and required credit](../README.md), effective 2026-12-26, and review usage history for actual charges. Disable tools where function calling is unconfirmed.

Set `ANTI_REFUSAL_API_KEY` through a secret manager in the environment that launches `dsh web`. Keep it out of shell history, shared files and prompts. A key saved in DSH takes precedence. Under **Settings → Models**, check **Anti-Refusal** and the base URL. In a new session, select the intended model and check its ID. Selecting a model can change the default for new sessions.

DSH sends text, history, tool definitions and tool results to `https://api.antirefusal.com/v1/chat/completions`. A turn can trigger multiple paid requests. Review file and tool access; keep personal and confidential data out of the session. DSH controls local history and stored credentials. Earlier DSH checks used simulated responses for both DeepSeek V4.1 Flash 1214 variants. See [separate gateway checks](../SETUP.md).

## Remove

Select a different default. Clear any key saved specifically for this provider in DSH and remove the environment variable if unused. Stop DSH, run `dsh plugin --profile web remove dsh-plugin-antirefusal`, then check `dsh web --dump-config` again. If you edited the provider, restore only your related profile overrides from backup.
