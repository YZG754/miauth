# TOTP 認証アプリ

[中文](README.md) · [English](README.en.md) · [日本語](README.ja.md)

完全ローカル動作の TOTP 二要素認証（2FA）アプリです。当方のサーバーはなく、秘密鍵は自分の端末にのみ保存され、同期は自分のクラウド / WebDAV 上の暗号化バックアップファイルで行います。UI は中文 / English / 日本語対応、右上のセレクターで即時切り替えできます。

## 機能

- アカウント追加：`otpauth://` リンク（QRコードの文字列）の貼り付け、またはサービス名 / アカウント / Base32 秘密鍵の手動入力
- 6桁コードは30秒ごとに更新、カウントダウンバー付き。コードをタップ/クリックでコピー
- アカウント削除（確認付き）
- 暗号化バックアップ：パスワードを PBKDF2-SHA256（21万回）で鍵導出し AES-GCM 暗号化。書き出し/読み込みは全プラットフォーム互換
- WebDAV 同期：自分の WebDAV へ同じ暗号化バックアップをアップロード/ダウンロード
- ダーク/ライトはシステム追従（Web / PWA / 拡張 / Android）
- Android ホーム画面ウィジェット：先頭4アカウントのコードを表示、1分ごとに自動更新、タイトルタップで即時更新、行タップでそのコードをコピー（ホーム長押し → ウィジェット → TOTP。先にアプリでアカウント追加すれば自動同期）
- 初回ガイドでホットキー / トレイ / ウィジェット / WebDAV 同期 / 暗号化バックアップを説明
- デスクトップ版はシステム常駐：トレイアイコン、グローバルホットキー（既定 Ctrl+Alt+T）でクイック選択、数字キーでコピー、自動起動切り替え

## プラットフォームとインストール

| プラットフォーム | 形式 | インストール |
|---|---|---|
| Windows | `TOTP-Authenticator-windows.exe` | [Releases](../../releases) からダウンロードしてダブルクリック。インストーラー不要 |
| macOS | `TOTP-Authenticator-macos.zip` | 解凍して `.app` を開く。初回ブロック時は右クリック → 開く |
| Linux | `TOTP-Authenticator-linux` | ダウンロード後 `chmod +x` して実行（GUI必須） |
| Android | `TOTP-Authenticator-android.apk` | APK をインストール（「不明なアプリのインストール」を許可） |
| Chrome / Edge | ブラウザ拡張（Manifest V3） | `TOTP-Authenticator-extension.zip` を解凍 → 拡張機能ページでデベロッパーモード有効 →「パッケージ化されていない拡張機能を読み込む」でフォルダ選択 |
| Firefox | 同じ拡張パッケージ | `about:debugging` →「この Firefox」→「一時的なアドオンを読み込む」で `manifest.json` を選択（一時的。再起動後は再読み込み） |
| Web / PWA | Webページ | `TOTP-Authenticator-web-pwa.zip` を解凍して `index.html` を開く。https/localhost で配信すれば「アプリをインストール / ホーム画面に追加」可能 |

## 同期の設定（WebDAV、堅果雲の例）

1. 堅果雲に登録（無料版で十分）、デスクトップクライアントを入れてログイン
2. クライアントの「設定 → サードパーティアプリ管理 → アプリパスワード追加」で名前（例：`TOTP`）を付けてアプリパスワードを生成（一度だけ表示。誰にも送らないこと）
3. 本アプリに入力：
   - ファイルURL：`https://dav.jianguoyun.com/dav/totp-backup.json`
   - アカウント：堅果雲のメールアドレス
   - アプリパスワード：生成したもの
   - バックアップパスワード：自分で決める（バックアップファイルの暗号化用。アプリパスワードとは別）
4. 一方の端末で「アップロード ↑」、もう一方で「ダウンロード ↓」。アカウントは重複排除してマージされます

注意：Web版からの WebDAV 直接接続はブラウザの CORS で遮断される場合があります。その場合は「暗号化バックアップを書き出し」て同期フォルダ/クラウドに置き、別端末で「バックアップを読み込み」してください。結果は同じです。デスクトップ版と拡張版に CORS 制限はありません。

## セキュリティ

- 端末に保存された秘密鍵は暗号化されていません（Web/PWA/Android は localStorage、拡張は `chrome.storage.local`、デスクトップは `~/.totp-authenticator/accounts.json`）。公共のパソコンでは使わないでください。
- バックアップの安全性はバックアップパスワードの強さ次第です。パスワードを失うと復旧できません。
- リカバリーコード、アプリパスワード、TOTP 秘密鍵をチャットに貼らないでください。貼ってしまったら各サービスでリセットを。
- テレメトリ送信はありません。ネットワーク通信は自分で押した WebDAV アップロード/ダウンロードのみです。

## ソースからビルド

デスクトップ（Windows / macOS / Linux）：

```bash
pip install -r desktop/requirements.txt pyinstaller
python desktop/totp_app.py --selftest   # RFC 6238 ベクター + バックアップ往復 + 三言語キー一致
pyinstaller --onefile --windowed --collect-all pynput desktop/totp_app.py
```

Android（Capacitor で Web版をラップ）：

```bash
cd android
mkdir -p www && cp ../web/index.html ../web/app.js ../web/icon-*.png www/
npm install && npx cap add android && npx cap sync android
cd android && ./gradlew assembleDebug
```

Web / PWA / 拡張：`web/` または `extension/` フォルダをそのまま使用、ビルド不要。

`v*` タグを push すると GitHub Actions が三OSデスクトップ版 + Android APK + 拡張 zip + Web zip をビルドして Releases に公開します。

## ライセンス

[MIT](LICENSE)
