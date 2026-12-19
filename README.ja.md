# Anti-Refusal API 接続サンプル

[English](README.md) · [料金・対象地域・受付状況](https://antirefusal.com/pricing?utm_source=github&utm_medium=referral&utm_campaign=pilot&utm_content=readme-ja)

毎朝、手つかずの朝食が配膳用エレベーターで戻ってくる。伝票には九号室。エイダのホテルには八号室までしかない。食堂の伝票を調べる？　それとも次の注文の電話に耳を澄ます？

**[四つの短い物語で返事を選ぶ](https://antirefusal.com/roleplay)**。相手はエイダ、ニナ、モーラ、イヴォ。会話はあらかじめ書いた創作で、モデルによる生成はありません。APIキーや会話履歴、個人情報の入力は不要です。[全12作のキャラクターカードと比較シート](roleplay/README.ja.md)

## APIを使う方へ

Anti-Refusal運営者による、個人開発者向けのChat Completions接続例です。料金は前払いです。ご本人の副業・受託開発にも使えます。納品物にキーを含めたり、顧客があなたの残高で回答を生成できる仕組みを提供したりしないでください。Responses APIには対応していません。

## 料金を比べて接続設定を作る

**入力10万・出力1,000トークンで、初回は$0.007870です。** 初めて送る入力も100万トークンで$0.075。キャッシュの割引があるプランと比べるときは、再利用する量を変えて試せます。

| 無料ツール | APIキーなしで試せること |
|---|---|
| [LLM API料金比較](https://antirefusal.com/compare) | 比較先の単価を入力し、初回と再利用時の差額、比較先の方が安くなる条件を確認できます。 |
| [OpenCodeの料金計算](https://antirefusal.com/opencode-cost) | 1ターンで発生した複数の呼び出しや再送を、1件ずつ端数処理して合計します。 |
| [クライアント設定の生成](https://antirefusal.com/client-config) | クライアントとモデルを選んで設定をコピーします。キーは自分の利用環境で設定します。 |

**オフラインで使う場合**は、[HTMLファイル](https://github.com/AntiRefusalAPI/chat-completions-examples/releases/download/v2026.12.18/anti-refusal-tools.html)を保存し、ブラウザで開いてください。3つのツールが日本語、英語、中国語（簡体字・繁体字）、韓国語、スペイン語、ポルトガル語で使えます。計算と設定生成に通信、登録、インストールは不要です。資料のリンクを開くときはインターネット接続が必要です。

> 添付版（v2026.12.18）に表示される登録人数の上限は旧情報です。2026年12月19日に人数制限を撤廃しました。[現在の受付状況と支払い条件](https://antirefusal.com/pricing)をご確認ください。

比較先の初期値は架空のプランです。出力を1,000トークンに固定し、入力10万トークンのうち31,625トークンを再利用すると同額、31,626トークンからは比較先が安くなります。[計算方法](https://antirefusal.com/guides/cache-break-even)・[技術記事30本](https://antirefusal.com/guides)

OpenCode、Cline、Aider、Continue、Goose、Kilo Codeはコマンドライン版を、Cherry Studio、Open WebUI、LibreChat、AnythingLLMは接続部分を模擬APIで検証しました。[確認した版・範囲と計算例（英語）](CLIENTS.md)

## まず通信なしで金額を計算

```sh
python cost.py 10000 100 --cached 9000
```

初めて送る入力も100万トークンで **$0.075**、出力は100万で **$0.37**。上の試算は端数処理後で$0.000788です。第1引数はキャッシュを含む入力合計、第2引数は推論を含む出力です。キャッシュ分も同じ入力単価で、もう一度足す必要はありません。通信や文脈長・残高の判定は行いません。複数件は1件ずつ計算してから合計します。

## モデルを選ぶ

DeepSeek V4.1 Flash 1214の2モデルを同じキー・単価で使えます。HTTPのサンプルは無検閲版に1回送ります。通常版を試す場合は、実行前に `model` の値だけを変更してください。

| モデル | `model` | 会話の扱い |
|---|---|---|
| 無検閲版（Abliterated） | `deepseek-v4.1-flash-uncensored` | Refuselessは混雑時に提携先でも処理します。いずれも会話を保存しない方針です |
| 通常版 | `deepseek-v4.1-flash-1214` | 毎回提携先が処理し、会話を保存する場合があります |

無検閲版は拒否を減らす調整がされていますが、応答が止まる場合もあります。版の固定は未確認です。どちらでも個人情報や秘密情報は送らないでください。[処理先と保存条件](https://antirefusal.com/pricing#faq)を確認できます。

## 有料で1回接続する

空き状況と利用条件を確認し、登録・メール確認後に$5からチャージします。購入分ごとに150日間有効です。アプリ用に発行したキーを秘密情報管理ツールで環境変数 `ANTI_REFUSAL_API_KEY` に設定してください。実行ごとに利用料が発生し得るため、次から1つ選びます。

```sh
python chat.py
```

ほかに、fetch内蔵のNode.jsなら `node chat.mjs`、bashとcurlなら `bash chat.sh`。PythonとJavaScriptは返答と利用量、curlはJSON全体を表示します。切断後は再送前に利用履歴、402なら `error.required_usd`、429なら `error.code` を確認します。キーやエラー全文、通信記録は公開しないでください。

## OpenCode V2

空のプロジェクト直下に[設定例](opencode.example.json)を `opencode.json` として保存します。既存の設定には `providers.antirefusal` の項目だけを追加します。上記環境変数を設定した状態で、`/models` から無検閲版 `antirefusal/deepseek-v4.1-flash-uncensored` または通常版 `antirefusal/deepseek-v4.1-flash-1214` を選び、新規の会話で「OKとだけ答えて」と送ります。履歴やツールの出力も入力に含まれることがあります。

2026-12-18、手元の模擬応答でサンプルを確認。OpenCode 2.6.1では接続先だけを模擬サーバーに変更し、ストリーミングで返答を受信しました。出典：[料金と接続方法](https://antirefusal.com/pricing#connect)・[モデル](https://antirefusal.com/)・OpenCode [プロバイダー](https://opencode.ai/docs/providers)・[設定](https://opencode.ai/docs/config)（同日確認）。
