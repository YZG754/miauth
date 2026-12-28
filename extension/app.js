"use strict";
const STRINGS={
zh:{guide:"👋 首次使用：粘贴 otpauth 链接添加账号，点验证码复制。记得导出加密备份并记住密码；同步可用自己的 WebDAV（坚果云等）。桌面版支持托盘常驻和全局热键 Ctrl+Alt+T 速选，Android 版有桌面小部件。",guideOk:"知道了",title:"Miauth · 双重验证",sub:"双重验证码（TOTP）· 纯本地运行 · 密钥只存在这台设备 · 点验证码复制",add:"添加账号",uriLabel:"粘贴 otpauth:// 链接（扫码得到的那串）",addUri:"从链接添加",manualLabel:"或手动填：服务名 / 账号 / 密钥（Base32）",issuer:"服务名，如 GitHub",account:"账号，如 YZG754",secret:"密钥，如 JBSWY3DPEHPK3PXP",addManual:"手动添加",backup:"加密备份与同步",pwLabel:"备份密码（导出加密 / 导入解密 / WebDAV 同步共用）",pwPh:"设一个只有你知道的密码",exportEnc:"导出加密备份",importBtn:"导入备份",davLabel:"WebDAV 文件地址（可选，如坚果云）",davUser:"WebDAV 账号",davPass:"WebDAV 应用密码",davUp:"上传同步 ↑",davDown:"下载同步 ↓",warn:"同步原理：没有我们的服务器。备份文件用你的密码 AES-GCM 加密，放到你自己的网盘 / WebDAV / 同步文件夹，另一台设备导入即可；WebDAV 直连可能被浏览器跨域拦截，拦截时用导出文件手动传。⚠️ 本机存储的密钥未加密，别在公共电脑上用；务必导出加密备份并记住密码，丢了找不回。",empty:"还没有账号<br>在下面粘贴 otpauth 链接或手动添加",unnamed:"未命名",badKey:"密钥错误",copied:"已复制 ",del:"删除",delConfirm:"删除 {0} {1}？删了无法恢复（除非有备份）",added:"已添加 ",addFail:"添加失败：",notOtp:"不是 otpauth 链接",badChar:"密钥含非法字符: ",emptyKey:"密钥为空",notBackup:"不是加密备份文件",needPw:"先填备份密码（至少 6 位）",exported:"加密备份已导出",imported:"导入 {0} 个账号",importFail:"导入失败：",pwWrong:"（密码对吗？）",noAccounts:"文件里没有账号",upOk:"已上传同步",upFail:"上传失败 HTTP ",davUpFail:"WebDAV 上传失败（多半是浏览器跨域拦截）：改用导出加密备份手动传到网盘，一样能同步",davDownOk:"同步完成，新增 {0} 个",davDownFail:"WebDAV 下载失败：",corsHint:"（跨域拦截时改用导出文件手动同步）",searchPh:"搜索服务名 / 账号…",pin:"置顶",unpin:"取消置顶",nextCode:"下一个 {0}",count:"共 {0} 个账号",noMatch:"没有匹配的账号，换个关键词试试",themeMiaosi:"喵斯风",themeSimple:"简约风"},
en:{guide:"👋 First run: paste an otpauth link to add an account, tap a code to copy. Export an encrypted backup and remember its password; sync via your own WebDAV. Desktop has tray + Ctrl+Alt+T quick-pick hotkey; Android has a home-screen widget.",guideOk:"Got it",title:"Miauth · Two-Factor Authentication",sub:"2FA / TOTP codes · Fully local · secrets stay on this device · tap a code to copy",add:"Add account",uriLabel:"Paste an otpauth:// link (from a QR code)",addUri:"Add from link",manualLabel:"Or enter manually: service / account / secret (Base32)",issuer:"Service, e.g. GitHub",account:"Account, e.g. YZG754",secret:"Secret, e.g. JBSWY3DPEHPK3PXP",addManual:"Add manually",backup:"Encrypted backup & sync",pwLabel:"Backup password (export / import / WebDAV)",pwPh:"A password only you know",exportEnc:"Export encrypted backup",importBtn:"Import backup",davLabel:"WebDAV file URL (optional, e.g. Jianguoyun)",davUser:"WebDAV username",davPass:"WebDAV app password",davUp:"Upload ↑",davDown:"Download ↓",warn:"How sync works: there is no server of ours. The backup is AES-GCM encrypted with your password; put it in your own cloud drive / WebDAV / synced folder and import it on another device. Direct WebDAV may be blocked by browser CORS — then transfer the exported file manually. ⚠️ Secrets stored on this device are not encrypted; do not use on public computers. Always keep an encrypted backup and remember the password — it cannot be recovered.",empty:"No accounts yet<br>Paste an otpauth link or add one manually below",unnamed:"Unnamed",badKey:"Bad secret",copied:"Copied ",del:"Delete",delConfirm:"Delete {0} {1}? This cannot be undone (unless you have a backup)",added:"Added ",addFail:"Failed to add: ",notOtp:"Not an otpauth link",badChar:"Secret contains invalid character: ",emptyKey:"Secret is empty",notBackup:"Not an encrypted backup file",needPw:"Enter a backup password first (at least 6 characters)",exported:"Encrypted backup exported",imported:"Imported {0} account(s)",importFail:"Import failed: ",pwWrong:" (is the password correct?)",noAccounts:"No accounts in file",upOk:"Uploaded",upFail:"Upload failed HTTP ",davUpFail:"WebDAV upload failed (likely browser CORS): export the encrypted backup and transfer it manually instead",davDownOk:"Synced, {0} new account(s)",davDownFail:"WebDAV download failed: ",corsHint:" (if CORS-blocked, sync via exported file)",searchPh:"Search service / account…",pin:"Pin",unpin:"Unpin",nextCode:"Next {0}",count:"{0} account(s)",noMatch:"No matching accounts — try another keyword",themeMiaosi:"Miaosi",themeSimple:"Simple"},
ja:{guide:"👋 初回ガイド：otpauth リンクを貼ってアカウント追加、コードをタップでコピー。暗号化バックアップを書き出してパスワードを覚えてください。同期は自分の WebDAV で。デスクトップ版はトレイ常駐と Ctrl+Alt+T クイック選択、Android 版はホーム画面ウィジェット対応。",guideOk:"了解",title:"Miauth · 二段階認証",sub:"二段階認証コード（TOTP）· 完全ローカル動作 · 秘密鍵はこの端末のみ · コードをタップでコピー",add:"アカウント追加",uriLabel:"otpauth:// リンクを貼り付け（QRコードの文字列）",addUri:"リンクから追加",manualLabel:"または手動入力：サービス名 / アカウント / 秘密鍵（Base32）",issuer:"サービス名（例：GitHub）",account:"アカウント（例：YZG754）",secret:"秘密鍵（例：JBSWY3DPEHPK3PXP）",addManual:"手動で追加",backup:"暗号化バックアップと同期",pwLabel:"バックアップパスワード（書き出し / 読み込み / WebDAV 共通）",pwPh:"自分だけが知るパスワード",exportEnc:"暗号化バックアップを書き出し",importBtn:"バックアップを読み込み",davLabel:"WebDAV ファイルURL（任意、例：堅果雲）",davUser:"WebDAV アカウント",davPass:"WebDAV アプリパスワード",davUp:"アップロード ↑",davDown:"ダウンロード ↓",warn:"同期の仕組み：当方のサーバーはありません。バックアップはあなたのパスワードで AES-GCM 暗号化され、自分のクラウド / WebDAV / 同期フォルダに置いて別端末で読み込みます。WebDAV 直接接続はブラウザの CORS で遮断される場合があり、その場合は書き出したファイルを手動で転送してください。⚠️ この端末に保存された秘密鍵は暗号化されていません。公共のパソコンでは使わないでください。暗号化バックアップを必ず保管し、パスワードを忘れないでください（復旧できません）。",empty:"アカウントがまだありません<br>下に otpauth リンクを貼るか手動で追加してください",unnamed:"無名",badKey:"秘密鍵エラー",copied:"コピーしました ",del:"削除",delConfirm:"{0} {1} を削除しますか？元に戻せません（バックアップがある場合を除く）",added:"追加しました ",addFail:"追加に失敗：",notOtp:"otpauth リンクではありません",badChar:"秘密鍵に不正な文字：",emptyKey:"秘密鍵が空です",notBackup:"暗号化バックアップファイルではありません",needPw:"先にバックアップパスワードを入力してください（6文字以上）",exported:"暗号化バックアップを書き出しました",imported:"{0} 件のアカウントを読み込みました",importFail:"読み込みに失敗：",pwWrong:"（パスワードは正しいですか？）",noAccounts:"ファイルにアカウントがありません",upOk:"アップロードしました",upFail:"アップロード失敗 HTTP ",davUpFail:"WebDAV アップロード失敗（おそらくブラウザの CORS 遮断）：暗号化バックアップを書き出して手動で転送してください",davDownOk:"同期完了、新規 {0} 件",davDownFail:"WebDAV ダウンロード失敗：",corsHint:"（CORS 遮断時は書き出しファイルで同期）",searchPh:"サービス名 / アカウントを検索…",pin:"ピン留め",unpin:"ピン解除",nextCode:"次 {0}",count:"{0} 件のアカウント",noMatch:"一致するアカウントがありません。別のキーワードを試してください",themeMiaosi:"ミャオス風",themeSimple:"シンプル"}};
let lang=localStorage.getItem("totp-lang")||((navigator.language||"zh").startsWith("ja")?"ja":(navigator.language||"zh").startsWith("zh")?"zh":"en");
const t=k=>STRINGS[lang][k]||STRINGS.zh[k]||k;
const fmt=(s,...a)=>s.replace(/\{(\d)\}/g,(_,i)=>a[i]);
const LS="totp-accounts-v1",LSDAV="totp-webdav-v1";
const isExt=typeof chrome!=="undefined"&&chrome.storage&&chrome.storage.local;
const store={
  async get(k){if(isExt){const o=await chrome.storage.local.get(k);return o[k]}try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},
  async set(k,v){if(isExt)return chrome.storage.local.set({[k]:v});localStorage.setItem(k,JSON.stringify(v))}
};
let accounts=[],query="";
let theme=localStorage.getItem("totp-theme")||"miaosi";
function applyTheme(){document.documentElement.dataset.theme=theme;const sel=$("themeSel");if(sel)sel.value=theme}
const sortedIdx=()=>accounts.map((a,i)=>i).sort((x,y)=>(accounts[y].pinned?1:0)-(accounts[x].pinned?1:0));
const save=()=>{store.set(LS,accounts);
  try{const pl=window.Capacitor&&window.Capacitor.Plugins&&window.Capacitor.Plugins.TotpWidget;
    if(pl)pl.setAccounts({json:JSON.stringify(accounts)})}catch(e){}};
const $=id=>document.getElementById(id);
function toast(m){const el=$("toast");el.textContent=m;el.classList.add("show");setTimeout(()=>el.classList.remove("show"),1600)}
function applyLang(){
  document.documentElement.lang={zh:"zh-CN",en:"en",ja:"ja"}[lang];
  document.title=t("title");
  document.querySelectorAll("[data-i18n]").forEach(el=>el.textContent=t(el.dataset.i18n));
  document.querySelectorAll("[data-i18n-html]").forEach(el=>el.innerHTML=t(el.dataset.i18nHtml));
  document.querySelectorAll("[data-i18n-ph]").forEach(el=>el.placeholder=t(el.dataset.i18nPh));
  $("langSel").value=lang;document.querySelectorAll("#themeSel option").forEach(o=>o.textContent=t(o.value==="miaosi"?"themeMiaosi":"themeSimple"));applyTheme();render();
}
function b32decode(s){
  s=s.toUpperCase().replace(/[\s=-]+/g,"");
  const alpha="ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";let bits=0,val=0,out=[];
  for(const c of s){const i=alpha.indexOf(c);if(i<0)throw new Error(t("badChar")+c);
    val=(val<<5)|i;bits+=5;if(bits>=8){out.push((val>>>(bits-8))&255);bits-=8}}
  if(!out.length)throw new Error(t("emptyKey"));return new Uint8Array(out);
}
async function totp(secretB32,timeMs,digits,period){
  digits=digits||6;period=period||30;
  const key=await crypto.subtle.importKey("raw",b32decode(secretB32),{name:"HMAC",hash:"SHA-1"},false,["sign"]);
  const counter=Math.floor(timeMs/1000/period);
  const buf=new ArrayBuffer(8);new DataView(buf).setBigUint64(0,BigInt(counter));
  const sig=new Uint8Array(await crypto.subtle.sign("HMAC",key,buf));
  const off=sig[19]&15;
  const code=((sig[off]&127)<<24|(sig[off+1]&255)<<16|(sig[off+2]&255)<<8|(sig[off+3]&255))%(10**digits);
  return String(code).padStart(digits,"0");
}
window.__totp=totp;
async function render(){
  const list=$("list");if(!list)return;list.innerHTML="";
  const cnt=$("count");if(cnt)cnt.textContent=accounts.length?fmt(t("count"),accounts.length):"";
  if(!accounts.length){list.innerHTML='<div class="empty">'+t("empty")+"</div>";return}
  const q=query.trim().toLowerCase();
  const idxs=sortedIdx().filter(i=>!q||((accounts[i].issuer||"")+" "+(accounts[i].account||"")).toLowerCase().includes(q));
  if(!idxs.length){list.innerHTML='<div class="empty">'+t("noMatch")+"</div>";return}
  const now=Date.now(),remain=30-(now/1000%30);
  for(const idx of idxs){
    const a=accounts[idx],period=a.period||30;let code="------",next="------";
    try{code=await totp(a.secret,now,a.digits||6,period);
        next=await totp(a.secret,now+period*1000,a.digits||6,period)}catch(e){code=t("badKey");next=""}
    const fmtCode=c=>c.length===6?c.slice(0,3)+" "+c.slice(3):c;
    const card=document.createElement("div");card.className="card"+(a.pinned?" pinned":"");
    card.innerHTML='<div class="meta"><div class="issuer"></div><div class="account"></div></div>'
      +'<div class="codes"><div class="code"></div><div class="next"></div></div>'
      +'<button class="pin"></button><button class="del">✕</button>';
    card.querySelector(".issuer").textContent=a.issuer||t("unnamed");
    card.querySelector(".account").textContent=a.account||"";
    card.querySelector(".code").textContent=fmtCode(code);
    const nx=card.querySelector(".next");
    nx.textContent=next?fmt(t("nextCode"),fmtCode(next)):"";
    if(remain<10)nx.classList.add("soon");
    const pinBtn=card.querySelector(".pin");
    pinBtn.textContent=a.pinned?"📌":"☆";pinBtn.title=t(a.pinned?"unpin":"pin");
    pinBtn.onclick=e=>{e.stopPropagation();a.pinned=!a.pinned;save();render()};
    card.querySelector(".del").title=t("del");
    card.onclick=async()=>{try{await navigator.clipboard.writeText(code);toast(t("copied")+code)}catch(e){toast(code)}};
    card.querySelector(".del").onclick=e=>{e.stopPropagation();
      if(confirm(fmt(t("delConfirm"),a.issuer,a.account))){accounts.splice(idx,1);save();render()}};
    list.appendChild(card);
  }
}
let lastStep=-1,lastSoon=false;
setInterval(()=>{const now=Date.now(),step=Math.floor(now/30000);
  const remain=30-(now/1000%30),soon=remain<10;
  const bar=$("bar");if(bar)bar.style.width=(remain/30*100)+"%";
  if(step!==lastStep||soon!==lastSoon){lastStep=step;lastSoon=soon;render()}},250);
function addAccount(a){b32decode(a.secret);accounts.push(a);save();render();toast(t("added")+a.issuer)}
async function init(){
  accounts=await store.get(LS)||[];
  const d=await store.get(LSDAV)||{};
  if($("davUrl")){$("davUrl").value=d.url||"";$("davUser").value=d.user||""}
  if($("search"))$("search").oninput=e=>{query=e.target.value;render()};
  if($("themeSel"))$("themeSel").onchange=e=>{theme=e.target.value;localStorage.setItem("totp-theme",theme);applyTheme()};
  $("langSel").onchange=e=>{lang=e.target.value;localStorage.setItem("totp-lang",lang);applyLang()};
  applyLang();
  if(!localStorage.getItem("totp-guide-seen")){
    const g=document.createElement("div");g.className="panel";g.id="guide";
    g.innerHTML='<div class="warn" style="margin:0 0 10px"></div><button class="btn"></button>';
    g.querySelector(".warn").textContent=t("guide");
    const gb=g.querySelector("button");gb.textContent=t("guideOk");
    gb.onclick=()=>{localStorage.setItem("totp-guide-seen","1");g.remove()};
    document.querySelector(".wrap").insertBefore(g,document.querySelector(".bar").nextSibling);
  }
  $("addUri").onclick=()=>{try{
    const u=new URL($("uri").value.trim());
    if(u.protocol!=="otpauth:")throw new Error(t("notOtp"));
    const label=decodeURIComponent(u.pathname.replace(/^\//,""));
    let iss="",acc=label;
    if(label.includes(":")){const i=label.indexOf(":");iss=label.slice(0,i);acc=label.slice(i+1)}
    addAccount({issuer:u.searchParams.get("issuer")||iss||t("unnamed"),account:acc||"",
      secret:(u.searchParams.get("secret")||"").replace(/\s/g,""),
      digits:+(u.searchParams.get("digits")||6),period:+(u.searchParams.get("period")||30)});
    $("uri").value="";
  }catch(e){alert(t("addFail")+e.message)}};
  $("addManual").onclick=()=>{try{
    addAccount({issuer:$("issuer").value.trim()||t("unnamed"),account:$("account").value.trim(),
      secret:$("secret").value.replace(/\s/g,""),digits:6,period:30});
    $("issuer").value=$("account").value=$("secret").value="";
  }catch(e){alert(t("addFail")+e.message)}};
  $("exportEnc").onclick=async()=>{const pw=needPw();if(!pw)return;
    const blob=new Blob([await encryptBackup(pw)],{type:"application/json"});
    const a=document.createElement("a");a.href=URL.createObjectURL(blob);
    a.download="totp-backup-"+new Date().toISOString().slice(0,10)+".json";a.click();toast(t("exported"))};
  $("importBtn").onclick=()=>$("importFile").click();
  $("importFile").onchange=async e=>{const f=e.target.files[0];if(!f)return;
    try{const text=await f.text();let imported=null;
      try{imported=JSON.parse(text).accounts}catch(_){}
      if(!imported){const pw=needPw();if(!pw)return;imported=await decryptBackup(text,pw)}
      if(!Array.isArray(imported))throw new Error(t("noAccounts"));
      toast(fmt(t("imported"),mergeIn(imported)));
    }catch(err){alert(t("importFail")+err.message+t("pwWrong"))}e.target.value=""};
  $("davUp").onclick=async()=>{const pw=needPw();if(!pw)return;const c=davCfg();
    try{const r=await fetch(c.url,{method:"PUT",
      headers:{Authorization:"Basic "+btoa(c.user+":"+c.pass),"Content-Type":"application/json"},
      body:await encryptBackup(pw)});
      toast(r.ok?t("upOk"):t("upFail")+r.status);
    }catch(e){alert(t("davUpFail"))}};
  $("davDown").onclick=async()=>{const pw=needPw();if(!pw)return;const c=davCfg();
    try{const r=await fetch(c.url,{headers:{Authorization:"Basic "+btoa(c.user+":"+c.pass)}});
      if(!r.ok)throw new Error("HTTP "+r.status);
      toast(fmt(t("davDownOk"),mergeIn(await decryptBackup(await r.text(),pw))));
    }catch(e){alert(t("davDownFail")+e.message+t("corsHint"))}};
  if("serviceWorker" in navigator&&location.protocol.startsWith("http")&&!isExt)
    navigator.serviceWorker.register("sw.js").catch(()=>{});
}
const b64=a=>btoa(String.fromCharCode.apply(null,new Uint8Array(a)));
const unb64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function deriveKey(pw,salt){
  const km=await crypto.subtle.importKey("raw",new TextEncoder().encode(pw),"PBKDF2",false,["deriveKey"]);
  return crypto.subtle.deriveKey({name:"PBKDF2",salt:salt,iterations:210000,hash:"SHA-256"},km,
    {name:"AES-GCM",length:256},false,["encrypt","decrypt"]);
}
async function encryptBackup(pw){
  const salt=crypto.getRandomValues(new Uint8Array(16)),iv=crypto.getRandomValues(new Uint8Array(12));
  const key=await deriveKey(pw,salt);
  const ct=await crypto.subtle.encrypt({name:"AES-GCM",iv:iv},key,
    new TextEncoder().encode(JSON.stringify({app:"totp-authenticator",version:1,accounts:accounts})));
  return JSON.stringify({app:"totp-authenticator",version:1,kdf:"PBKDF2-SHA256-210k",cipher:"AES-GCM",
    salt:b64(salt),iv:b64(iv),data:b64(ct)},null,2);
}
async function decryptBackup(text,pw){
  const j=JSON.parse(text);
  if(j.cipher!=="AES-GCM")throw new Error(t("notBackup"));
  const key=await deriveKey(pw,unb64(j.salt));
  const pt=await crypto.subtle.decrypt({name:"AES-GCM",iv:unb64(j.iv)},key,unb64(j.data));
  return JSON.parse(new TextDecoder().decode(pt)).accounts;
}
window.__encryptBackup=encryptBackup;window.__decryptBackup=decryptBackup;
function mergeIn(imported){
  const key=a=>a.issuer+"|"+a.account+"|"+a.secret;
  const have=new Map(accounts.map(a=>[key(a),a]));let n=0;
  for(const a of imported){const ex=have.get(key(a));
    if(!ex){accounts.push(a);n++}else if(a.pinned&&!ex.pinned)ex.pinned=true}
  save();render();return n;
}
function needPw(){const pw=$("password").value;if(pw.length<6){alert(t("needPw"));return null}return pw}
function davCfg(){const c={url:$("davUrl").value.trim(),user:$("davUser").value.trim(),pass:$("davPass").value};
  store.set(LSDAV,{url:c.url,user:c.user});return c}
document.addEventListener("DOMContentLoaded",init);
