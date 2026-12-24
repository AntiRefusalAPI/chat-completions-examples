# DeepSeek HarnessにAnti-Refusalを追加する

[English](README.md) · [料金と利用条件](https://antirefusal.com/pricing) · [APIガイド](https://antirefusal.com/docs)

[DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) **0.3.0-rc.4** の `web` プロフィールに、テキスト用の7モデルを追加します。DSH内蔵のpi-ai接続機能を使います。このプラグインにインストール用スクリプト、ツール、常駐処理はありません。

## キーを使わずに導入を確認する

1. DSHを停止し、プロフィールの控えを取ります。`antirefusal` または `llm-pi-ai-antirefusal` が登録済みなら、二重に追加しないでください。導入前に `package.json` と `cordis.patch.yml` を確認します。
2. Git、`dsh`、pnpmが使える環境で実行します。

   ```sh
   git clone --depth 1 https://github.com/AntiRefusalAPI/chat-completions-examples.git
   cd chat-completions-examples
   dsh plugin --profile web add file:./dsh-plugin-antirefusal
   dsh web --dump-config
   ```

   `file:` を省くと、削除後もリンクが残ります。再インストールに備えて、取得したフォルダーは同じ場所に残してください。
3. 出力の `llm-pi-ai-antirefusal` に `https://api.antirefusal.com/v1`、`ANTI_REFUSAL_API_KEY`、下記の7つのIDがあれば設定が読み込まれています。プロンプトは送信されません。設定全体の出力は共有しないでください。キーがないとモデル選択欄に表示されない場合があります。`/v1/models` は非対応なので、**Fetch available models** は使いません。

## 送信前にモデルを選ぶ

| モデルID | 外部のAI提供元での処理 |
|---|---|
| `deepseek-v4.1-flash-uncensored` | 調整版（Abliterated）。混雑時の提携先を含め会話を保存しない方針です。実際の削除は未確認で、応答が拒否される場合があります。 |
| `deepseek-v4.1-flash-1214` | 通常版。毎回提携先が処理し、会話が保存される可能性があります。 |
| `qwen4-35b-uncensored` | 無検閲版。混雑時の提携先を含め会話を保存しない方針です。実際の削除は未確認です。100万トークンの入力／出力は$0.085 / $0.27。 |
| `qwen4-35b` | 通常版。毎回提携先が処理し、会話が保存される可能性があります。100万トークンの入力／出力は$0.085 / $0.27。 |
| `glm-5.3-flash-uncensored` | 無検閲版。混雑時の提携先を含め会話を保存しない方針です。実際の削除は未確認です。100万トークンの入力／出力は$0.20 / $0.83。 |
| `kimi-k3.1-pro-uncensored` | 無検閲版。混雑時の提携先を含め会話を保存しない方針です。実際の削除は未確認です。100万トークンの入力／出力は$2.32 / $4.65。 |
| `kimi-k3.1-pro` | 通常版。毎回提携先が処理し、会話が保存される可能性があります。100万トークンの入力／出力は$2.32 / $4.65。 |

どのモデルも配信版の固定は未確認です。**DSHの費用表示が0でも、送信は有料です。** この接続方式では単価を設定できません。DeepSeekは100万トークン当たり**入力は$0.075**（キャッシュ入力も同額）、**出力は$0.37**（推論分を含む）です。リクエストごとの丸め後の控除額は利用履歴で確認してください。[モデルと単価](https://antirefusal.com/models.json)の確認日：2026-12-24。

`dsh web` の起動環境に秘密情報の管理ツールから `ANTI_REFUSAL_API_KEY` を設定します。コマンド履歴、共有ファイル、会話には書かないでください。DSHに保存済みのキーが優先されます。**Settings → Models** で **Anti-Refusal** と接続先を確認し、新規セッションで使うモデルを選んでIDを確認します。選択すると次回以降の既定モデルも変わる場合があります。

DSHは会話や履歴、ツールの定義と実行結果を `https://api.antirefusal.com/v1/chat/completions` に送ります。1回の操作で複数の有料リクエストが発生する場合があります。ファイルやツールへのアクセス権を確認し、個人情報や秘密情報を含めないでください。端末内の履歴と保存したキーはDSHが管理します。DeepSeekの2モデルの確認には模擬応答を使いました。ほかの5モデルは2026-12-24に、仕入れ先へ直接送った短いリクエストに1回ずつ応答しました。この5モデルの、Anti-Refusal APIを通した送信は試していません。

## 取り外す

既定モデルを別のものに戻します。この接続専用にDSHに保存したキーがあれば消し、不要になった環境変数を外します。DSHを停止し、`dsh plugin --profile web remove dsh-plugin-antirefusal` の後に `dsh web --dump-config` で確認します。接続設定を編集した場合は、控えから該当箇所だけを戻してください。
