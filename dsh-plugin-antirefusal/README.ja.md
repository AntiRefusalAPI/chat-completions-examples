# DeepSeek HarnessにAnti-Refusalを追加する

[English](README.md) · [料金と利用条件](https://antirefusal.com/pricing) · [APIガイド](https://antirefusal.com/docs)

[DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) **0.3.0-rc.4** の `web` プロフィールに、テキスト用のモデルを追加します。DSH内蔵のpi-ai接続機能を使います。このプラグインにインストール用スクリプト、ツール、常駐処理はありません。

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
3. 出力の `llm-pi-ai-antirefusal` に `https://api.antirefusal.com/v1`、`ANTI_REFUSAL_API_KEY`、下記の一覧のIDがあれば設定が読み込まれています。プロンプトは送信されません。設定全体の出力は共有しないでください。キーがないとモデル選択欄に表示されない場合があります。`/v1/models` は非対応なので、**Fetch available models** は使いません。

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

**DSHの費用表示が0でも、API利用料は残高から引かれます。** 期限内のお試し分を先に使います。入金前は[お試しの対象と上限](https://antirefusal.com/trial-terms)を確認してください。この接続方式では単価を設定できません。[モデルごとの単価と必要残高](../README.ja.md)（2026-12-26適用）と、利用履歴で実際の控除額を確認してください。関数呼び出しが未確認のモデルではツールを無効にしてください。

`dsh web` の起動環境に秘密情報の管理ツールから `ANTI_REFUSAL_API_KEY` を設定します。コマンド履歴、共有ファイル、会話には書かないでください。DSHに保存済みのキーが優先されます。**Settings → Models** で **Anti-Refusal** と接続先を確認し、新規セッションで使うモデルを選んでIDを確認します。選択すると次回以降の既定モデルも変わる場合があります。

DSHは会話や履歴、ツールの定義と実行結果を `https://api.antirefusal.com/v1/chat/completions` に送ります。1回の操作で複数の有料リクエストが発生する場合があります。ファイルやツールへのアクセス権を確認し、個人情報や秘密情報を含めないでください。端末内の履歴と保存したキーはDSHが管理します。DSHでの過去の確認はDeepSeek V4.1 Flash 1214の両版の模擬応答です。[中継の試験範囲](../SETUP.ja.md)とは異なります。

## 取り外す

既定モデルを別のものに戻します。この接続専用にDSHに保存したキーがあれば消し、不要になった環境変数を外します。DSHを停止し、`dsh plugin --profile web remove dsh-plugin-antirefusal` の後に `dsh web --dump-config` で確認します。接続設定を編集した場合は、控えから該当箇所だけを戻してください。
