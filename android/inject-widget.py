#!/usr/bin/env python3
"""Inject native home-screen widget into the Capacitor-generated Android project.
Run from android/ after `npx cap add android`, before `npx cap sync android`."""
import pathlib, shutil

root = pathlib.Path(__file__).parent
app = root / "android/app/src/main"
java_dst = app / "java/club/slpd/totp"
java_dst.mkdir(parents=True, exist_ok=True)
for f in (root / "native-widget/java/club/slpd/totp").glob("*.kt"):
    shutil.copy(f, java_dst / f.name)
for sub, name in [("layout", "totp_widget.xml"), ("xml", "totp_widget_info.xml")]:
    dst = app / "res" / sub
    dst.mkdir(parents=True, exist_ok=True)
    shutil.copy(root / f"native-widget/res/{sub}/{name}", dst / name)

mf = app / "AndroidManifest.xml"
s = mf.read_text(encoding="utf-8")
if "TotpWidgetProvider" not in s:
    receiver = ('<receiver android:name=".TotpWidgetProvider" android:exported="true">'
                '<intent-filter><action android:name="android.appwidget.action.APPWIDGET_UPDATE" /></intent-filter>'
                '<meta-data android:name="android.appwidget.provider" android:resource="@xml/totp_widget_info" />'
                '</receiver>')
    mf.write_text(s.replace("</application>", receiver + "</application>"), encoding="utf-8")

main = list((app / "java").rglob("MainActivity.*"))[0]
s = main.read_text(encoding="utf-8")
if "TotpWidgetPlugin" not in s:
    if main.suffix == ".kt":
        if "onCreate" in s:
            s = s.replace("super.onCreate(savedInstanceState)",
                          "registerPlugin(TotpWidgetPlugin::class.java)\n        super.onCreate(savedInstanceState)", 1)
        else:
            s = s.replace("class MainActivity : BridgeActivity()",
                          "class MainActivity : BridgeActivity() {\n"
                          "    override fun onCreate(savedInstanceState: android.os.Bundle?) {\n"
                          "        registerPlugin(TotpWidgetPlugin::class.java)\n"
                          "        super.onCreate(savedInstanceState)\n    }\n}")
    else:
        s = s.replace("super.onCreate(savedInstanceState);",
                      "registerPlugin(TotpWidgetPlugin.class); super.onCreate(savedInstanceState);", 1)
    main.write_text(s, encoding="utf-8")
print("widget injected into", main)
