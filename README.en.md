# TOTP Authenticator

[中文](README.md) · [English](README.en.md) · [日本語](README.ja.md)

A fully local TOTP two-factor (2FA) authenticator. There is no server of ours: secrets stay on your own devices, and sync happens through an encrypted backup file on your own cloud drive / WebDAV. UI in Chinese / English / Japanese, switchable live from the top-right selector.

## Features

- Add accounts by pasting an `otpauth://` link (from a QR code) or entering service / account / Base32 secret manually
- 6-digit codes refresh every 30 seconds with a countdown bar; tap/click a code to copy
- Delete accounts (with confirmation)
- Encrypted backup: password → PBKDF2-SHA256 (210k iterations) → AES-GCM; export/import, fully compatible across all platforms
- WebDAV sync: upload/download the same encrypted backup to your own WebDAV
- Dark/light follows the system (Web / PWA / extension / Android)
- Android home-screen widget: shows the first 4 accounts' codes, refreshes every minute, tap the title to refresh now, tap a row to copy that code (long-press home screen → Widgets → TOTP; add accounts in the app first, the widget syncs automatically)
- First-run guide explaining the hotkey, tray, widget, WebDAV sync, and encrypted backup
- Desktop system integration: tray icon (right-click menu: click an account to copy its code, Open, Sync, Settings, Start at login, Quit); closing the window minimizes to tray
- Global hotkey (default `Ctrl+Alt+T`, configurable in Settings): a compact 320px frameless quick-pick popup appears next to the mouse cursor (clamped to the screen); number keys 1–9 or click to copy a code, Esc closes
- Start-at-login toggle (Windows registry / macOS LaunchAgent / Linux autostart), right-click menu on the account list (copy / delete)

## Platforms & install

| Platform | Form | Install |
|---|---|---|
| Windows | `TOTP-Authenticator-windows.exe` | Download from [Releases](../../releases), double-click; no installer |
| macOS | `TOTP-Authenticator-macos.zip` | Unzip and open the `.app`; if blocked first time, right-click → Open |
| Linux | `TOTP-Authenticator-linux` | Download, `chmod +x`, run (GUI required) |
| Android | `TOTP-Authenticator-android.apk` | Install the APK (allow "install unknown apps") |
| Chrome / Edge | Browser extension (Manifest V3) | Download `TOTP-Authenticator-extension.zip`, unzip → extensions page → enable Developer mode → "Load unpacked" and pick the folder |
| Firefox | Same extension package | `about:debugging` → "This Firefox" → "Load Temporary Add-on", pick `manifest.json` (temporary; reload after restart) |
| Web / PWA | Web page | Download `TOTP-Authenticator-web-pwa.zip`, unzip, open `index.html`; serve over https/localhost to "Install app / Add to Home Screen" |

## Sync setup (WebDAV, Jianguoyun example)

1. Sign up for Jianguoyun (free tier is enough), install its desktop client and sign in
2. In the client: Settings → Third-party app management → Add app password; name it anything (e.g. `TOTP`) and generate the app password (shown once — keep it to yourself, never send it to anyone)
3. In this app, fill in:
   - File URL: `https://dav.jianguoyun.com/dav/totp-backup.json`
   - Username: your Jianguoyun email
   - App password: the one just generated
   - Backup password: choose your own (encrypts the backup file; different from the app password)
4. On one device tap "Upload ↑", on the other "Download ↓"; accounts merge with de-duplication

Note: direct WebDAV from the web version may be blocked by browser CORS. If so, use "Export encrypted backup", put the file in a synced folder / cloud drive, and "Import backup" on the other device — same result. Desktop and extension builds have no CORS limit.

## Security notes

- Secrets stored on the device are not encrypted (localStorage for Web/PWA/Android, `chrome.storage.local` for the extension, `~/.totp-authenticator/accounts.json` for desktop). Do not use on public computers.
- Backup security depends on your backup password strength. If you lose the password, the backup cannot be recovered.
- Never paste recovery codes, app passwords, or TOTP secrets into chat; if you did, reset them at the service.
- The app sends no telemetry. Its only network requests are the WebDAV upload/download you trigger.

## Build from source

Desktop (Windows / macOS / Linux):

```bash
pip install -r desktop/requirements.txt pyinstaller
python desktop/totp_app.py --selftest   # RFC 6238 vector + backup round-trip + i18n key parity
pyinstaller --onefile --windowed --collect-all pynput desktop/totp_app.py
```

Android (Capacitor wrapping the web version):

```bash
cd android
mkdir -p www && cp ../web/index.html ../web/app.js ../web/icon-*.png www/
npm install && npx cap add android && npx cap sync android
cd android && ./gradlew assembleDebug
```

Web / PWA / extension: use the `web/` or `extension/` folder as-is, no build step.

Pushing a `v*` tag triggers GitHub Actions: desktop builds for all three OSes + Android APK + extension zip + web zip, published to Releases.

## License

[MIT](LICENSE)
