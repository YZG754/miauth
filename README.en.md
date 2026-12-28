# Miauth — Two-Factor Authentication (2FA / TOTP)

[中文](README.md) · [English](README.en.md) · [日本語](README.ja.md)

**Miauth is an open-source two-factor authentication (2FA / TOTP) authenticator** that generates the 6-digit codes (refreshing every 30 seconds) for accounts like GitHub and Google. Fully local: there is no server of ours, secrets stay on your own devices, and sync happens through an encrypted backup file on your own cloud drive / WebDAV. UI in Chinese / English / Japanese, switchable live from the top-right selector.

## Features

- Add accounts by pasting an `otpauth://` link (from a QR code) or entering service / account / Base32 secret manually
- Search accounts by service / account; pin accounts (📌) to keep them first
- Next-code preview under each code (highlighted in the last 10 s); copying shows a "Copied" toast
- Themes: Miaosi style by default (deep purple + purple-pink gradient + bell gold), follows system dark/light; switchable to Simple, choice remembered
- 6-digit codes refresh every 30 seconds with a countdown bar; click a code to copy
- Delete accounts (with confirmation)
- Encrypted backup: password → PBKDF2-SHA256 (210k iterations) → AES-GCM; export/import, fully compatible across all platforms
- WebDAV sync: upload/download the same encrypted backup to your own WebDAV
- Dark/light follows the system (Web / PWA / extension / Android)
- Android home-screen widget: first 4 accounts, refreshes every minute, tap title to refresh now, tap a row to copy
- First-run guide explaining the hotkey, tray, widget, WebDAV sync, and encrypted backup
- Desktop: tray icon (right-click: copy a code, Open, Sync, Settings, Start at login, Quit); closing minimizes to tray
- Global hotkey (default `Ctrl+Alt+T`, configurable): compact 320px popup next to the mouse cursor; number keys 1–9 or click to copy, Esc closes
- Start-at-login toggle (Windows registry / macOS LaunchAgent / Linux autostart), right-click menu on the account list

## Download

Get the latest release from GitHub Releases: **https://github.com/YZG754/miauth/releases**

Open the newest release (marked Latest) and pick the file for your platform under Assets:

| Platform | Download this file | Notes |
|---|---|---|
| Windows | `Miauth-windows.exe` | Double-click to run, no installer |
| Android | `Miauth-android.apk` | Phone app with home-screen widget |
| macOS | `Miauth-macos.zip` | Unzip and open the `.app` |
| Linux | `Miauth-linux` | `chmod +x` then run (GUI required) |
| Chrome / Edge | `Miauth-extension.zip` | Browser extension, unzip then load |
| Web / PWA | `Miauth-web-pwa.zip` | Unzip and open `index.html`, or deploy over HTTPS as an app |

Do not download the "Source code" archives — that is source, not a ready-to-run program.

## Install

### Windows

1. Download `Miauth-windows.exe` and double-click (no install; first launch may take a few seconds)
2. It lives in the system tray (bottom-right); closing the window only minimizes to tray
3. Press `Ctrl+Alt+T` for the popup next to your cursor; right-click the tray icon for Open / Sync / Settings / Start at login / Quit

### Android

1. Download `Miauth-android.apk` and install it; allow "install unknown apps" if prompted
2. Open the app and add your accounts first
3. Add the widget: long-press home screen → Widgets → drag Miauth/TOTP onto the screen; tap a row to copy its code

### Browser extension (Chrome / Edge)

1. Download `Miauth-extension.zip` and unzip it into a folder
2. Open `chrome://extensions` (Edge: `edge://extensions`)
3. Enable Developer mode → "Load unpacked" → pick the unzipped folder
4. Click the Miauth toolbar icon to see codes. Firefox: `about:debugging` → "This Firefox" → "Load Temporary Add-on", pick `manifest.json` (temporary; reload after restart)

### Web / PWA

Unzip `Miauth-web-pwa.zip` and open `index.html`. Serve it over HTTPS or localhost to use "Install app / Add to Home Screen".

### macOS / Linux

macOS: unzip `Miauth-macos.zip`, open the `.app`; if blocked, right-click → Open. Linux: `chmod +x Miauth-linux` then run it.

## How to use

### Add an account

When you enable two-factor authentication on GitHub/Google, the site shows a QR code and a secret key:

- **Paste link**: paste the whole `otpauth://totp/...` string decoded from the QR code; service and account are detected automatically
- **Manual**: service name (e.g. GitHub), account (username/email), secret (the Base32 key from the site; spaces optional)

The account then appears with its 6-digit code. Sites usually show the secret only once — make sure it is saved.

### View codes

- Codes refresh every 30 seconds; the countdown bar shows time left. If a code is about to expire, wait for the next one
- Click a code to copy it, then paste into the site's 2FA prompt
- Desktop: `Ctrl+Alt+T` opens the popup, number keys 1–9 copy that account's code, Esc closes; or right-click the tray icon and click an account
- Delete asks for confirmation first

### Encrypted backup (move accounts to a new device)

1. On the old device, "Export encrypted backup" and set a backup password; save the file
2. Move the file to the new device (cloud drive, cable — the file itself is encrypted)
3. On the new device, "Import backup" with the same password; accounts merge with de-duplication

If you forget the backup password the backup cannot be recovered. Keep the file and password apart.

### WebDAV sync (multi-device, Jianguoyun example)

1. Sign up for Jianguoyun (free tier is enough), install its desktop client and sign in
2. In the client: Settings → Third-party app management → Add app password; name it anything (e.g. `Miauth`) and generate the app password (shown once — **never send it to anyone**)
3. In Miauth, fill in:
   - File URL: `https://dav.jianguoyun.com/dav/totp-backup.json`
   - Username: your Jianguoyun email
   - App password: the one just generated
   - Backup password: choose your own (encrypts the backup file; different from the app password)
4. On one device tap "Upload ↑", on the other "Download ↓"; accounts merge with de-duplication

Note: direct WebDAV from the web version may be blocked by browser CORS. If so, export the encrypted backup into a synced folder and import it on the other device — same result. Desktop and extension builds have no CORS limit.

### Codes being rejected?

Check your clock first: TOTP codes are computed from device time, so a clock off by tens of seconds gets rejected. Set system time to automatic sync (Windows: Settings → Time & language → Sync now), then check the code again. Still wrong? Verify the secret and that you added the right account.

## Security notes

- Fully local, no server of ours; the only network requests are the WebDAV upload/download you trigger. No telemetry
- Secrets stored on the device are not encrypted (localStorage for Web/PWA/Android, `chrome.storage.local` for the extension, `~/.totp-authenticator/accounts.json` for desktop). Do not use on public computers
- Backup security depends on your backup password strength; a lost password means an unrecoverable backup
- Keep recovery codes, app passwords, and TOTP secrets to yourself; never paste them into chat. If you did, reset them at the service

## FAQ

- **Which file do I download?** See the table above for your platform; skip "Source code".
- **Windows: double-click does nothing?** Check the tray — it may already be running. Try `Ctrl+Alt+T`.
- **Extension won't load?** Unzip first, enable Developer mode, and pick the unzipped folder containing `manifest.json`.
- **Codes always wrong?** Sync your system clock first, then re-check the secret.
- **New phone — how do I move accounts?** Export encrypted backup on the old device, import on the new one; or enable WebDAV sync on both.
- **Forgot the backup password?** It cannot be recovered; you would re-bind 2FA on each site. Keep it safe.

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

Web / PWA / extension: use the `web/` or `extension/` folder as-is, no build step. Pushing a `v*` tag triggers GitHub Actions: desktop builds for all three OSes + Android APK + extension zip + web zip, published to Releases.

## Changelog

### v1.1.0

- Account search, pinned-first sorting, next-code preview, "Copied" feedback, account count and no-match hint
- New Miaosi theme (default): deep purple, purple-pink gradient, cat-ear and bell-gold accents, unified across web / extension / desktop
- Automatic dark mode: both Miaosi and Simple follow the system; switch manually to Simple, choice stored locally
- Backup compatibility: pinned state syncs inside the encrypted backup; old backups still import

### v1.0.1

- Renamed to Miauth, title states two-factor authentication, trilingual README with full download/usage guide

## License

[MIT](LICENSE)
