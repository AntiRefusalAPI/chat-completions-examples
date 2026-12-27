# Connect a coding agent to Anti-Refusal

[日本語](SETUP.ja.md) · [API reference](https://antirefusal.com/en/docs) · [OpenAPI 3.0](openapi.json) · [Eligibility and rates](https://antirefusal.com/en/pricing#regions)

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

Use `https://api.antirefusal.com/v1` for text Chat Completions. Enter the model ID manually. Version pinning and compliance with the stated retention policies are unverified. If function calling is unconfirmed, disable tools and try text first.

## Preview and export offline

Download [client_settings.py](https://raw.githubusercontent.com/AntiRefusalAPI/chat-completions-examples/main/client_settings.py) and review it. Python 3.10+ is sufficient. No installs, key or account are needed to preview. Each run produces a single file with environment references. The script never reads or changes your active settings.

```sh
python client_settings.py pi --model original
python client_settings.py pi --model original --out ./pi-settings
```

The first command previews the settings. The second requires a new directory. Omit `--model` for the full catalog, or pass a model ID. Legacy shortcuts: `abliterated` and `original` select the respective DeepSeek V4.1 Flash 1214 variants; `both` selects this pair.

| Argument | Example with all IDs | Default destination | Entry to merge |
|---|---|---|---|
| `opencode` | [OpenCode V2](opencode.example.json) | Project `opencode.json` | `providers.antirefusal` |
| `pi` | [Pi](pi-models.example.json) | `~/.pi/agent/models.json` | `providers.antirefusal` |
| `hermes` | [Hermes Agent](hermes.example.yaml) | `~/.hermes/config.yaml` | `providers.antirefusal` |
| `openclaw` | [OpenClaw](openclaw.example.json) | `~/.openclaw/openclaw.json` | `models.providers.antirefusal` |
| `oh-my-pi` | [oh-my-pi](omp-models.example.yml) | `~/.omp/agent/models.yml` | `providers.antirefusal` |

`~` means `%USERPROFILE%` on Windows or `$HOME` on macOS and Linux. For a custom profile use its configured directory. [Download the settings directly](https://antirefusal.com/en/docs#agent-settings) if you don't use Python.

1. Back up any existing configuration locally, with the same access restrictions. Check for alternate files such as `opencode.jsonc`. Keep credentials and backups out of version control.
2. If a configuration exists, merge only the indicated entry. Preserve comments, sibling settings and defaults. If `antirefusal` already exists, compare it and stop. If no config exists, copy the new file to the appropriate location. The oh-my-pi file uses JSON syntax accepted by its YAML reader.
3. Check [availability](https://antirefusal.com/en/status) and [account requirements](https://antirefusal.com/en/pricing). Set `ANTI_REFUSAL_API_KEY` in the environment where the client runs, using a local secret manager. In oh-my-pi a missing variable can cause the variable name to be sent as a key. Select `antirefusal` and verify the model ID.
4. To undo, select the previous provider and remove only the entry you added. Restore a backup only if no other settings have changed. If you created a new file, remove it only after confirming it still contains just this entry.

## Before the first paid request

Never send personal or confidential information. An agent can send project files, history and tool results in several requests. Review permissions and retry settings first. For a single request, [preview the AI SDK example](chat-ai-sdk.mjs) with Node.js 24+:

```sh
node chat-ai-sdk.mjs original
```

After checking the preview, copy `chat-ai-sdk.mjs` to an empty project folder. Run the following there only if you intend to send one **paid** request. The script disables automatic retries and redirects.

```sh
npm install ai@7.1.16 @ai-sdk/openai-compatible@3.0.110
node chat-ai-sdk.mjs original --send
```

Check usage history before retrying after a timeout or HTTP 429. For HTTP 402, compare `error.required_usd` with available credit. [Rates and limits](https://antirefusal.com/models.json), effective 2026-12-26.

## Scope of earlier checks

- Both DeepSeek V4.1 Flash 1214 variants used simulated replies with OpenCode 2.6.1, Pi 1.10.0, Hermes 1.0.8, OpenClaw 2026.12.16 and oh-my-pi 19.8.6.
- On December 24–25, 2026 (JST), an isolated gateway received regular, streaming and function-call responses from the provider for these IDs: `deepseek-v4.1-flash-uncensored`, `deepseek-v4.1-flash-1214`, `qwen4-35b-uncensored`, `glm-5.3-flash-uncensored`, `kimi-k3.1-pro-uncensored`, `kimi-k3.1-pro`.
- On December 26, 2026 (JST), an isolated gateway received one short text reply each from DeepSeek Abliterated and GLM 5.4 Uncensored. That check did not cover streaming or function calling.

These tests did not verify public API billing or every client feature.
