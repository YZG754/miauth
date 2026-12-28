#!/usr/bin/env python3
"""Miauth (desktop) - fully local, encrypted backup compatible with web/PWA/extension/Android.
Sync (no server of ours): encrypted backup file (PBKDF2-SHA256 210k + AES-GCM),
synced folder, or your own WebDAV (e.g. Jianguoyun). UI: zh/en/ja.
Local data: ~/.totp-authenticator/accounts.json (unencrypted; not for public computers).
"""
import base64, hashlib, hmac, json, os, struct, sys, time, urllib.request, base64 as b64mod
from pathlib import Path
from urllib.parse import urlparse, parse_qs, unquote

VERSION = "1.1.0"
DATA_DIR = Path.home() / ".totp-authenticator"
DATA_FILE = DATA_DIR / "accounts.json"

# ---------- TOTP core (RFC 6238) ----------
def b32decode(s: str) -> bytes:
    s = "".join(s.upper().split()).rstrip("=")
    s += "=" * (-len(s) % 8)
    return base64.b32decode(s)

def totp(secret_b32: str, at: float = None, digits: int = 6, period: int = 30) -> str:
    counter = int((time.time() if at is None else at) // period)
    digest = hmac.new(b32decode(secret_b32), struct.pack(">Q", counter), hashlib.sha1).digest()
    off = digest[19] & 15
    code = (struct.unpack(">I", digest[off:off + 4])[0] & 0x7FFFFFFF) % (10 ** digits)
    return str(code).zfill(digits)

def parse_otpauth(uri: str) -> dict:
    u = urlparse(uri.strip())
    if u.scheme != "otpauth":
        raise ValueError("not an otpauth link")
    label = unquote(u.path.lstrip("/"))
    iss, acc = (label.split(":", 1) + [""])[:2] if ":" in label else ("", label)
    q = parse_qs(u.query)
    secret = q.get("secret", [""])[0].replace(" ", "")
    b32decode(secret)  # validate
    return {"issuer": q.get("issuer", [iss or "Unnamed"])[0], "account": acc,
            "secret": secret, "digits": int(q.get("digits", [6])[0]),
            "period": int(q.get("period", [30])[0])}

def account_order(accounts: list) -> list:
    """Indices sorted pinned-first (stable); old data without 'pinned' counts as unpinned."""
    return sorted(range(len(accounts)), key=lambda i: not accounts[i].get("pinned"))

def next_totp(secret_b32: str, at: float = None, digits: int = 6, period: int = 30) -> str:
    return totp(secret_b32, (time.time() if at is None else at) + period, digits, period)

# ---------- Encrypted backup (same format as web version) ----------
def _key(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 210000, 32)

def encrypt_backup(accounts: list, password: str) -> str:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    salt, iv = os.urandom(16), os.urandom(12)
    ct = AESGCM(_key(password, salt)).encrypt(
        iv, json.dumps({"app": "totp-authenticator", "version": 1, "accounts": accounts}).encode(), None)
    return json.dumps({"app": "totp-authenticator", "version": 1,
                       "kdf": "PBKDF2-SHA256-210k", "cipher": "AES-GCM",
                       "salt": b64mod.b64encode(salt).decode(),
                       "iv": b64mod.b64encode(iv).decode(),
                       "data": b64mod.b64encode(ct).decode()}, indent=2)

def decrypt_backup(text: str, password: str) -> list:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    j = json.loads(text)
    if j.get("cipher") != "AES-GCM":
        raise ValueError("not an encrypted backup file")
    pt = AESGCM(_key(password, b64mod.b64decode(j["salt"]))).decrypt(
        b64mod.b64decode(j["iv"]), b64mod.b64decode(j["data"]), None)
    return json.loads(pt)["accounts"]

def load_accounts() -> list:
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except Exception:
        return []

def save_accounts(accounts: list):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(json.dumps(accounts, ensure_ascii=False, indent=2), encoding="utf-8")

# ---------- i18n ----------
STRINGS = {
 "zh": dict(searchPh="搜索服务名 / 账号…", pin="置顶", unpin="取消置顶", copied="已复制 {0}", nextCode="下一个 {0}", count="共 {0} 个账号", noMatch="没有匹配的账号", empty="还没有账号，粘贴 otpauth 链接或手动添加", themeMiaosi="喵斯风", themeSimple="简约风", guide="首次使用：粘贴 otpauth 链接添加账号，点验证码复制。\n· 全局热键 Ctrl+Alt+T：鼠标旁弹出速选窗，数字键复制（设置里可改）\n· 关窗口最小化到系统托盘，托盘右键可复制验证码/同步/退出\n· 记得导出加密备份并记住密码；同步可用自己的 WebDAV（坚果云等）", title="Miauth · 双重验证", sub="双重验证码（TOTP）· 纯本地运行 · 点验证码复制 · 本机数据未加密，务必做加密备份",
   addUri="粘贴链接添加", addManual="手动添加", delete="删除选中", export="导出加密备份", import_="导入备份",
   davUp="WebDAV 上传 ↑", davDown="WebDAV 下载 ↓", badKey="密钥错误", unnamed="未命名",
   pwTitle="备份密码", pwLabel="密码（至少 6 位）：", addTitle="添加账号", uriLabel="粘贴 otpauth:// 链接：",
   fail="添加失败", manualTitle="手动添加", issuer="服务名（如 GitHub）：", account="账号：", secret="密钥（Base32）：",
   delTitle="删除", delConfirm="删除 {0} {1}？", done="完成", exported="加密备份已导出，放进同步文件夹即可与手机同步",
   imported="导入 {0} 个账号", importFail="导入失败", pwWrong="（密码对吗？）", davTitle="WebDAV 同步",
   davUrl="文件地址（如 https://dav.jianguoyun.com/dav/totp-backup.json）：", davUser="账号：", davPass="应用密码：",
   upOk="已上传同步", synced="同步完成，新增 {0} 个", settings="设置", hotkey="全局热键（如 ctrl+alt+t）：", autostart="开机自启", openApp="打开", quit="退出", sync="同步", copyCode="复制验证码", quickPick="速选（数字键复制，Esc 关闭）", saved="设置已保存", hotkeyFail="热键注册失败（可能被占用或缺 pynput）", trayHint="已最小化到系统托盘", davFail="WebDAV 失败"),
 "en": dict(searchPh="Search service / account…", pin="Pin", unpin="Unpin", copied="Copied {0}", nextCode="Next {0}", count="{0} account(s)", noMatch="No matching accounts", empty="No accounts yet — paste an otpauth link or add manually", themeMiaosi="Miaosi", themeSimple="Simple", guide="First run: paste an otpauth link to add an account, click a code to copy.\n- Global hotkey Ctrl+Alt+T: quick-pick popup next to the cursor, number keys copy (configurable in Settings)\n- Closing minimizes to the system tray; tray right-click copies codes / syncs / quits\n- Export an encrypted backup and remember its password; sync via your own WebDAV", title="Miauth · Two-Factor Authentication", sub="2FA / TOTP codes · Fully local · click a code to copy · local data unencrypted, keep an encrypted backup",
   addUri="Add from link", addManual="Add manually", delete="Delete selected", export="Export encrypted backup", import_="Import backup",
   davUp="WebDAV upload ↑", davDown="WebDAV download ↓", badKey="Bad secret", unnamed="Unnamed",
   pwTitle="Backup password", pwLabel="Password (at least 6 characters):", addTitle="Add account", uriLabel="Paste otpauth:// link:",
   fail="Failed to add", manualTitle="Add manually", issuer="Service (e.g. GitHub):", account="Account:", secret="Secret (Base32):",
   delTitle="Delete", delConfirm="Delete {0} {1}?", done="Done", exported="Encrypted backup exported; put it in a synced folder to sync with your phone",
   imported="Imported {0} account(s)", importFail="Import failed", pwWrong=" (is the password correct?)", davTitle="WebDAV sync",
   davUrl="File URL (e.g. https://dav.jianguoyun.com/dav/totp-backup.json):", davUser="Username:", davPass="App password:",
   upOk="Uploaded", synced="Synced, {0} new account(s)", settings="Settings", hotkey="Global hotkey (e.g. ctrl+alt+t):", autostart="Start at login", openApp="Open", quit="Quit", sync="Sync", copyCode="Copy code", quickPick="Quick pick (number key copies, Esc closes)", saved="Settings saved", hotkeyFail="Hotkey registration failed (in use, or pynput missing)", trayHint="Minimized to system tray", davFail="WebDAV failed"),
 "ja": dict(searchPh="サービス名 / アカウントを検索…", pin="ピン留め", unpin="ピン解除", copied="コピーしました {0}", nextCode="次 {0}", count="{0} 件のアカウント", noMatch="一致するアカウントがありません", empty="アカウントがまだありません。otpauth リンクを貼るか手動で追加", themeMiaosi="ミャオス風", themeSimple="シンプル", guide="初回ガイド：otpauth リンクを貼ってアカウント追加、コードをクリックでコピー。\n・グローバルホットキー Ctrl+Alt+T：カーソル横にクイック選択、数字キーでコピー（設定で変更可）\n・閉じるとシステムトレイに最小化。トレイ右クリックでコピー/同期/終了\n・暗号化バックアップを書き出してパスワードを覚えてください。同期は自分の WebDAV で", title="Miauth · 二段階認証", sub="二段階認証コード（TOTP）· 完全ローカル動作 · コードをクリックでコピー · ローカルデータは未暗号化、暗号化バックアップを保管してください",
   addUri="リンクから追加", addManual="手動で追加", delete="選択を削除", export="暗号化バックアップを書き出し", import_="バックアップを読み込み",
   davUp="WebDAV アップロード ↑", davDown="WebDAV ダウンロード ↓", badKey="秘密鍵エラー", unnamed="無名",
   pwTitle="バックアップパスワード", pwLabel="パスワード（6文字以上）：", addTitle="アカウント追加", uriLabel="otpauth:// リンクを貼り付け：",
   fail="追加に失敗", manualTitle="手動で追加", issuer="サービス名（例：GitHub）：", account="アカウント：", secret="秘密鍵（Base32）：",
   delTitle="削除", delConfirm="{0} {1} を削除しますか？", done="完了", exported="暗号化バックアップを書き出しました。同期フォルダに入れるとスマホと同期できます",
   imported="{0} 件のアカウントを読み込みました", importFail="読み込みに失敗", pwWrong="（パスワードは正しいですか？）", davTitle="WebDAV 同期",
   davUrl="ファイルURL（例：https://dav.jianguoyun.com/dav/totp-backup.json）：", davUser="アカウント：", davPass="アプリパスワード：",
   upOk="アップロードしました", synced="同期完了、新規 {0} 件", settings="設定", hotkey="グローバルホットキー（例：ctrl+alt+t）：", autostart="ログイン時に起動", openApp="開く", quit="終了", sync="同期", copyCode="コードをコピー", quickPick="クイック選択（数字キーでコピー、Escで閉じる）", saved="設定を保存しました", hotkeyFail="ホットキー登録に失敗（使用中、または pynput 不足）", trayHint="システムトレイに最小化しました", davFail="WebDAV 失敗"),
}
SETTINGS_FILE = DATA_DIR / "settings.json"
def load_lang():
    try:
        lang = json.loads(SETTINGS_FILE.read_text(encoding="utf-8")).get("lang")
        if lang in STRINGS: return lang
    except Exception: pass
    import locale
    loc = (locale.getdefaultlocale()[0] or "").lower()
    return "ja" if loc.startswith("ja") else "zh" if loc.startswith("zh") else "en"


# ---------- System integration: settings / autostart / hotkey ----------
def load_settings() -> dict:
    try: return json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
    except Exception: return {}
def save_settings(d: dict):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    SETTINGS_FILE.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")

def _launch_command() -> str:
    if getattr(sys, "frozen", False): return f'"{sys.executable}"'
    return f'"{sys.executable}" "{Path(__file__).resolve()}"'

def set_autostart(enabled: bool):
    cmd = _launch_command()
    if sys.platform.startswith("win"):
        import winreg
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
        if enabled: winreg.SetValueEx(key, "Miauth", 0, winreg.REG_SZ, cmd)
        else:
            try: winreg.DeleteValue(key, "Miauth")
            except FileNotFoundError: pass
        winreg.CloseKey(key)
    elif sys.platform == "darwin":
        plist = Path.home() / "Library/LaunchAgents/club.slpd.totp.plist"
        if enabled:
            plist.parent.mkdir(parents=True, exist_ok=True)
            args = [sys.executable] + ([] if getattr(sys, "frozen", False) else [str(Path(__file__).resolve())])
            items = "".join(f"<string>{a}</string>" for a in args)
            plist.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
              '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
              f'<plist version="1.0"><dict><key>Label</key><string>club.slpd.totp</string>'
              f'<key>ProgramArguments</key><array>{items}</array>'
              '<key>RunAtLoad</key><true/></dict></plist>', encoding="utf-8")
        elif plist.exists(): plist.unlink()
    else:
        desktop = Path.home() / ".config/autostart/totp-authenticator.desktop"
        if enabled:
            desktop.parent.mkdir(parents=True, exist_ok=True)
            desktop.write_text(f"[Desktop Entry]\nType=Application\nName=Miauth\nExec={cmd}\nX-GNOME-Autostart-enabled=true\n", encoding="utf-8")
        elif desktop.exists(): desktop.unlink()

def _pynput_combo(hotkey: str) -> str:
    parts = [p.strip().lower() for p in hotkey.split("+") if p.strip()]
    mods = {"ctrl": "<ctrl>", "control": "<ctrl>", "alt": "<alt>", "shift": "<shift>",
            "cmd": "<cmd>", "win": "<cmd>", "super": "<cmd>"}
    return "+".join(mods.get(p, p if len(p) == 1 else f"<{p}>") for p in parts)

# ---------- GUI ----------
def main():
    from PySide6.QtCore import QTimer, Qt, QObject, Signal
    from PySide6.QtGui import QIcon, QPixmap, QPainter, QColor, QCursor, QAction, QKeySequence
    from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
        QLabel, QPushButton, QLineEdit, QListWidget, QListWidgetItem, QMessageBox,
        QFileDialog, QInputDialog, QProgressBar, QComboBox, QSystemTrayIcon, QMenu, QDialog, QCheckBox)

    app = QApplication(sys.argv)
    accounts = load_accounts()
    settings = load_settings()
    state = {"theme": settings.get("theme", "miaosi"), "lang": load_lang(), "hotkey": settings.get("hotkey", "ctrl+alt+t"), "autostart": bool(settings.get("autostart")), "quitting": False}
    t = lambda k: STRINGS[state["lang"]][k]

    win = QWidget(); win.resize(440, 660)
    lay = QVBoxLayout(win)
    top = QHBoxLayout()
    sub_label = QLabel(); sub_label.setWordWrap(True); top.addWidget(sub_label, 1)
    theme_box = QComboBox(); theme_box.addItems(["喵斯风", "简约风"])
    theme_box.setCurrentIndex(0 if state["theme"] == "miaosi" else 1)
    top.addWidget(theme_box)
    lang_box = QComboBox(); lang_box.addItems(["中文", "English", "日本語"])
    lang_box.setCurrentIndex(["zh", "en", "ja"].index(state["lang"]))
    top.addWidget(lang_box); lay.addLayout(top)
    bar = QProgressBar(); bar.setRange(0, 300); bar.setTextVisible(False); bar.setFixedHeight(5)
    lay.addWidget(bar)
    tools = QHBoxLayout()
    search_box = QLineEdit(); search_box.setClearButtonEnabled(True); search_box.textChanged.connect(lambda _=None: refresh()); tools.addWidget(search_box, 1)
    count_label = QLabel(); tools.addWidget(count_label); lay.addLayout(tools)
    lst = QListWidget(); lay.addWidget(lst, 1)
    status_label = QLabel(); lay.addWidget(status_label)
    buttons = {}

    def apply_theme():
        dark = True
        try:
            from PySide6.QtCore import Qt as _Qt
            dark = app.styleHints().colorScheme() != _Qt.ColorScheme.Light
        except Exception:
            pass
        if state["theme"] == "miaosi":
            bg, card, text, muted, line, acc, acc2, gold = (
                ("#17102a", "#221840", "#f1eaff", "#a794d6", "#3a2a63", "#a78bfa", "#f472b6", "#f0c24b") if dark
                else ("#f3efff", "#fffafd", "#2a1e4f", "#8a7bb8", "#e3d7ff", "#8b5cf6", "#ec4899", "#d4a017"))
        else:
            bg, card, text, muted, line, acc, acc2, gold = (
                ("#111318", "#1a1d23", "#eceef1", "#9aa1ab", "#2a2e36", "#d4a856", "#d4a856", "#d4a856") if dark
                else ("#f4f4f2", "#ffffff", "#1c1e22", "#7a7f87", "#e6e6e1", "#b98a3e", "#b98a3e", "#b98a3e"))
        win.setStyleSheet(
            f"QWidget{{background:{bg};color:{text}}}"
            f"QListWidget{{background:{card};border:1px solid {line};border-radius:14px;padding:4px}}"
            f"QListWidget::item{{padding:8px;border-radius:10px}}"
            f"QListWidget::item:selected{{background:{line}}}"
            f"QLineEdit,QComboBox{{background:{card};border:1px solid {line};border-radius:10px;padding:6px 10px;color:{text}}}"
            f"QPushButton{{background:{card};border:1px solid {line};border-radius:10px;padding:7px 10px;color:{text}}}"
            f"QPushButton:hover{{border-color:{acc2}}}"
            f"QProgressBar{{background:{line};border:none;border-radius:2px}}"
            f"QProgressBar::chunk{{background:qlineargradient(x1:0,x2:1,stop:0 {acc},stop:1 {acc2});border-radius:2px}}"
            f"QLabel{{color:{muted}}}")
        theme_box.setItemText(0, t("themeMiaosi")); theme_box.setItemText(1, t("themeSimple"))
    def on_theme(i):
        state["theme"] = "miaosi" if i == 0 else "simple"
        settings["theme"] = state["theme"]; save_settings(settings); apply_theme()
    theme_box.currentIndexChanged.connect(on_theme)
    try: app.styleHints().colorSchemeChanged.connect(lambda _=None: apply_theme())
    except Exception: pass

    def refresh():
        lst.clear()
        q = search_box.text().strip().lower()
        count_label.setText(t("count").format(len(accounts)) if accounts else "")
        shown = 0
        for idx in account_order(accounts):
            a = accounts[idx]
            if q and q not in f"{a.get('issuer','')} {a.get('account','')}".lower(): continue
            try:
                code = totp(a["secret"], digits=a.get("digits", 6), period=a.get("period", 30))
                nxt = next_totp(a["secret"], digits=a.get("digits", 6), period=a.get("period", 30))
            except Exception:
                code, nxt = t("badKey"), ""
            fmt = lambda c: f"{c[:3]} {c[3:]}" if len(c) == 6 else c
            pin_mark = "📌 " if a.get("pinned") else ""
            text = f"{pin_mark}{a.get('issuer') or t('unnamed')}  {a.get('account','')}\n{fmt(code)}"
            if nxt: text += f"   {t('nextCode').format(fmt(nxt))}"
            item = QListWidgetItem(text)
            item.setData(Qt.ItemDataRole.UserRole, code)
            item.setData(Qt.ItemDataRole.UserRole + 1, idx)
            lst.addItem(item); shown += 1
        if not shown:
            lst.addItem(t("empty") if not accounts else t("noMatch"))

    def retranslate():
        win.setWindowTitle(t("title")); app.setApplicationName(t("title"))
        sub_label.setText(t("sub")); search_box.setPlaceholderText(t("searchPh")); apply_theme()
        for key, btn in buttons.items(): btn.setText(t(key)); btn.setToolTip(t(key))
        refresh()

    def on_lang(i):
        state["lang"] = ["zh", "en", "ja"][i]
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        settings["lang"] = state["lang"]; save_settings(settings)
        retranslate()
    lang_box.currentIndexChanged.connect(on_lang)
    def copy_item(item):
        code = item.data(Qt.ItemDataRole.UserRole)
        if code:
            QApplication.clipboard().setText(code)
            status_label.setText(t("copied").format(code))
            QTimer.singleShot(1600, lambda: status_label.setText(""))
    lst.itemClicked.connect(copy_item)

    def ask_password(title=None):
        pw, ok = QInputDialog.getText(win, title or t("pwTitle"), t("pwLabel"), QLineEdit.EchoMode.Password)
        return pw if ok and len(pw) >= 6 else None

    def merge(imported):
        have = {(a.get("issuer"), a.get("account"), a.get("secret")): a for a in accounts}; n = 0
        for a in imported:
            ex = have.get((a.get("issuer"), a.get("account"), a.get("secret")))
            if ex is None:
                accounts.append(a); n += 1
            elif a.get("pinned") and not ex.get("pinned"):
                ex["pinned"] = True
        save_accounts(accounts); refresh(); return n

    def add_uri():
        uri, ok = QInputDialog.getText(win, t("addTitle"), t("uriLabel"))
        if not ok or not uri.strip(): return
        try: accounts.append(parse_otpauth(uri)); save_accounts(accounts); refresh()
        except Exception as e: QMessageBox.warning(win, t("fail"), str(e))

    def add_manual():
        iss, ok = QInputDialog.getText(win, t("manualTitle"), t("issuer"))
        if not ok: return
        acc, ok = QInputDialog.getText(win, t("manualTitle"), t("account"))
        if not ok: return
        secret, ok = QInputDialog.getText(win, t("manualTitle"), t("secret"))
        if not ok: return
        try:
            b32decode(secret)
            accounts.append({"issuer": iss or t("unnamed"), "account": acc,
                             "secret": secret.replace(" ", ""), "digits": 6, "period": 30})
            save_accounts(accounts); refresh()
        except Exception as e: QMessageBox.warning(win, t("fail"), str(e))

    def delete_selected():
        item = lst.currentItem()
        if item is None: return
        row = item.data(Qt.ItemDataRole.UserRole + 1)
        if row is None or row >= len(accounts): return
        a = accounts[row]
        if QMessageBox.question(win, t("delTitle"), t("delConfirm").format(a.get("issuer"), a.get("account"))) \
                == QMessageBox.StandardButton.Yes:
            accounts.pop(row); save_accounts(accounts); refresh()

    def export_enc():
        pw = ask_password(t("export"))
        if not pw: return
        path, _ = QFileDialog.getSaveFileName(win, t("export"),
            f"totp-backup-{time.strftime('%Y-%m-%d')}.json", "JSON (*.json)")
        if path:
            Path(path).write_text(encrypt_backup(accounts, pw), encoding="utf-8")
            QMessageBox.information(win, t("done"), t("exported"))

    def import_enc():
        path, _ = QFileDialog.getOpenFileName(win, t("import_"), "", "JSON (*.json)")
        if not path: return
        pw = ask_password(t("import_"))
        if not pw: return
        try:
            n = merge(decrypt_backup(Path(path).read_text(encoding="utf-8"), pw))
            QMessageBox.information(win, t("done"), t("imported").format(n))
        except Exception as e: QMessageBox.warning(win, t("importFail"), f"{e}{t('pwWrong')}")

    def dav(method):
        url, ok = QInputDialog.getText(win, t("davTitle"), t("davUrl"))
        if not ok or not url: return
        user, ok = QInputDialog.getText(win, t("davTitle"), t("davUser"))
        if not ok: return
        davpw, ok = QInputDialog.getText(win, t("davTitle"), t("davPass"), QLineEdit.EchoMode.Password)
        if not ok: return
        pw = ask_password()
        if not pw: return
        auth = b64mod.b64encode(f"{user}:{davpw}".encode()).decode()
        try:
            if method == "PUT":
                req = urllib.request.Request(url, method="PUT", data=encrypt_backup(accounts, pw).encode(),
                    headers={"Authorization": f"Basic {auth}", "Content-Type": "application/json"})
                urllib.request.urlopen(req, timeout=30)
                QMessageBox.information(win, t("done"), t("upOk"))
            else:
                req = urllib.request.Request(url, headers={"Authorization": f"Basic {auth}"})
                text = urllib.request.urlopen(req, timeout=30).read().decode()
                QMessageBox.information(win, t("done"), t("synced").format(merge(decrypt_backup(text, pw))))
        except Exception as e: QMessageBox.warning(win, t("davFail"), str(e))

    rows = [[("addUri", add_uri), ("addManual", add_manual), ("delete", delete_selected)],
            [("export", export_enc), ("import_", import_enc)],
            [("davUp", lambda: dav("PUT")), ("davDown", lambda: dav("GET"))]]
    for row in rows:
        h = QHBoxLayout()
        for key, fn in row:
            b = QPushButton(); b.clicked.connect(fn); buttons[key] = b; h.addWidget(b)
        lay.addLayout(h)

    # ---------- System tray / hotkey / quick-pick ----------
    def make_icon():
        pm = QPixmap(64, 64); pm.fill(Qt.GlobalColor.transparent)
        pr = QPainter(pm); pr.setRenderHint(QPainter.RenderHint.Antialiasing)
        pr.setBrush(QColor("#b98a3e")); pr.setPen(Qt.PenStyle.NoPen)
        pr.drawEllipse(4, 4, 56, 56)
        pr.setBrush(QColor("#ffffff")); pr.drawEllipse(24, 24, 16, 16)
        pr.end(); return QIcon(pm)
    app_icon = make_icon(); win.setWindowIcon(app_icon)
    app.setQuitOnLastWindowClosed(False)

    class Bridge(QObject):
        hotkey = Signal()
    bridge = Bridge()

    def code_of(a):
        try: return totp(a["secret"], digits=a.get("digits", 6), period=a.get("period", 30))
        except Exception: return t("badKey")

    popup = QDialog(None, Qt.WindowType.FramelessWindowHint | Qt.WindowType.Tool | Qt.WindowType.WindowStaysOnTopHint)
    popup.setFixedWidth(320)
    popup.setStyleSheet("QDialog{background:#1a1d23;border:1px solid #2a2e36;border-radius:12px}"
                        "QListWidget{background:transparent;border:none;color:#eceef1;font-size:14px}"
                        "QListWidget::item{padding:8px 10px;border-radius:8px}"
                        "QListWidget::item:selected{background:#2a2e36}"
                        "QLabel{color:#9aa1ab;font-size:11px;padding:8px 10px 2px}")
    pop_lay = QVBoxLayout(popup); pop_lay.setContentsMargins(6, 4, 6, 6); pop_lay.setSpacing(2)
    pop_title = QLabel(); pop_lay.addWidget(pop_title)
    pop_list = QListWidget(); pop_lay.addWidget(pop_list)

    def pop_copy(row):
        order = account_order(accounts)
        if 0 <= row < len(order):
            QApplication.clipboard().setText(code_of(accounts[order[row]])); popup.hide()

    def show_popup():
        pop_title.setText(t("quickPick")); pop_list.clear()
        for i, idx in enumerate(account_order(accounts)):
            a = accounts[idx]; code = code_of(a)
            shown = f"{code[:3]} {code[3:]}" if len(code) == 6 else code
            num = f"{i+1}. " if i < 9 else "   "
            pop_list.addItem(f"{num}{a.get('issuer') or t('unnamed')} {a.get('account','')}   {shown}")
        pop_list.setFixedHeight(min(max(len(accounts), 1), 8) * 38 + 6)
        popup.adjustSize()
        pos = QCursor.pos()
        screen = app.screenAt(pos) or app.primaryScreen()
        geo = screen.availableGeometry()
        x = min(max(pos.x() + 12, geo.left()), geo.right() - popup.width())
        y = min(max(pos.y() + 12, geo.top()), geo.bottom() - popup.height())
        popup.move(x, y); popup.show(); popup.raise_(); popup.activateWindow()
        pop_list.setFocus()
        if accounts: pop_list.setCurrentRow(0)
    pop_list.itemClicked.connect(lambda item: pop_copy(pop_list.row(item)))

    def popup_key(event):
        k = event.key()
        if k == Qt.Key.Key_Escape: popup.hide()
        elif Qt.Key.Key_1 <= k <= Qt.Key.Key_9: pop_copy(k - Qt.Key.Key_1)
        elif k in (Qt.Key.Key_Return, Qt.Key.Key_Enter): pop_copy(pop_list.currentRow())
        else: QListWidget.keyPressEvent(pop_list, event)
    pop_list.keyPressEvent = popup_key
    popup.keyPressEvent = popup_key
    bridge.hotkey.connect(show_popup)

    hotkey_listener = [None]
    def register_hotkey():
        if hotkey_listener[0] is not None:
            try: hotkey_listener[0].stop()
            except Exception: pass
            hotkey_listener[0] = None
        combo = _pynput_combo(state["hotkey"])
        if not combo: return True
        try:
            from pynput import keyboard as kb
            listener = kb.GlobalHotKeys({combo: lambda: bridge.hotkey.emit()})
            listener.start(); hotkey_listener[0] = listener; return True
        except Exception:
            return False

    tray = QSystemTrayIcon(app_icon, win) if QSystemTrayIcon.isSystemTrayAvailable() else None
    def show_main():
        win.show(); win.raise_(); win.activateWindow()
    def quit_app():
        state["quitting"] = True; app.quit()
    def rebuild_tray():
        if tray is None: return
        menu = QMenu()
        for idx in account_order(accounts):
            a = accounts[idx]
            act = QAction(f"{a.get('issuer') or t('unnamed')} {a.get('account','')}  {code_of(a)}", menu)
            act.triggered.connect(lambda _=False, acc=a: QApplication.clipboard().setText(code_of(acc)))
            menu.addAction(act)
        if accounts: menu.addSeparator()
        act = QAction(t("openApp"), menu); act.triggered.connect(show_main); menu.addAction(act)
        sync_menu = menu.addMenu(t("sync"))
        for key, fn in [("davUp", lambda: dav("PUT")), ("davDown", lambda: dav("GET"))]:
            act = QAction(t(key), sync_menu); act.triggered.connect(fn); sync_menu.addAction(act)
        act = QAction(t("settings"), menu); act.triggered.connect(open_settings); menu.addAction(act)
        act = QAction(t("autostart"), menu); act.setCheckable(True); act.setChecked(state["autostart"])
        act.triggered.connect(lambda checked: apply_autostart(checked)); menu.addAction(act)
        menu.addSeparator()
        act = QAction(t("quit"), menu); act.triggered.connect(quit_app); menu.addAction(act)
        tray.setContextMenu(menu); tray.setToolTip(t("title"))
    if tray is not None:
        tray.activated.connect(lambda reason: show_main() if reason == QSystemTrayIcon.ActivationReason.Trigger else None)
        tray.show()

    def apply_autostart(enabled):
        try: set_autostart(enabled)
        except Exception as e: QMessageBox.warning(win, t("settings"), str(e)); return
        state["autostart"] = enabled; settings["autostart"] = enabled; save_settings(settings); rebuild_tray()

    def open_settings():
        dlg = QDialog(win); dlg.setWindowTitle(t("settings")); dlg.setFixedWidth(340)
        dl = QVBoxLayout(dlg)
        dl.addWidget(QLabel(t("hotkey")))
        hk = QLineEdit(state["hotkey"]); dl.addWidget(hk)
        auto = QCheckBox(t("autostart")); auto.setChecked(state["autostart"]); dl.addWidget(auto)
        row = QHBoxLayout(); ok_btn = QPushButton("OK"); cancel_btn = QPushButton("Cancel")
        row.addWidget(ok_btn); row.addWidget(cancel_btn); dl.addLayout(row)
        cancel_btn.clicked.connect(dlg.reject)
        def on_ok():
            state["hotkey"] = hk.text().strip().lower()
            settings["hotkey"] = state["hotkey"]; save_settings(settings)
            if not register_hotkey(): QMessageBox.warning(dlg, t("settings"), t("hotkeyFail"))
            if auto.isChecked() != state["autostart"]: apply_autostart(auto.isChecked())
            dlg.accept()
        ok_btn.clicked.connect(on_ok); dlg.exec()

    settings_btn = QPushButton(); settings_btn.clicked.connect(open_settings); buttons["settings"] = settings_btn
    lay.addWidget(settings_btn)

    # right-click context menu on account list
    lst.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
    def list_menu(pos):
        item = lst.itemAt(pos)
        if item is None: return
        lst.setCurrentItem(item)
        menu = QMenu(win)
        act = QAction(t("copyCode"), menu)
        act.triggered.connect(lambda: copy_item(item))
        menu.addAction(act)
        idx = item.data(Qt.ItemDataRole.UserRole + 1)
        if idx is not None and idx < len(accounts):
            act = QAction(t("unpin") if accounts[idx].get("pinned") else t("pin"), menu)
            def toggle_pin(_=False, i=idx):
                accounts[i]["pinned"] = not accounts[i].get("pinned")
                save_accounts(accounts); refresh()
            act.triggered.connect(toggle_pin); menu.addAction(act)
        act = QAction(t("delete"), menu); act.triggered.connect(delete_selected); menu.addAction(act)
        menu.exec(lst.mapToGlobal(pos))
    lst.customContextMenuRequested.connect(list_menu)

    def close_event(event):
        if tray is not None and not state["quitting"]:
            event.ignore(); win.hide(); tray.showMessage(t("title"), t("trayHint"))
        else: event.accept()
    win.closeEvent = close_event

    _orig_refresh = refresh
    def refresh_and_tray():
        _orig_refresh(); rebuild_tray()
    refresh = refresh_and_tray
    register_hotkey()

    last_step = [-1]
    def tick():
        now = time.time(); bar.setValue(int((30 - now % 30) * 10)); step = int(now // 30)
        if step != last_step[0]: last_step[0] = step; refresh()
    timer = QTimer(win); timer.timeout.connect(tick); timer.start(250)
    retranslate(); tick(); win.show()
    if not settings.get("guide_seen"):
        QMessageBox.information(win, t("title"), t("guide"))
        settings["guide_seen"] = True; save_settings(settings)
    sys.exit(app.exec())

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        assert totp("GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ", at=59) == "287082", "RFC vector failed"
        blob = encrypt_backup([{"issuer": "GitHub", "account": "YZG754", "secret": "JBSWY3DPEHPK3PXP"}], "test-password")
        assert decrypt_backup(blob, "test-password")[0]["account"] == "YZG754"
        assert set(STRINGS["zh"]) == set(STRINGS["en"]) == set(STRINGS["ja"]), "i18n keys mismatch"
        # v1.1.0: pinned-first stable order, old data without pinned, next-code, pinned backup round-trip
        accs = [{"issuer": "A"}, {"issuer": "B", "pinned": True}, {"issuer": "C"}, {"issuer": "D", "pinned": True}]
        assert account_order(accs) == [1, 3, 0, 2], account_order(accs)
        assert next_totp("GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ", at=59) == totp("GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ", at=89)
        blob2 = encrypt_backup([{"issuer": "GitHub", "account": "x", "secret": "JBSWY3DPEHPK3PXP", "pinned": True}], "test-password")
        assert decrypt_backup(blob2, "test-password")[0]["pinned"] is True
        old = decrypt_backup(encrypt_backup([{"issuer": "Old", "account": "y", "secret": "JBSWY3DPEHPK3PXP"}], "test-password"), "test-password")
        assert not old[0].get("pinned")
        print(f"selftest OK v{VERSION}: RFC6238 t=59 -> 287082; AES-GCM round-trip; i18n zh/en/ja keys match; pinned order; next code; old backup compat")
    else:
        main()
