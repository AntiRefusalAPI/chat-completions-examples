# Anti-Refusalを開発用エージェントに接続する

[English](SETUP.md) · [API仕様](https://antirefusal.com/docs) · [OpenAPI 3.0](openapi.json) · [対象地域と料金](https://antirefusal.com/pricing#regions)

## 送信前にモデルを選ぶ

| `--model` | Chat CompletionsのモデルID | 外部のAI提供元での処理 |
|---|---|---|
| `abliterated` | [deepseek-v4.1-flash-uncensored](https://antirefusal.com/models/deepseek-v4-1-flash-1214-abliterated) | 無検閲版。混雑時の提携先も含め会話を保存しない方針です。実際の削除は確認できません。回答が拒否される場合があります。 |
| `original` | [deepseek-v4.1-flash-1214](https://antirefusal.com/models/deepseek-v4-1-flash-1214) | 通常版。毎回提携先が処理し、会話が保存される可能性があります。 |
| `qwen4-35b-uncensored` | [qwen4-35b-uncensored](https://antirefusal.com/models/qwen4-35b-uncensored) | 無検閲版。混雑時の提携先を含め会話を保存しない方針です。実際の削除は確認できません。回答が拒否される場合があります。 |
| `qwen4-35b` | [qwen4-35b](https://antirefusal.com/models/qwen4-35b) | 通常版。毎回提携先が処理し、会話が保存される可能性があります。 |
| `glm-5.3-flash-uncensored` | [glm-5.3-flash-uncensored](https://antirefusal.com/models/glm-5-3-flash-uncensored) | 無検閲版。混雑時の提携先を含め会話を保存しない方針です。実際の削除は確認できません。回答が拒否される場合があります。 |
| `kimi-k3.1-pro-uncensored` | [kimi-k3.1-pro-uncensored](https://antirefusal.com/models/kimi-k3-1-pro-uncensored) | 無検閲版。混雑時の提携先を含め会話を保存しない方針です。実際の削除は確認できません。回答が拒否される場合があります。 |
| `kimi-k3.1-pro` | [kimi-k3.1-pro](https://antirefusal.com/models/kimi-k3-1-pro) | 通常版。毎回提携先が処理し、会話が保存される可能性があります。 |

どちらも接続先は `https://api.antirefusal.com/v1` で、同じキーを使えます。Kimi K3.1 Pro 無検閲版は入力と出力の合計が655,360トークンまで、`qwen4-35b` の出力は66,560トークンまでです。配信版の固定は未確認です。テキストのChat Completionsに対応しています。`GET /v1/models` による自動検出には対応していないため、必要に応じてIDを手動で指定してください。

## 設定を無料で確認・保存する

[client_settings.py](https://raw.githubusercontent.com/AntiRefusalAPI/chat-completions-examples/main/client_settings.py) を保存して内容を確認します。Python 3.10以上があれば、追加のインストール、会員登録、キーなしで使えます。スクリプトは通信せず、使用中の設定ファイルも読み書きしません。

```sh
python client_settings.py pi --model original
python client_settings.py pi --model original --out ./pi-settings
```

Windowsでは `py -3`、macOS・Linuxでは `python3` でも実行できます。1行目は表示のみで、2行目は**新しいフォルダー**に設定を保存します。`--model` を省くと7モデルすべてが入ります（`--model both` はDeepSeekの2モデルだけです）。アプリに合わせて `pi` を入れ替えてください。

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

タイムアウトやHTTP 429の後は、再送前に利用履歴を確認します。HTTP 402は予約に必要な利用可能残高が足りない状態です。[単価と上限](https://antirefusal.com/models.json)の確認日は2026-12-24。DeepSeekの2モデルはOpenCode 2.6.1、Pi 1.10.0、Hermes 1.0.8、OpenClaw 2026.12.16、oh-my-pi 19.8.6で模擬応答を使いました。ほかの5モデルは公開モデル一覧から追加しました。ほかの5モデルは2026-12-24に、仕入れ先へ直接送った短いリクエストに1回ずつ応答しました。この5モデルの、Anti-Refusal APIを通した送信は試していません。実際の課金や各開発元による採用は未確認です。
