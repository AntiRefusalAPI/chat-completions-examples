# Call Anti-Refusal from LiteLLM

[日本語](#litellmからanti-refusalを使う) · [Model IDs and rates](https://antirefusal.com/models.json) · [Eligibility and pricing](https://antirefusal.com/en/pricing#regions) · [Availability](https://antirefusal.com/en/status)

Use LiteLLM’s `openai/` prefix for OpenAI-compatible Chat Completions. Requests go to `api.antirefusal.com` using your Anti-Refusal key.

## Preview the request for free

Download [litellm_chat.py](litellm_chat.py) and run one of these commands. Preview mode uses only Python’s standard library. It needs no key or account and sends nothing.

```sh
python litellm_chat.py
python litellm_chat.py --model original --stream
python litellm_chat.py --model deepseek-v4.1-flash-uncensored
```

Use `--model` with any [listed model ID](SETUP.md). The default `abliterated` and the shortcut `original` select the respective DeepSeek V4.1 Flash 1214 variants. Review the processing notice in the preview. Keep personal and confidential information out of prompts.

## Send one prompt

At [the listed rates](README.md), 1,000 input and 100 output tokens cost **$0.000090** with DeepSeek Abliterated or **$0.000112** with DeepSeek Original. Output includes reasoning. Actual token counts vary.

1. Check [eligibility, usage limits and rates](https://antirefusal.com/en/pricing). [Register or sign in](https://api.antirefusal.com/pay/?lang=en), verify your email, and claim the [free trial](https://antirefusal.com/en/trial-terms) if eligible and available, or add credit. Create an API key. Top-ups start at $5 and expire after 150 days. Use your account only for your own requests.
2. In a clean Python environment, run `python -m pip install litellm`. Set `ANTI_REFUSAL_API_KEY` through your environment or secret manager. Keep it out of source code and screenshots.
3. Run **one** command. Both ask for “OK”. `--send` uses unexpired trial credit first, then purchased credit. Before your first top-up, only the first example (Abliterated) is eligible.

```sh
python litellm_chat.py --send
```

After your first top-up, you can instead stream a reply from Original:

```sh
python litellm_chat.py --model original --stream --send
```

Check **Usage** in your account for the actual charge. The generic route’s cost estimate can differ. A `401` means you should check your key. For `402`, check the balance needed for the output limit. For `429`, wait before retrying. If the connection drops, check Usage before resending. [Read the response and handle errors](https://antirefusal.com/en/docs)

## LiteLLMからAnti-Refusalを使う

LiteLLMの `openai/` は通信形式の指定です。Anti-Refusalのキーで `https://api.antirefusal.com/v1` に接続し、Chat Completionsを使います。

### 無料で送信先を確認する

[litellm_chat.py](litellm_chat.py) を保存し、次のいずれかを実行します。`--send` を付けるまではPythonの標準ライブラリだけで動き、通信しません。登録もキーも不要です。

```sh
python litellm_chat.py
python litellm_chat.py --model original --stream
python litellm_chat.py --model deepseek-v4.1-flash-uncensored
```

`--model` に[一覧のモデルID](SETUP.ja.md)を指定します。既定の `abliterated` と別名 `original` はDeepSeek V4.1 Flash 1214の無検閲版と通常版です。プレビューに表示される処理と保存の条件を確認し、個人情報や秘密情報を送らないでください。

### 1件だけ送信する

[料金表](README.ja.md)で入力1,000・推論込みの出力100トークンを試算すると、DeepSeek無検閲版は **$0.000090**、通常版は **$0.000112** です。実際の使用量は応答によって変わります。

1. [対象地域・利用制限・料金](https://antirefusal.com/pricing)と[受付状況](https://antirefusal.com/status)を確認します。[登録・ログイン](https://api.antirefusal.com/pay/?lang=ja)とメール確認後、受付中で条件を満たす場合は[無料お試し](https://antirefusal.com/trial-terms)を受け取るか、チャージしてキーを発行します。チャージは$5からで、入金ごとに反映から150日間有効です。ご本人の利用に限ります。
2. 新しいPython環境で `python -m pip install litellm` を実行します。環境変数 `ANTI_REFUSAL_API_KEY` にキーを設定し、コードや画面の共有時には含めないでください。
3. 入金前のお試しでは、無検閲版の `python litellm_chat.py --send` を使います。入金後は、通常版で少しずつ受け取る `python litellm_chat.py --model original --stream --send` も選べます。**どちらか1件だけ**実行してください。`--send` を付けると期限内のお試し残高を先に使い、残りを購入残高から差し引きます。

実際の金額はアカウントの利用履歴で確認します。LiteLLMの汎用設定での見積額とは異なる場合があります。`401` はキー、`402` は出力上限に応じた必要残高を確認します。`429` の場合は時間を置き、途中で接続が切れた場合は再送前に利用履歴を確認してください。[返答とエラーの読み方](https://antirefusal.com/docs)

Rates / 料金適用日 2026-12-26 · [Public catalog / 料金の出典](https://antirefusal.com/models.json) · [LiteLLM OpenAI-compatible endpoints](https://docs.litellm.ai/docs/providers/openai_compatible) · LiteLLM 1.114.2, simulated HTTP responses only / HTTPの模擬応答で確認。実推論・課金は未検証。Models other than DeepSeek were not part of that run / DeepSeek以外のモデルはこの確認の対象外。
