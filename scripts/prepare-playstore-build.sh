#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="${1:-}"
[[ -n "$PROJECT_DIR" && -d "$PROJECT_DIR" ]] || { echo "Usage: $0 <extracted-android-project-dir>" >&2; exit 2; }

python3 - "$PROJECT_DIR" <<'PY'
from pathlib import Path
import re, sys

root = Path(sys.argv[1])
gradle_files = list(root.rglob("*.gradle")) + list(root.rglob("*.gradle.kts")) + list(root.rglob("*.toml"))
if not gradle_files:
    raise SystemExit("No Gradle configuration files found.")

agp_changed = False
compile_changed = False
target_changed = False
version_code_changed = False
version_name_changed = False
for path in gradle_files:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    original = text
    # Android 16 requires AGP 8.9.1 or newer; the project starts on AGP 8.7.3.
    text, n = re.subn(r"(?<![0-9])8\.7\.3(?![0-9])", "8.9.1", text)
    agp_changed = agp_changed or n > 0
    # Move compile and target SDK to API 36 while retaining minSdk for Android 13 and older.
    text, n = re.subn(r"(?m)(\bcompileSdk(?:Version)?\s*(?:=\s*)?)35\b", r"\g<1>36", text)
    compile_changed = compile_changed or n > 0
    text, n = re.subn(r"(?m)(\btargetSdk(?:Version)?\s*(?:=\s*)?)35\b", r"\g<1>36", text)
    target_changed = target_changed or n > 0
    text, n = re.subn(r"(?m)(\bbuildToolsVersion\s*(?:=\s*)?['\"])35\.0\.0(['\"])", r"\g<1>36.0.0\2", text)
    text, n = re.subn(r"(?m)(\bversionCode\s*(?:=\s*)?)\d+", r"\g<1>5607", text)
    version_code_changed = version_code_changed or n > 0
    text, n = re.subn(r"(?m)(\bversionName\s*(?:=\s*)?['\"])[^'\"]+(['\"])", r"\g<1>56.6\2", text)
    version_name_changed = version_name_changed or n > 0
    if text != original:
        path.write_text(text, encoding="utf-8")

manifest_files = [p for p in root.rglob("AndroidManifest.xml") if "src/main" in str(p).replace("\\", "/")]
if not manifest_files:
    raise SystemExit("Main AndroidManifest.xml was not found for notification setup.")
for manifest_path in manifest_files:
    manifest_text = manifest_path.read_text(encoding="utf-8")
    original_manifest = manifest_text
    # ARDYIL 56.6: optional profile camera capture and foreground-only location autofill.
    # The system photo picker avoids broad READ_MEDIA_IMAGES/storage permission.
    required_permissions = [
        "android.permission.CAMERA",
        "android.permission.ACCESS_COARSE_LOCATION",
        "android.permission.ACCESS_FINE_LOCATION",
    ]
    for permission in required_permissions:
        if permission not in manifest_text:
            close = manifest_text.find(">", manifest_text.find("<manifest"))
            if close < 0:
                raise SystemExit("Could not safely add profile permission: " + permission)
            manifest_text = (manifest_text[:close + 1]
                + '\n    <uses-permission android:name="' + permission + '" />'
                + manifest_text[close + 1:])
    optional_features = [
        "android.hardware.camera",
        "android.hardware.location",
        "android.hardware.location.gps",
        "android.hardware.location.network",
    ]
    for feature in optional_features:
        feature_tag = '<uses-feature android:name="' + feature + '" android:required="false" />'
        if feature_tag not in manifest_text:
            close = manifest_text.find(">", manifest_text.find("<manifest"))
            if close < 0:
                raise SystemExit("Could not safely add optional feature: " + feature)
            manifest_text = manifest_text[:close + 1] + '\n    ' + feature_tag + manifest_text[close + 1:]
    if "android.permission.POST_NOTIFICATIONS" not in manifest_text:
        close = manifest_text.find(">", manifest_text.find("<manifest"))
        if close < 0:
            raise SystemExit("Could not safely add Android notification permission.")
        manifest_text = (manifest_text[:close + 1]
            + '\n    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />'
            + '\n    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />'
            + manifest_text[close + 1:])
    receiver_block = '''
        <receiver
            android:name=".MainActivity$ArdyilNotificationReceiver"
            android:enabled="true"
            android:exported="false" />
        <receiver
            android:name=".MainActivity$ArdyilBootReceiver"
            android:enabled="true"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED" />
            </intent-filter>
        </receiver>
'''
    if "ArdyilNotificationReceiver" not in manifest_text:
        position = manifest_text.rfind("</application>")
        if position < 0:
            raise SystemExit("Could not safely register ARDYIL notification receivers.")
        manifest_text = manifest_text[:position] + receiver_block + manifest_text[position:]
    if manifest_text != original_manifest:
        manifest_path.write_text(manifest_text, encoding="utf-8")
    if "android.permission.POST_NOTIFICATIONS" not in manifest_text or "ArdyilBootReceiver" not in manifest_text:
        raise SystemExit("Android notification permission or reboot receiver was not registered.")
notification_manifest_ready = True

missing=[]
if not compile_changed: missing.append("compileSdk 35 -> 36")
if not target_changed: missing.append("targetSdk 35 -> 36")
if not version_code_changed: missing.append("versionCode -> 5607")
if not version_name_changed: missing.append("versionName -> 56.6")
if not agp_changed:
    # Some project templates may already be using a newer AGP. Verify rather than silently downgrading.
    combined = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in gradle_files)
    if not re.search(r"8\.(?:9\.[1-9]|[1-9][0-9]\.)", combined):
        missing.append("Android Gradle Plugin 8.9.1+")
if missing:
    raise SystemExit("Play Store preparation could not safely patch: " + ", ".join(missing))
print("ARDYIL 56.6 Android build configured: AGP >= 8.9.1, compileSdk 36, targetSdk 36, versionCode 5607, versionName 56.6. Android notification permission and reboot receiver registered.")
PY
