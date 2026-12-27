# TOTP 验证器

[中文](README.md) · [English](README.en.md) · [日本語](README.ja.md)

纯本地运行的 TOTP 双重验证码（2FA）应用。没有我们的服务器，密钥只存在你自己的设备上；同步靠你自己的网盘 / WebDAV 上的加密备份文件。界面支持中文 / English / 日本語，右上角（桌面版同位置）可实时切换。

## 功能

- 添加账号：粘贴 `otpauth://` 链接（扫码得到的那串），或手动填服务名 / 账号 / Base32 密钥
- 6 位验证码每 30 秒刷新，带倒计时条；点验证码复制
- 删除账号（带确认）
- 加密备份：密码经 PBKDF2-SHA256（21 万轮）派生密钥 + AES-GCM 加密，导出 / 导入，各平台格式完全互通
- WebDAV 同步：上传 / 下载同一份加密备份到你自己的 WebDAV
- 深色 / 浅色跟随系统（Web / PWA / 扩展 / Android）
- Android 桌面小部件：显示前 4 个账号验证码，每分钟自动刷新，点标题立即刷新，点某行复制该验证码（长按桌面 → 小部件 → TOTP 添加；先在 App 里添加账号，小部件会自动同步）
- 首次运行有新手引导，说明热键 / 托盘 / 小部件 / WebDAV 同步 / 加密备份
- 桌面版系统常驻：托盘图标（右键菜单：点账号复制验证码、打开、同步、设置、开机自启、退出），关窗口最小化到托盘
- 全局热键（默认 `Ctrl+Alt+T`，设置里可改）：鼠标旁弹出 320px 小巧速选窗（无边框、贴鼠标位置并自动避开屏幕边缘），数字键 1–9 或点击复制验证码，Esc 关闭
- 开机自启开关（Windows 注册表 / macOS LaunchAgent / Linux autostart），账号列表右键菜单（复制 / 删除）

## 平台与安装

| 平台 | 形式 | 安装 |
|---|---|---|
| Windows | `TOTP-Authenticator-windows.exe` | 在 [Releases](../../releases) 下载，双击运行，无需安装 |
| macOS | `TOTP-Authenticator-macos.zip` | 解压后打开 `.app`；首次被拦截时右键 → 打开 |
| Linux | `TOTP-Authenticator-linux` | 下载后 `chmod +x` 再运行（需图形界面） |
| Android | `TOTP-Authenticator-android.apk` | 下载 APK 安装（需允许「安装未知应用」） |
| Chrome / Edge | 浏览器扩展（Manifest V3） | 下载 `TOTP-Authenticator-extension.zip` 解压 → 扩展管理页开启「开发者模式」→「加载已解压的扩展程序」选该文件夹 |
| Firefox | 同一扩展包 | `about:debugging` →「此 Firefox」→「临时载入附加组件」选 `manifest.json`（临时载入，重启后需重载） |
| Web / PWA | 网页版 | 下载 `TOTP-Authenticator-web-pwa.zip` 解压，浏览器打开 `index.html` 即可；放到 https 或 localhost 后可「安装应用 / 添加到主屏幕」当 App 用 |

## 同步怎么设置（WebDAV，以坚果云为例）

1. 注册坚果云（免费版即可），装电脑客户端并登录
2. 客户端「设置 → 第三方应用管理 → 添加应用密码」，名字随便填（如 `TOTP`），生成应用密码（只显示一次，自己记好，不要发给任何人）
3. 在本应用填：
   - 文件地址：`https://dav.jianguoyun.com/dav/totp-backup.json`
   - 账号：你的坚果云邮箱
   - 应用密码：上一步生成的
   - 备份密码：自己设一个（加密备份文件用，和应用密码不是一回事）
4. 一台设备点「上传同步 ↑」，另一台点「下载同步 ↓」，账号自动合并去重

注意：网页版直连 WebDAV 可能被浏览器跨域（CORS）拦截；拦截时改用「导出加密备份」，把文件放进同步文件夹 / 网盘，另一台「导入备份」，效果一样。桌面版和扩展版无跨域限制。

## 安全说明

- 本机存储的密钥未加密（Web/PWA/Android 在 localStorage，扩展在 `chrome.storage.local`，桌面版在 `~/.totp-authenticator/accounts.json`）。别在公共电脑上用。
- 加密备份的安全性取决于你的备份密码强度；密码丢了备份找不回，请务必记住并另行保管。
- 恢复码、应用密码、TOTP 密钥都不要发到聊天里；发过就去对应服务重置。
- 本应用不联网上报任何数据；唯一的网络请求是你主动点的 WebDAV 上传 / 下载。

## 从源码构建

桌面版（Windows / macOS / Linux）：

```bash
pip install -r desktop/requirements.txt pyinstaller
python desktop/totp_app.py --selftest   # RFC 6238 向量 + 加密备份往返 + 三语键一致性
pyinstaller --onefile --windowed --collect-all pynput desktop/totp_app.py
```

Android（Capacitor 包装 Web 版）：

```bash
cd android
mkdir -p www && cp ../web/index.html ../web/app.js ../web/icon-*.png www/
npm install && npx cap add android && npx cap sync android
cd android && ./gradlew assembleDebug
```

Web / PWA / 扩展：直接用 `web/` 或 `extension/` 文件夹，无需构建。

推送 `v*` 标签会触发 GitHub Actions：三平台桌面版 + Android APK + 扩展 zip + Web zip 一起构建并发布到 Releases。

## 许可

[MIT](LICENSE)
