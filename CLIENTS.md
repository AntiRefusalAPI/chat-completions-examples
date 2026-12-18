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

## Check two costs without a connection

In **Compare costs**, use the example plan: $0.10 per million fresh input tokens, $0.02 per million cached input tokens and $0.40 per million output tokens. Leave its rounding and minimum at zero. For 100,000 input and 1,000 output tokens:

| Cached tokens included in input | Anti-Refusal | Fictional plan |
|---:|---:|---:|
| 0 | $0.007870 | $0.010400 |
| 31,625 | $0.007870 | $0.007870 |
| 31,626 | $0.007870 | $0.00786992 |
| 50,000 | $0.007870 | $0.006400 |

In **OpenCode cost**, choose **Add retry example** and remove the original example row. The two remaining calls each have 101,905 input tokens and 10 output tokens. Each costs $0.007646 after rounding, for a total of **$0.015292**. You can also run the following two checks in the repository:

```sh
python cost.py 101905 10 --cached 101760
python cost.py 101905 10 --cached 101888
```

These are estimates at [December 18, 2026 rates](https://antirefusal.com/models.json) using [synthetic replay counts](https://antirefusal.com/en/benchmarks). The offline file has no automatic updates. Check [current pricing, usage limits and data handling](https://antirefusal.com/en/pricing) before using a paid endpoint. A partner handles each Original request and may retain conversations. Keep personal and confidential information out of both variants.
