# Call Anti-Refusal from LiteLLM

[日本語](#litellmからanti-refusalを使う) · [Model IDs and rates](https://antirefusal.com/models.json) · [Eligibility and pricing](https://antirefusal.com/en/pricing#regions) · [Availability](https://antirefusal.com/en/status)

[Anti-Refusal](https://antirefusal.com/en/) is a prepaid API for individual developers. It serves seven text models, including Qwen4 35B and DeepSeek V4.1 Flash 1214, through OpenAI-compatible **Chat Completions**. This example uses LiteLLM’s existing `openai/` route with a custom base URL. The prefix tells LiteLLM how to format the request. The request goes to `api.antirefusal.com`. You only need an Anti-Refusal key.

## Preview the request for free

Download [litellm_chat.py](litellm_chat.py) and run one of these commands. Preview mode uses only Python’s standard library. It needs no key or account and sends nothing.

```sh
python litellm_chat.py
python litellm_chat.py --model original --stream
python litellm_chat.py --model qwen4-35b-uncensored
```

| Choice | Model ID sent over HTTP | Processing |
|---|---|---|
| `abliterated` (default) | `deepseek-v4.1-flash-uncensored` | Tuned to reduce refusals. Requests can still be refused. The AI provider may use partners at peak times and requires zero retention for this variant. |
| `original` | `deepseek-v4.1-flash-1214` | A partner of the AI provider processes every request and may retain conversations. |
| `qwen4-35b-uncensored` | `qwen4-35b-uncensored` | The AI provider may use partners at peak times and requires zero retention for this variant. Requests can still be refused. |
| `qwen4-35b` | `qwen4-35b` | A partner of the AI provider processes every request and may retain conversations. |
| `glm-5.3-flash-uncensored` | `glm-5.3-flash-uncensored` | The AI provider may use partners at peak times and requires zero retention for this variant. Requests can still be refused. |
| `kimi-k3.1-pro-uncensored` | `kimi-k3.1-pro-uncensored` | The AI provider may use partners at peak times and requires zero retention for this variant. Requests can still be refused. |
| `kimi-k3.1-pro` | `kimi-k3.1-pro` | A partner of the AI provider processes every request and may retain conversations. |

Version pinning is unconfirmed. Keep personal and confidential information out of prompts. [Model details](https://antirefusal.com/en/models/deepseek-v4-1-flash) · [Privacy](https://antirefusal.com/en/privacy)

## Send one paid prompt

The prices below are for DeepSeek; other rates are in the [model list](https://antirefusal.com/models.json) (Qwen4 35B: $0.085 input, $0.27 output). Both DeepSeek models cost **$0.075 per million input tokens** from the first request. Cached input is included at the same rate. **Output costs $0.37 per million tokens**, including reasoning. For example, 1,000 input and 100 output tokens cost **$0.000112**. This is an estimate for those counts. The example prompt can use different amounts.

1. Check [eligibility, usage limits and rates](https://antirefusal.com/en/pricing). [Register or sign in](https://api.antirefusal.com/pay/?lang=en), verify your email and add credit. Top-ups start at $5 and each expires 150 days after it is credited. Use your account only for your own requests.
2. In a clean Python environment, run `python -m pip install litellm`. Set `ANTI_REFUSAL_API_KEY` through your environment or secret manager. Keep it out of source code and screenshots.
3. Run **one** command below. `--send` uses credit. Both ask the model to reply with “OK”.

```sh
python litellm_chat.py --send
```

For a streamed reply from Original:

```sh
python litellm_chat.py --model original --stream --send
```

Check **Usage** in your account for the actual charge. The generic route’s cost estimate can differ. A `401` means you should check your key. For `402`, check the balance needed for the output limit. For `429`, wait before retrying. If the connection drops, check Usage before resending. [Read the response and handle errors](https://antirefusal.com/en/docs)

## LiteLLMからAnti-Refusalを使う

[Anti-Refusal](https://antirefusal.com/) は、個人開発者向けの前払いAPIで、Qwen4 35BやDeepSeek V4.1 Flash 1214など7モデルを提供しています。LiteLLMの `openai/` は通信形式を指定する接頭辞です。接続先を `https://api.antirefusal.com/v1` に指定し、Anti-Refusalのキーで **Chat Completions** を呼び出します。

### 無料で送信先を確認する

[litellm_chat.py](litellm_chat.py) を保存し、次のどちらかを実行します。`--send` を付けるまではPythonの標準ライブラリだけで動き、通信しません。登録もキーも不要です。

```sh
python litellm_chat.py
python litellm_chat.py --model original --stream
python litellm_chat.py --model qwen4-35b-uncensored
```

| 選択 | 送信するモデルID | 処理と保存 |
|---|---|---|
| 無検閲版（既定） | `deepseek-v4.1-flash-uncensored` | 拒否を減らす調整版です。回答が拒否されることがあります。混雑時に提携先が処理する場合も、会話を保存しない方針です。 |
| 通常版（`original`） | `deepseek-v4.1-flash-1214` | 毎回、提携先が処理します。会話が保存される場合があります。 |
| `qwen4-35b-uncensored` | `qwen4-35b-uncensored` | 混雑時に提携先が処理する場合も、会話を保存しない方針です。回答が拒否されることがあります。 |
| `qwen4-35b` | `qwen4-35b` | 毎回、提携先が処理します。会話が保存される場合があります。 |
| `glm-5.3-flash-uncensored` | `glm-5.3-flash-uncensored` | 混雑時に提携先が処理する場合も、会話を保存しない方針です。回答が拒否されることがあります。 |
| `kimi-k3.1-pro-uncensored` | `kimi-k3.1-pro-uncensored` | 混雑時に提携先が処理する場合も、会話を保存しない方針です。回答が拒否されることがあります。 |
| `kimi-k3.1-pro` | `kimi-k3.1-pro` | 毎回、提携先が処理します。会話が保存される場合があります。 |

どのモデルも配信版の固定は未確認です。個人情報や秘密情報は送らないでください。[モデルの違い](https://antirefusal.com/models/deepseek-v4-1-flash)・[プライバシー](https://antirefusal.com/privacy)

### 有料で1件だけ試す

以下はDeepSeekの料金です。他のモデルは[公開モデル一覧](https://antirefusal.com/models.json)を確認してください（Qwen4 35Bは入力$0.085・出力$0.27）。DeepSeekは初回の入力もキャッシュからの再利用も100万トークンで **$0.075**、推論を含む出力は100万トークンで **$0.37** です。例えば入力1,000・出力100トークンなら **$0.000112** です。この例の実際の使用量は応答によって変わります。

1. [対象地域・利用制限・料金](https://antirefusal.com/pricing)と[受付状況](https://antirefusal.com/status)を確認し、[登録・ログイン](https://api.antirefusal.com/pay/?lang=ja)の後、メールを確認してチャージします。最低額は$5、入金ごとに反映から150日間有効です。ご本人の利用に限ります。
2. 新しいPython環境で `python -m pip install litellm` を実行します。環境変数 `ANTI_REFUSAL_API_KEY` にキーを設定し、コードや画面の共有時には含めないでください。
3. 無検閲版は `python litellm_chat.py --send`、通常版で少しずつ受け取る場合は `python litellm_chat.py --model original --stream --send` を実行します。**どちらも有料です。** 必要な方だけを実行してください。

実際の金額はアカウントの利用履歴で確認します。LiteLLMの汎用設定での見積額とは異なる場合があります。`401` はキー、`402` は出力上限に応じた必要残高を確認します。`429` の場合は時間を置き、途中で接続が切れた場合は再送前に利用履歴を確認してください。[返答とエラーの読み方](https://antirefusal.com/docs)

2026-12-24 · [Public catalog / 料金の出典](https://antirefusal.com/models.json) · [LiteLLM OpenAI-compatible endpoints](https://docs.litellm.ai/docs/providers/openai_compatible) · LiteLLM 1.114.2, simulated HTTP responses only / HTTPの模擬応答で確認。実推論・課金は未検証。Models other than DeepSeek were not part of that run / DeepSeek以外のモデルはこの確認の対象外。
