# Connect a coding agent to Anti-Refusal

[日本語](SETUP.ja.md) · [API reference](https://antirefusal.com/en/docs) · [OpenAPI 3.0](openapi.json) · [Eligibility and rates](https://antirefusal.com/en/pricing#regions)

## Choose a model before sending

| `--model` | Chat Completions model ID | Processing by the external AI provider |
|---|---|---|
| `abliterated` | [deepseek-v4.1-flash-uncensored](https://antirefusal.com/en/models/deepseek-v4-1-flash-1214-abliterated) | Tuned for fewer refusals. The provider requires zero retention, including when partners help at peak times. Deletion is unverified. Refusals remain possible. |
| `original` | [deepseek-v4.1-flash-1214](https://antirefusal.com/en/models/deepseek-v4-1-flash-1214) | A partner handles every request and may retain conversations. |
| `qwen4-35b-uncensored` | [qwen4-35b-uncensored](https://antirefusal.com/en/models/qwen4-35b-uncensored) | Tuned for fewer refusals. The provider requires zero retention, including when partners help at peak times. Deletion is unverified. Refusals remain possible. |
| `qwen4-35b` | [qwen4-35b](https://antirefusal.com/en/models/qwen4-35b) | A partner handles every request and may retain conversations. |
| `glm-5.3-flash-uncensored` | [glm-5.3-flash-uncensored](https://antirefusal.com/en/models/glm-5-3-flash-uncensored) | Tuned for fewer refusals. The provider requires zero retention, including when partners help at peak times. Deletion is unverified. Refusals remain possible. |
| `kimi-k3.1-pro-uncensored` | [kimi-k3.1-pro-uncensored](https://antirefusal.com/en/models/kimi-k3-1-pro-uncensored) | Tuned for fewer refusals. The provider requires zero retention, including when partners help at peak times. Deletion is unverified. Refusals remain possible. |
| `kimi-k3.1-pro` | [kimi-k3.1-pro](https://antirefusal.com/en/models/kimi-k3-1-pro) | A partner handles every request and may retain conversations. |

Both use `https://api.antirefusal.com/v1` and the same key. Kimi K3.1 Pro Uncensored accepts at most 655,360 tokens of input plus output, and `qwen4-35b` at most 66,560 output tokens. Version pinning is unconfirmed. Only text Chat Completions is supported. Enter an ID manually if your client tries to discover models with `GET /v1/models`.

## Preview and export offline

Download [client_settings.py](https://raw.githubusercontent.com/AntiRefusalAPI/chat-completions-examples/main/client_settings.py) and review it. Python 3.10+ is sufficient. No installs, key or account are needed to preview. Each run produces a single file with environment references. The script never reads or changes your active settings.

```sh
python client_settings.py pi --model original
python client_settings.py pi --model original --out ./pi-settings
```

Use `py -3` on Windows or `python3` on macOS or Linux if needed. The second command needs a **new** directory. To include all seven models, omit `--model` (`--model both` keeps only the two DeepSeek models). Replace `pi` with one of these choices:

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

Check usage history before retrying, especially after a timeout or HTTP 429. HTTP 402 means the available balance is insufficient for the reservation. See [model data](https://antirefusal.com/models.json) for rates and limits. The settings are a snapshot checked 2026-12-24. Validation of the two DeepSeek IDs used simulated replies with OpenCode 2.6.1, Pi 1.10.0, Hermes 1.0.8, OpenClaw 2026.12.16 and oh-my-pi 19.8.6. The five other models were added from the published model list. On 2026-12-24, each of the five other models answered one short request sent directly to our provider. Those five models have not been tested through the Anti-Refusal API. This does not verify live billing or imply upstream endorsement.
