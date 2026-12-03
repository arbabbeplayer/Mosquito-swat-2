# Adds the AdMob App ID + portrait lock to the generated Android project.
import re
APP_ID = "ca-app-pub-2909907106647713~4055043388"
f = "android/app/src/main/AndroidManifest.xml"
s = open(f).read()
if "com.google.android.gms.ads.APPLICATION_ID" not in s:
    s = s.replace("</application>",
        f'<meta-data android:name="com.google.android.gms.ads.APPLICATION_ID" android:value="{APP_ID}"/></application>')
if "screenOrientation" not in s:
    s = s.replace("<activity", '<activity android:screenOrientation="portrait"', 1)
open(f, "w").write(s)
print("manifest patched")
