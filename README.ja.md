# Anti-Refusal API 接続例

[English](README.md) · [料金・利用条件](https://antirefusal.com/pricing?utm_source=github&utm_medium=referral&utm_campaign=pilot&utm_content=readme-ja) · [新規登録・チャージの受付状況](https://antirefusal.com/status)

**入金前に試す場合**：[無料お試しの条件](https://antirefusal.com/trial-terms)を確認し、受付中ならメール確認後に申し込めます。カード登録は不要です。対象は `deepseek-v4.1-flash-uncensored` の文章のみ。1回の送信本文は256KB、出力は8,192トークンまでです。最初は下の `python chat.py` で短い応答を確認できます。

OpenAI互換のChat Completionsを使います。表の必要残高は入金後の目安です。入金前のお試しでは送信量と出力上限で決まります。入力には再利用分、出力には推論分を含みます。

| モデル | モデルID | 入力 / 出力（100万トークン） | 必要残高：出力上限を省略（`max_tokens=1`） | 関数呼び出し |
|---|---|---|---|---|
| [DeepSeek V4.1 Flash 1214 Abliterated](https://antirefusal.com/models/deepseek-v4-1-flash-1214-abliterated) | `deepseek-v4.1-flash-uncensored` | $0.075 / $0.15 | $0.098304 ($0.078644) | 対応 |
| [DeepSeek V4.1 Flash 1214](https://antirefusal.com/models/deepseek-v4-1-flash-1214) | `deepseek-v4.1-flash-1214` | $0.075 / $0.37 | $0.127140 ($0.078644) | 対応 |
| [Qwen4 35B Uncensored](https://antirefusal.com/models/qwen4-35b-uncensored) | `qwen4-35b-uncensored` | $0.085 / $0.27 | $0.124520 ($0.089130) | 対応 |
| [GLM 5.3 Flash Uncensored](https://antirefusal.com/models/glm-5-3-flash-uncensored) | `glm-5.3-flash-uncensored` | $0.20 / $0.83 | $0.318506 ($0.209718) | 対応 |
| [GLM 5.4 Uncensored](https://antirefusal.com/models/glm-5-4-uncensored) | `glm-5.4-uncensored` | $2.00 / $3.66 | $2.576876 ($2.097156) | 未確認 |
| [Kimi K3.1 Pro Uncensored](https://antirefusal.com/models/kimi-k3-1-pro-uncensored) | `kimi-k3.1-pro-uncensored` | $2.32 / $4.65 | $2.129920 ($1.520440) | 対応 |
| [Kimi K3.1 Pro](https://antirefusal.com/models/kimi-k3-1-pro) | `kimi-k3.1-pro` | $2.32 / $4.65 | $3.042182 ($2.432702) | 対応 |

[公開モデル一覧](https://antirefusal.com/models.json)（2026-12-26適用）。必要残高は受付時の一時確保額で、利用料は実際の使用量で決まります。キャッシュ入力も通常入力と同額です。[処理と保存・機能の確認範囲](SETUP.ja.md)

**チャージは$5から。** 入金ごとに反映から150日間使えます。自動チャージはありません。[モデルIDと単価（JSON）](https://antirefusal.com/models.json)

[Anti-Refusal](https://antirefusal.com/) は個人開発者向けの前払いAPIです。[LiteLLMの接続手順](LITELLM.md#litellmからanti-refusalを使う)では、送信先とモデルIDを無料で確認できます。[Pythonの実行例](litellm_chat.py)は `--send` を付けたときだけリクエストを送ります。

## 開発用エージェントとAI SDKの設定

[OpenCode V2・Pi・Hermes Agent・OpenClaw・oh-my-pi](SETUP.ja.md) · [OpenAPI仕様](openapi.json)

モデルを選んで[通信なしで設定を保存](client_settings.py)できます。使用中の設定は変更しません。[AI SDKの例](chat-ai-sdk.mjs)は `node chat-ai-sdk.mjs original` で送信先を確認できます。`--send` を付けると実際に送信します。通常版の利用には入金が必要です。[モデルごとの送信先と保存方針](SETUP.ja.md)を先に確認してください。

## OpenCodeで無検閲モデルを使う（Use an uncensored model in OpenCode）

無検閲版のDeepSeek V4.1 Flash 1214 Abliteratedを、OpenAI互換のAPIでOpenCode 1.x・2.xから使えます。料金は100万トークンあたり入力$0.075・出力$0.15です。

1.xと2.xは設定の書き方が違います。先にバージョンを確認してください。

```sh
opencode --version
```

### OpenCode 1.x の opencode.json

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

### OpenCode 2.x の opencode.json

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

どちらかをプロジェクトのフォルダーに `opencode.json` として保存し、手元の秘密情報管理ツールで環境変数 `ANTI_REFUSAL_API_KEY` を設定します。送信時は期限内のお試し残高を先に使い、残りを購入残高から差し引きます。

OpenCode 1.x:

```sh
opencode run --model antirefusal/deepseek-v4.1-flash-uncensored "Reply with OK."
```

OpenCode 2.x:

```sh
opencode --standalone run --title "API check" --model antirefusal/deepseek-v4.1-flash-uncensored "Reply with OK."
```

[全モデル（1.x）](https://antirefusal.com/settings/opencode-v1.json)・[全モデル（2.x）](opencode.example.json)・[設定手順](https://antirefusal.com/guides/opencode)

## OpenCode・Clineの接続設定

設定の確認とコピーは無料です。送信時は期限内のお試し残高を先に使い、残りを購入残高から差し引きます。

[OpenCode](https://antirefusal.com/client-config?client=opencode) または [Cline](https://antirefusal.com/client-config?client=cline) でモデルを選び、設定に入るIDを冒頭の表と照合してください。

全利用者の累計入金が **$1,000** に達すると、新規登録とチャージを一時停止します。返金した分も累計に含めます。購入済みの残高は引き続き使えます。登録・チャージの前に受付状況をご確認ください。

[料金・利用制限と受付条件](https://antirefusal.com/pricing#limits)

## 短いメッセージで接続を試す

1. [年齢と対象地域](https://antirefusal.com/pricing#regions)を確認します。個人開発者向けで、ご本人の副業・受託開発にも使えます。納品物にキーを含めたり、顧客があなたの残高で回答を生成できる仕組みを提供したりしないでください。
2. [登録・ログイン画面](https://api.antirefusal.com/pay/?lang=ja)でメールアドレスを確認し、お試し分を受け取るかチャージします。「APIキー・接続」でキーを発行します。入金後も同じキーを使えます。
3. 空のフォルダーで、**選んだアプリとモデルの手順だけ**を試します。個人情報や秘密情報は送らないでください。通常版は毎回提携先で処理され、会話が保存される場合があります。

### OpenCode V2（コマンドライン版）

OpenCode 2.xでは[設定例](opencode.example.json)を `opencode.json` として保存します。既存の設定には `providers.antirefusal` だけを追加します。1.xでは[専用の設定](https://antirefusal.com/settings/opencode-v1.json)を使います。

秘密情報管理ツールで `ANTI_REFUSAL_API_KEY` を設定します。次は `deepseek-v4.1-flash-uncensored` の例です。別のモデルを使う場合は `antirefusal/` の後を選んだIDに変えます。

```sh
opencode --standalone run --title "API check" --model antirefusal/deepseek-v4.1-flash-uncensored "Reply with OK."
```

[OpenCodeの接続手順（無検閲版の例）](https://antirefusal.com/guides/opencode)

### Cline

Clineで **OpenAI Compatible** を選び、**Base URL** に `https://api.antirefusal.com/v1` を入力します。キーはClineのAPIキー欄だけに設定してください。**Model ID** には選んだモデルの値を入力します。

例：`deepseek-v4.1-flash-uncensored`

自動承認をオフにし、新しいタスクで「OKとだけ答えて」と送ります。[Clineの接続手順（無検閲版の例）](https://antirefusal.com/guides/cline)

### 実際の利用料を確認する

返答を受け取ったら「利用履歴」の「最近の API 利用」で、モデル・トークン数・利用料を確認します。1回の指示でも複数の有料リクエストが発生することがあります。会話履歴やツールの結果も入力に含まれる場合があります。

## HTTPで1件だけ送る

サンプルはOpenAI互換のChat Completionsを使います。Responses APIには対応していません。アプリの設定にかかわらず、初期値はDeepSeekの無検閲版です。ほかのモデルを試す場合は、実行前に `model` を冒頭の表のIDに変更します。手元の秘密情報管理ツールで環境変数 `ANTI_REFUSAL_API_KEY` にキーを設定し、このリポジトリの例から1つ選んで実行します。

```sh
python chat.py
```

ほかに、fetch内蔵のNode.jsなら `node chat.mjs`、bashとcurlなら `bash chat.sh`。PythonとJavaScriptは返答と利用量、curlはJSON全体を表示します。切断後は再送前に利用履歴、402なら `error.required_usd`、429なら `error.code` を確認します。キーやエラー全文、通信記録は公開しないでください。

## 料金を比べて接続設定を作る

無検閲版は拒否を減らす調整版ですが、拒否される場合があります。配信版の固定は未確認です。使用前に[モデルごとの処理先と保存条件](SETUP.ja.md)を確認してください。

| 無料ツール | APIキーなしで試せること |
|---|---|
| [LLM API料金比較](https://antirefusal.com/compare) | 比較先の単価を入力し、初回と再利用時の差額、比較先の方が安くなる条件を確認できます。 |
| [OpenCodeの料金計算](https://antirefusal.com/opencode-cost) | 1ターンで発生した複数の呼び出しや再送を、1件ずつ端数処理して合計します。 |
| [クライアント設定の生成](https://antirefusal.com/client-config) | クライアントとモデルを選んで設定をコピーします。キーは自分の利用環境で設定します。 |

[オフライン版](anti-refusal-tools.html)はGitHubの「Download raw file」で保存し、ブラウザーで開きます。選んだモデルは比較・料金計算・設定生成に共通です。旧リリースの料金や設定は自動更新されません。

以前の[クライアント別の確認記録（英語）](CLIENTS.md)ではDeepSeekの接続に模擬応答を使いました。

## 通信なしで金額を計算

```sh
python cost.py 10000 100 --cached 9000
```

上の例は既定の **DeepSeek V4.1 Flash 1214 Abliterated** で、端数処理後は **$0.000766** です。別の単価で計算するには `--model` に冒頭のモデルIDを指定します。第1引数はキャッシュを含む入力合計、第2引数は推論を含む出力です。残高や上限は判定しません。複数のリクエストは1件ずつ計算してから合計します。

以前の接続試験（2026-12-18）ではDeepSeekの模擬応答を使用しました。OpenCode 2.6.1では接続先だけを模擬サーバーに変更し、ストリーミングで返答を受信しました。出典：[料金と接続方法](https://antirefusal.com/pricing#connect)・[モデル](https://antirefusal.com/)・OpenCode [プロバイダー](https://opencode.ai/docs/providers)・[設定](https://opencode.ai/docs/config)（同日確認）。

## 会話アプリ用の無料サンプル

[会話劇4作品](https://antirefusal.com/roleplay)・[キャラクターカード12枚と比較シート](roleplay/README.ja.md)
