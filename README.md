# Miauth · 双重验证

[中文](README.md) · [English](README.en.md) · [日本語](README.ja.md)

**Miauth 是开源的双重验证（2FA / TOTP）验证器**，给 GitHub、Google 等账号生成每 30 秒刷新一次的 6 位双重验证码。纯本地运行：没有我们的服务器，密钥只存在你自己的设备上；同步靠你自己的网盘 / WebDAV 上的加密备份文件。界面支持中文 / English / 日本語，右上角可实时切换。

## 功能

- 添加账号：粘贴 `otpauth://` 链接（扫码得到的那串），或手动填服务名 / 账号 / Base32 密钥
- 搜索账号：顶部搜索框按服务名 / 账号过滤；账号可置顶（📌），置顶排最前
- 下一个验证码预览：每张卡小字显示下一周期码，最后 10 秒高亮，点码复制有「已复制」提示
- 主题：默认喵斯风（深紫 + 紫粉渐变 + 铃铛金），跟随系统深色/浅色自动适配；可切换简约风，选择会记住
- 6 位验证码每 30 秒刷新，带倒计时条；点验证码复制
- 删除账号（带确认）
- 加密备份：密码经 PBKDF2-SHA256（21 万轮）派生密钥 + AES-GCM 加密，导出 / 导入，各平台格式完全互通
- WebDAV 同步：上传 / 下载同一份加密备份到你自己的 WebDAV
- 深色 / 浅色跟随系统（Web / PWA / 扩展 / Android）
- Android 桌面小部件：显示前 4 个账号验证码，每分钟自动刷新，点标题立即刷新，点某行复制该验证码
- 首次运行有新手引导，说明热键 / 托盘 / 小部件 / WebDAV 同步 / 加密备份
- 桌面版系统常驻：托盘图标（右键菜单：点账号复制验证码、打开、同步、设置、开机自启、退出），关窗口最小化到托盘
- 全局热键（默认 `Ctrl+Alt+T`，设置里可改）：鼠标旁弹出 320px 小巧速选窗，数字键 1–9 或点击复制验证码，Esc 关闭
- 开机自启开关（Windows 注册表 / macOS LaunchAgent / Linux autostart），账号列表右键菜单（复制 / 删除）

## 怎么下载

去 GitHub Releases 下载最新版：**https://github.com/YZG754/miauth/releases**

打开页面后选最上面的最新版本（标着 Latest 的那个），在 Assets 里按你的平台选文件：

| 平台 | 下载这个文件 | 说明 |
|---|---|---|
| Windows | `Miauth-windows.exe` | 双击运行，无需安装 |
| Android | `Miauth-android.apk` | 手机安装包，带桌面小部件 |
| macOS | `Miauth-macos.zip` | 解压后打开 `.app` |
| Linux | `Miauth-linux` | 下载后 `chmod +x` 再运行（需图形界面） |
| Chrome / Edge 浏览器 | `Miauth-extension.zip` | 浏览器插件，解压后加载 |
| 网页版 / PWA | `Miauth-web-pwa.zip` | 解压打开 `index.html`，或部署到 HTTPS 装成 App |

不要下载 Source code 压缩包，那是源码，不是能直接用的程序。

## 怎么安装

### Windows

1. 下载 `Miauth-windows.exe`，双击运行（无需安装，第一次打开可能慢几秒）
2. 程序会常驻系统托盘（任务栏右下角小图标），关窗口只是最小化到托盘，不退出
3. 按 `Ctrl+Alt+T` 在鼠标旁弹出小窗选验证码；托盘图标右键可打开主界面、同步、设置、开关开机自启、退出

### Android

1. 下载 `Miauth-android.apk`，点开安装；系统拦住时允许「安装未知应用」
2. 打开 App 先添加账号
3. 加桌面小部件：长按桌面空白处 → 小部件 → 找到 Miauth/TOTP 拖到桌面，显示前 4 个账号，点一行复制验证码

### 浏览器插件（Chrome / Edge）

1. 下载 `Miauth-extension.zip` 并解压成文件夹
2. 浏览器打开 `chrome://extensions`（Edge 是 `edge://extensions`）
3. 打开「开发者模式」→「加载已解压的扩展程序」→ 选解压出的文件夹
4. 点浏览器工具栏的 Miauth 图标就能看验证码；Firefox 用 `about:debugging` →「此 Firefox」→「临时载入附加组件」选 `manifest.json`（临时载入，重启后需重载）

### 网页版 / PWA

下载 `Miauth-web-pwa.zip` 解压，浏览器打开 `index.html` 即可用；放到 HTTPS 网站或 localhost 后，可用浏览器「安装应用 / 添加到主屏幕」当 App 用。

### macOS / Linux

macOS 解压 `Miauth-macos.zip` 打开 `.app`，首次被拦截时右键 → 打开。Linux 下载 `Miauth-linux` 后执行 `chmod +x Miauth-linux` 再运行。

## 怎么用

### 添加账号

在 GitHub / Google 等网站开启双重验证时，网站会给一个二维码和一串密钥（二选一）：

- **粘贴链接**：把二维码解出的 `otpauth://totp/...` 整串粘进「添加账号」，自动识别服务名和账号
- **手动填**：服务名（如 GitHub）、账号（你的用户名/邮箱）、密钥（网站给的 Base32 密钥，空格可有可无）

添加后列表里出现该账号和 6 位验证码。密钥网站通常只显示一次，添加前先确认存好。

### 看验证码

- 6 位码每 30 秒自动刷新，倒计时条显示还剩几秒；快过期时等下一轮再填更稳
- 点验证码即可复制，粘到网站的双重验证输入框
- 桌面版按 `Ctrl+Alt+T` 弹出小窗，数字键 1–9 选第几个账号复制，Esc 关闭；也可以托盘右键直接点账号复制
- 删除账号点删除按钮，会先弹确认

### 加密备份（换手机/电脑时搬账号）

1. 在旧设备点「导出加密备份」，自己设一个备份密码，保存备份文件
2. 把文件传到新设备（网盘、数据线都行，文件本身已加密）
3. 新设备点「导入备份」，输入同一个备份密码，账号自动合并去重

备份密码忘了备份就找不回，务必记住。备份文件和密码不要放一起。

### WebDAV 同步（多设备自动同步，以坚果云为例）

1. 注册坚果云（免费版即可），装电脑客户端并登录
2. 客户端「设置 → 第三方应用管理 → 添加应用密码」，名字随便填（如 `Miauth`），生成应用密码（只显示一次，自己记好，**不要发给任何人**）
3. 在 Miauth 里填：
   - 文件地址：`https://dav.jianguoyun.com/dav/totp-backup.json`
   - 账号：你的坚果云邮箱
   - 应用密码：上一步生成的
   - 备份密码：自己设一个（加密备份文件用，和应用密码不是一回事）
4. 一台设备点「上传同步 ↑」，另一台点「下载同步 ↓」，账号自动合并去重

注意：网页版直连 WebDAV 可能被浏览器跨域（CORS）拦截；拦截时改用「导出加密备份」放进同步文件夹，另一台「导入备份」，效果一样。桌面版和扩展版无跨域限制。

### 验证码不对怎么办

先查时间：TOTP 靠设备时间算码，电脑/手机时间差几十秒码就会被拒。把系统时间设为自动同步（Windows 设置 → 时间和语言 → 立即同步），再重新看码。还不对再确认密钥有没有填错、是不是加错了账号。

## 安全说明

- 纯本地、无我们的服务器；唯一的网络请求是你主动点的 WebDAV 上传 / 下载，不上报任何数据
- 本机存储的密钥未加密（Web/PWA/Android 在 localStorage，扩展在 `chrome.storage.local`，桌面版在 `~/.totp-authenticator/accounts.json`），别在公共电脑上用
- 加密备份的安全性取决于备份密码强度；密码丢了备份找不回，请记住并另行保管
- 恢复码、应用密码、TOTP 密钥都自己保管，不要发到聊天里；发过就去对应服务重置

## 常见问题

- **下载哪个文件？** 看上面「怎么下载」表格，按平台选；别下 Source code。
- **Windows 双击没反应？** 先看托盘区有没有图标，它可能已常驻；按 `Ctrl+Alt+T` 试试小窗。
- **插件装不上？** 确认先解压 zip、开发者模式已开、选的是解压后的文件夹（里面有 `manifest.json`）。
- **码总是错？** 先同步系统时间（见上），再核对密钥。
- **换手机账号怎么搬？** 旧设备导出加密备份，新设备导入；或两边都开 WebDAV 同步。
- **备份密码忘了？** 找不回，只能在各网站重新绑定双重验证，所以密码务必记好。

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

Web / PWA / 扩展：直接用 `web/` 或 `extension/` 文件夹，无需构建。推送 `v*` 标签会触发 GitHub Actions：三平台桌面版 + Android APK + 扩展 zip + Web zip 一起构建并发布到 Releases。

## 更新日志

### v1.1.0

- 新增账号搜索、置顶排序、下一个验证码预览、复制「已复制」提示、账号数量与无匹配提示
- 全新喵斯风主题（默认）：深紫底、紫粉渐变、猫耳与铃铛金点缀，网页 / 插件 / 桌面配色统一
- 自动适配深色模式：喵斯风与简约风都跟随系统深浅；可手动切换简约风，选择存本地记住
- 备份兼容旧版：置顶状态随加密备份一起同步，旧备份导入不报错

### v1.0.1

- 改名 Miauth，标题明写双重验证，README 三语补全下载与使用说明

## 许可

[MIT](LICENSE)
