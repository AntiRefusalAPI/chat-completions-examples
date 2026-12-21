# Anti-Refusal API 接続例：DeepSeek V4.1 Flash 1214

[English](README.md) · [料金・利用条件](https://antirefusal.com/pricing?utm_source=github&utm_medium=referral&utm_campaign=pilot&utm_content=readme-ja) · [新規登録・チャージの受付状況](https://antirefusal.com/status)

**初めて送る入力も100万トークンで$0.075です。** キャッシュ入力も同額で、推論を含む出力は**100万トークンで$0.37**です。

Anti-Refusalは、[DeepSeek V4.1 Flash 1214の2モデル](https://antirefusal.com/models/deepseek-v4-1-flash)をOpenAI互換のChat Completionsで提供しています。無検閲APIを探している方は **無検閲版（Abliterated）** を選べます。回答の拒否を減らすよう調整していますが、拒否される場合もあります。**通常版**も同じキーと単価で使えます。配信される版の固定は未確認です。

**チャージは$5から。** 入金ごとに反映から150日間使えます。自動チャージはありません。[モデルIDと単価（JSON）](https://antirefusal.com/models.json)

[Anti-Refusal](https://antirefusal.com/) は個人開発者向けの前払いAPIです。[LiteLLMの接続手順](LITELLM.md#litellmからanti-refusalを使う)では、送信先とモデルIDを無料で確認できます。[Pythonの実行例](litellm_chat.py)は `--send` を付けたときだけ有料のリクエストを送ります。

## 開発用エージェントとAI SDKの設定

[OpenCode V2・Pi・Hermes Agent・OpenClaw・oh-my-pi](SETUP.ja.md) · [OpenAPI仕様](openapi.json)

モデルを選んで[通信なしで設定を保存](client_settings.py)できます。使用中の設定は変更しません。[AI SDKの例](chat-ai-sdk.mjs)は `node chat-ai-sdk.mjs original` で送信先を確認できます。`--send` を付けると有料です。[モデルごとの送信先と保存方針](SETUP.ja.md)を先に確認してください。

## OpenCode・Clineの接続設定

設定の確認とコピーは無料です。APIにメッセージを送ると、前払い残高から利用料が引かれます。

| アプリ | 通常版の設定 | 無検閲版の設定 |
|---|---|---|
| OpenCode V2 | [通常版](https://antirefusal.com/client-config?client=opencode&model=original) | [無検閲版](https://antirefusal.com/client-config?client=opencode) |
| Cline | [通常版](https://antirefusal.com/client-config?client=cline&model=original) | [無検閲版](https://antirefusal.com/client-config?client=cline) |

初回に入力1万・出力100トークンを使った場合、1件の利用料は端数処理後で **$0.000788** です。

全利用者の累計入金が **$1,000** に達すると、新規登録とチャージを一時停止します。返金した分も累計に含めます。購入済みの残高は引き続き使えます。登録・チャージの前に受付状況をご確認ください。

[料金・利用制限](https://antirefusal.com/pricing#limits)と受付条件は2026-12-20時点のものです。

## 短いメッセージで接続を試す

1. [年齢と対象地域](https://antirefusal.com/pricing#regions)を確認します。個人開発者向けで、ご本人の副業・受託開発にも使えます。納品物にキーを含めたり、顧客があなたの残高で回答を生成できる仕組みを提供したりしないでください。
2. [登録・ログイン画面](https://api.antirefusal.com/pay/?lang=ja)でアカウントを作成し、メールアドレスを確認して「チャージ」を選びます。残高への反映を確認したら「APIキー・接続」でキーを発行します。
3. 空のフォルダーで、**選んだアプリとモデルの手順だけ**を試します。個人情報や秘密情報は送らないでください。通常版は毎回提携先で処理され、会話が保存される場合があります。

### OpenCode V2（コマンドライン版）

上の表で選んだOpenCode用の設定を `opencode.json` として保存します。両モデルを使う場合は[2モデル用の設定例](opencode.example.json)を同じ名前で保存します。既存の設定には `providers.antirefusal` だけを追加します。

手元の秘密情報管理ツールで環境変数 `ANTI_REFUSAL_API_KEY` にキーを設定し、プロジェクトのフォルダーで**設定したモデルのコマンドだけ**を実行します。

**通常版**

```sh
opencode --standalone run --title "API check" --model antirefusal/deepseek-v4.1-flash-1214 "Reply with OK."
```

**無検閲版**

```sh
opencode --standalone run --title "API check" --model antirefusal/deepseek-v4.1-flash-uncensored "Reply with OK."
```

[OpenCodeの接続手順（無検閲版の例）](https://antirefusal.com/guides/opencode)

### Cline

Clineで **OpenAI Compatible** を選び、**Base URL** に `https://api.antirefusal.com/v1` を入力します。キーはClineのAPIキー欄だけに設定してください。**Model ID** には選んだモデルの値を入力します。

- 通常版：`deepseek-v4.1-flash-1214`
- 無検閲版：`deepseek-v4.1-flash-uncensored`

自動承認をオフにし、新しいタスクで「OKとだけ答えて」と送ります。[Clineの接続手順（無検閲版の例）](https://antirefusal.com/guides/cline)

### 実際の利用料を確認する

返答を受け取ったら「利用履歴」の「最近の API 利用」で、モデル・トークン数・利用料を確認します。1回の指示でも複数の有料リクエストが発生することがあります。会話履歴やツールの結果も入力に含まれる場合があります。

## HTTPで有料リクエストを1件だけ送る場合

サンプルはOpenAI互換のChat Completionsを使います。Responses APIには対応していません。アプリの設定にかかわらず、初期値は無検閲版です。通常版を試す場合は実行前に `model` を `deepseek-v4.1-flash-1214` に変更します。手元の秘密情報管理ツールで環境変数 `ANTI_REFUSAL_API_KEY` にキーを設定し、このリポジトリの例から1つ選んで実行します。

```sh
python chat.py
```

ほかに、fetch内蔵のNode.jsなら `node chat.mjs`、bashとcurlなら `bash chat.sh`。PythonとJavaScriptは返答と利用量、curlはJSON全体を表示します。切断後は再送前に利用履歴、402なら `error.required_usd`、429なら `error.code` を確認します。キーやエラー全文、通信記録は公開しないでください。

## モデルを選ぶ

DeepSeek V4.1 Flash 1214の2モデルを同じキー・単価で使えます。HTTPのサンプルは無検閲版に1回送ります。通常版を試す場合は、実行前に `model` の値だけを変更してください。

| モデル | `model` | 会話の扱い |
|---|---|---|
| 無検閲版（Abliterated） | `deepseek-v4.1-flash-uncensored` | 混雑時は外部の提携先でも処理する場合があります。どの処理先も会話を保存しない方針です。 |
| 通常版 | `deepseek-v4.1-flash-1214` | 毎回、外部の提携先が処理し、会話が保存される場合があります。 |

無検閲版は拒否を減らす調整がされていますが、応答が止まる場合もあります。版の固定は未確認です。どちらでも個人情報や秘密情報は送らないでください。[処理先と保存条件](https://antirefusal.com/pricing#faq)を確認できます。

## 料金を比べて接続設定を作る

**入力10万・出力1,000トークンで、初回は$0.007870です。** 初めて送る入力も100万トークンで$0.075。キャッシュの割引があるプランと比べるときは、再利用する量を変えて試せます。

| 無料ツール | APIキーなしで試せること |
|---|---|
| [LLM API料金比較](https://antirefusal.com/compare) | 比較先の単価を入力し、初回と再利用時の差額、比較先の方が安くなる条件を確認できます。 |
| [OpenCodeの料金計算](https://antirefusal.com/opencode-cost) | 1ターンで発生した複数の呼び出しや再送を、1件ずつ端数処理して合計します。 |
| [クライアント設定の生成](https://antirefusal.com/client-config) | クライアントとモデルを選んで設定をコピーします。キーは自分の利用環境で設定します。 |

**オフラインで使う場合**は、[HTMLファイル](https://github.com/AntiRefusalAPI/chat-completions-examples/releases/download/v2026.12.20/anti-refusal-tools.html)を保存し、ブラウザで開いてください。3つのツールが日本語、英語、中国語（簡体字・繁体字）、韓国語、スペイン語、ポルトガル語で使えます。計算と設定生成に通信、登録、インストールは不要です。資料のリンクを開くときはインターネット接続が必要です。

[コード例と料金を試せるデモ](https://github.com/AntiRefusalAPI/chat-completions-examples/releases/download/v2026.12.20/try.html)もオフラインで動きます。収録した回答は説明用の例です。実際のAPIには接続しません。

> 旧版（v2026.12.18）の登録人数の上限は撤廃済みです。配布ファイルは自動更新されません。[現在の受付状況と支払い条件](https://antirefusal.com/pricing)をご確認ください。

比較先の初期値は架空のプランです。出力を1,000トークンに固定し、入力10万トークンのうち31,625トークンを再利用すると同額、31,626トークンからは比較先が安くなります。[計算方法](https://antirefusal.com/guides/cache-break-even)・[技術記事30本](https://antirefusal.com/guides)

OpenCode、Cline、Aider、Continue、Goose、Kilo Codeはコマンドライン版を、Cherry Studio、Open WebUI、LibreChat、AnythingLLMは接続部分を模擬APIで検証しました。[確認した版・範囲と計算例（英語）](CLIENTS.md)

## 通信なしで金額を計算

```sh
python cost.py 10000 100 --cached 9000
```

初めて送る入力も100万トークンで **$0.075**、出力は100万で **$0.37**。上の試算は端数処理後で$0.000788です。第1引数はキャッシュを含む入力合計、第2引数は推論を含む出力です。キャッシュ分も同じ入力単価で、もう一度足す必要はありません。通信や文脈長・残高の判定は行いません。複数件は1件ずつ計算してから合計します。

2026-12-18、手元の模擬応答でサンプルを確認。OpenCode 2.6.1では接続先だけを模擬サーバーに変更し、ストリーミングで返答を受信しました。出典：[料金と接続方法](https://antirefusal.com/pricing#connect)・[モデル](https://antirefusal.com/)・OpenCode [プロバイダー](https://opencode.ai/docs/providers)・[設定](https://opencode.ai/docs/config)（同日確認）。

## 会話アプリ用の無料サンプル

[会話劇4作品](https://antirefusal.com/roleplay)・[キャラクターカード12枚と比較シート](roleplay/README.ja.md)
