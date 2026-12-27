# Anti-Refusalを開発用エージェントに接続する

[English](SETUP.md) · [API仕様](https://antirefusal.com/docs) · [OpenAPI 3.0](openapi.json) · [対象地域と料金](https://antirefusal.com/pricing#regions)

## 送信前にモデルを選ぶ

| モデルID | 処理と保存 | 関数呼び出し |
|---|---|---|
| [deepseek-v4.1-flash-uncensored](https://antirefusal.com/models/deepseek-v4-1-flash-1214-abliterated) | 混雑時は提携先で処理する場合があります。どの処理先も会話を保存しない方針です。回答が拒否されることはあります。 | 対応 |
| [deepseek-v4.1-flash-1214](https://antirefusal.com/models/deepseek-v4-1-flash-1214) | 通常版は毎回、提携先が処理します。会話が保存される場合があります。個人情報や秘密情報は送らないでください。 | 対応 |
| [qwen4-35b-uncensored](https://antirefusal.com/models/qwen4-35b-uncensored) | 混雑時は提携先で処理する場合があります。どの処理先も会話を保存しない方針です。回答が拒否されることはあります。 | 対応 |
| [glm-5.3-flash-uncensored](https://antirefusal.com/models/glm-5-3-flash-uncensored) | 混雑時は提携先で処理する場合があります。どの処理先も会話を保存しない方針です。回答が拒否されることはあります。 | 対応 |
| [glm-5.4-uncensored](https://antirefusal.com/models/glm-5-4-uncensored) | 提供元の自社サーバーでのみ処理し、入力と出力を保存しない方針です。 | 未確認 |
| [kimi-k3.1-pro-uncensored](https://antirefusal.com/models/kimi-k3-1-pro-uncensored) | 混雑時は提携先で処理する場合があります。どの処理先も会話を保存しない方針です。回答が拒否されることはあります。入力と最大出力の合計は655,360トークンまでです。送信サイズも制限するため、合計が上限より少なくても受付できない場合があります。 | 対応 |
| [kimi-k3.1-pro](https://antirefusal.com/models/kimi-k3-1-pro) | 通常版は毎回、提携先が処理します。会話が保存される場合があります。個人情報や秘密情報は送らないでください。 | 対応 |

接続先は `https://api.antirefusal.com/v1` です。テキストのChat Completionsを使い、IDを手動で指定します。配信版の固定と保存方針の履行は未確認です。関数呼び出しが未確認のモデルでは、ツールを無効にしてテキストから試してください。

## 設定を無料で確認・保存する

[client_settings.py](https://raw.githubusercontent.com/AntiRefusalAPI/chat-completions-examples/main/client_settings.py) を保存して内容を確認します。Python 3.10以上があれば、追加のインストール、会員登録、キーなしで使えます。スクリプトは通信せず、使用中の設定ファイルも読み書きしません。

```sh
python client_settings.py pi --model original
python client_settings.py pi --model original --out ./pi-settings
```

1行目は表示のみ、2行目は新しいフォルダーに設定を保存します。`--model` を省くと掲載中の全モデルを含めます。個別のIDのほか、DeepSeekの無検閲版は `abliterated`、通常版は `original`、この組だけなら `both` を指定できます。

| 指定する値 | 全モデルの設定例 | 既定の配置先 | 追加する項目 |
|---|---|---|---|
| `opencode` | [OpenCode V2](opencode.example.json) | プロジェクト直下の `opencode.json` | `providers.antirefusal` |
| `pi` | [Pi](pi-models.example.json) | `~/.pi/agent/models.json` | `providers.antirefusal` |
| `hermes` | [Hermes Agent](hermes.example.yaml) | `~/.hermes/config.yaml` | `providers.antirefusal` |
| `openclaw` | [OpenClaw](openclaw.example.json) | `~/.openclaw/openclaw.json` | `models.providers.antirefusal` |
| `oh-my-pi` | [oh-my-pi](omp-models.example.yml) | `~/.omp/agent/models.yml` | `providers.antirefusal` |

`~` はWindowsでは `%USERPROFILE%`、macOS・Linuxでは `$HOME` です。別のプロファイルを使う場合はその保存先を確認してください。Pythonがない場合は[設定を直接ダウンロード](https://antirefusal.com/docs#agent-settings)できます。

1. 既存の設定は同じアクセス制限のまま手元にバックアップします。`opencode.jsonc` などの別形式も確認してください。キーやバックアップはGitで共有しません。
2. 既存ファイルには表の項目だけを追加し、コメント・他社の設定・既定値は残します。すでに `antirefusal` があれば作業を止めて比較してください。設定がなければ新しいファイルを配置します。oh-my-piはYAMLとして読み込めるJSON形式です。
3. [受付状況](https://antirefusal.com/status)と[利用条件](https://antirefusal.com/pricing)を確認し、アプリを起動する環境の `ANTI_REFUSAL_API_KEY` にローカルの秘密情報管理機能でキーを設定します。oh-my-piは未設定だと変数名をキーとして送る場合があります。`antirefusal` を選択し、モデルIDを確認します。
4. 戻すときは、以前のプロバイダーを選んで追加項目だけを外します。バックアップの復元は他に変更がない場合だけ行います。新規ファイルを消すときも、追加した設定以外が含まれていないことを先に確認します。

## 最初の有料リクエスト

個人情報や秘密情報を送らないでください。エージェントはファイル、会話履歴、ツール実行結果を複数回送る場合があります。権限や自動再試行の設定を先に確認してください。1件だけ試すときは、Node.js 24以上で[AI SDKの例](chat-ai-sdk.mjs)の送信先を確認できます。

```sh
node chat-ai-sdk.mjs original
```

送信先を確認し、空の作業フォルダーに `chat-ai-sdk.mjs` をコピーします。**有料で1件送る場合だけ**そこで次のように実行します。この例は自動再試行とリダイレクトを無効にしています。

```sh
npm install ai@7.1.16 @ai-sdk/openai-compatible@3.0.110
node chat-ai-sdk.mjs original --send
```

タイムアウトやHTTP 429の後は再送前に利用履歴を確認します。HTTP 402の場合は `error.required_usd` と利用可能残高を確認します。[単価と上限](https://antirefusal.com/models.json)（2026-12-26適用）。

## 過去の確認範囲

- DeepSeek V4.1 Flash 1214の両版は、OpenCode 2.6.1、Pi 1.10.0、Hermes 1.0.8、OpenClaw 2026.12.16、oh-my-pi 19.8.6で模擬応答を確認しました。
- 2026-12-24〜25日（日本時間）、隔離した中継から実際の提供元に送信し、通常応答・ストリーミング・関数呼び出しを確認した対象：`deepseek-v4.1-flash-uncensored`、`deepseek-v4.1-flash-1214`、`qwen4-35b-uncensored`、`glm-5.3-flash-uncensored`、`kimi-k3.1-pro-uncensored`、`kimi-k3.1-pro`。
- 2026-12-26（日本時間）、隔離した中継で無検閲版DeepSeekとGLM 5.4の短いテキスト応答を各1回確認しました。この試験ではストリーミングと関数呼び出しを試していません。

これらの試験で、公開APIでの課金や各アプリの全機能は確認していません。
