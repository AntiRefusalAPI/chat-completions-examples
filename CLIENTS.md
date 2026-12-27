# Client settings and offline checks

[Open the config generator](https://antirefusal.com/en/client-config) or save [the offline tools](anti-refusal-tools.html) using **Download raw file**. Open the file in your browser and choose **Client setup**. Pick the client and variant. Merge only the relevant fields into an existing configuration. Never put an API key in a repository, shared workspace or bug report.

## Which settings were checked?

On December 18, 2026 we generated two configurations per client, one for `deepseek-v4.1-flash-1214` and one for `deepseek-v4.1-flash-uncensored`. We pointed each configuration at a local Chat Completions test server inside a Linux container with external networking disabled. All 20 combinations returned the expected synthetic reply.

| Client | Version | Settings and setup guide | What ran | Reply format |
|---|---|---|---|---|
| OpenCode V2 | 2.6.1 | [opencode.json](https://antirefusal.com/en/guides/opencode) | CLI | Stream |
| Cline | 3.0.77 | [OpenAI Compatible](https://antirefusal.com/en/guides/cline) | CLI | Stream |
| Aider | 0.86.2 | [Shell environment](https://antirefusal.com/en/guides/aider) | CLI | JSON |
| Continue | 1.5.47 | [config.yaml](https://antirefusal.com/en/guides/continue) | CLI | Stream |
| Goose | 1.64.0 | [Custom provider](https://antirefusal.com/en/guides/goose) | CLI | Stream |
| Kilo Code | 7.9.0 | [kilo.json](https://antirefusal.com/en/guides/kilo) | CLI | Stream |
| Cherry Studio | 2.2.8 | [OpenAI Chat Completions](https://antirefusal.com/en/guides/cherry) | Endpoint routing and AI SDK | JSON |
| Open WebUI | 0.14.2 | [OpenAI API](https://antirefusal.com/en/guides/webui) | Chat route and HTTP client | JSON |
| LibreChat | 0.8.9 | [librechat.yaml](https://antirefusal.com/en/guides/libre) | Custom endpoint and LangChain | Stream |
| AnythingLLM server | 1.21.0 | [Generic OpenAI](https://antirefusal.com/en/guides/anything) | Provider and OpenAI client | JSON |

Each linked guide includes an example and a link to the client documentation. Goose used the full `/v1/chat/completions` endpoint. The other clients used the `/v1` base URL. In this one-turn test, Goose sent two chat requests per model. Each other client or component sent one. Your actual number of requests can vary.

## How to repeat the connection check

1. Use a disposable environment with an empty home directory and loopback networking only. Install the client and provide a local mock server before disconnecting external networking. Use a dummy key and a synthetic prompt.
2. Generate settings for the selected variant. Replace `https://api.antirefusal.com/v1` with the mock server's base URL ending in `/v1`. For Goose, keep the `/chat/completions` suffix. Confirm the resulting URL before starting the client.
3. Send `Please reply with a single word.` Verify one or more JSON POSTs to `/v1/chat/completions`. Check that the `Authorization` header uses `Bearer` with the dummy key, the model matches the selected ID, and the prompt appears in `messages`. If a token limit is set, it should be between 1 and 131,072.
4. Return a Chat Completions reply containing `Pineapple`. For streaming, send the reply as a `delta`, then a `stop` chunk with usage, followed by `data: [DONE]`. Confirm the client reads the word. Repeat in a clean environment with the other model.

The four component checks used upstream routing code with test substitutes for application state. They did not exercise the full desktop or web interface, persistence, proxy settings, or account permissions. No request in these tests reached a live model or incurred API charges. The tests do not establish support for tool execution, multimodal input, every client feature or later versions.

## Reproduce the cost examples offline

In [the offline tools](anti-refusal-tools.html), select `deepseek-v4.1-flash-uncensored`. With 100,000 input and 1,000 output tokens, **Compare costs** gives **$0.007650** for Anti-Refusal. The comparison plan is fictional.

In **OpenCode cost**, choose **Add retry example** and remove the original example row. Each remaining call costs **$0.007644**, or **$0.015288** total after rounding each request.

```sh
python cost.py 101905 10 --cached 101760 --model deepseek-v4.1-flash-uncensored
python cost.py 101905 10 --cached 101888 --model deepseek-v4.1-flash-uncensored
```

These are estimates at [rates effective 2026-12-26](https://antirefusal.com/models.json) using [synthetic replay counts](https://antirefusal.com/en/benchmarks). The earlier connection checks above cover only the stated versions and test IDs. Check [current pricing, limits and data handling](https://antirefusal.com/en/pricing) before paid use.
