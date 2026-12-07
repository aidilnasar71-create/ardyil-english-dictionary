#!/usr/bin/env bash
set -euo pipefail

DIAG_DIR="release-diagnostics"
mkdir -p "$DIAG_DIR"

log_failure_context() {
  if [ -f "$DIAG_DIR/ardyil-120-logcat.txt" ]; then
    grep -E 'FATAL EXCEPTION|AndroidRuntime|Process: com\.ardyil\.ultimate|Fatal signal|ANR in|com\.ardyil\.ultimate' \
      "$DIAG_DIR/ardyil-120-logcat.txt" | tail -n 200 || true
  fi
}

test -s upgrade-baseline/ARDYIL-100.0-Private.apk
test -s release-output/ARDYIL-120.0-Private.apk
adb wait-for-device

adb install upgrade-baseline/ARDYIL-100.0-Private.apk
adb shell dumpsys package com.ardyil.ultimate | grep -F "versionCode=10001"
adb install -r release-output/ARDYIL-120.0-Private.apk
adb shell pm path com.ardyil.ultimate
adb shell dumpsys package com.ardyil.ultimate | grep -F "versionCode=12001"

adb logcat -c
adb shell am force-stop com.ardyil.ultimate
adb shell am start -W -n com.ardyil.ultimate/.MainActivity

READY=0
for attempt in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do
  adb shell dumpsys activity activities > "$DIAG_DIR/ardyil-120-activities.txt" || true
  if grep -Fq 'com.ardyil.ultimate/.MainActivity' "$DIAG_DIR/ardyil-120-activities.txt" \
    && grep -Fq 'reportedDrawn=true' "$DIAG_DIR/ardyil-120-activities.txt"; then
    READY=1
    break
  fi
  sleep 3
done

adb shell ps -A > "$DIAG_DIR/ardyil-120-processes.txt" || true
adb shell dumpsys activity activities > "$DIAG_DIR/ardyil-120-activities.txt" || true
adb shell dumpsys window windows > "$DIAG_DIR/ardyil-120-windows.txt" || true
adb shell dumpsys package com.ardyil.ultimate > "$DIAG_DIR/ardyil-120-package.txt" || true
adb exec-out screencap -p > "$DIAG_DIR/ardyil-120-screen.png" || true
adb shell uiautomator dump /sdcard/ardyil-120-ui.xml >/dev/null 2>&1 || true
adb pull /sdcard/ardyil-120-ui.xml "$DIAG_DIR/ardyil-120-ui.xml" >/dev/null 2>&1 || true
adb logcat -d -v threadtime > "$DIAG_DIR/ardyil-120-logcat.txt" || true

ACTIVITY_STATE="$(grep -E 'mResumedActivity|topResumedActivity' "$DIAG_DIR/ardyil-120-activities.txt" | tail -n 4 || true)"
PROCESS_STATE="$(grep -F 'com.ardyil.ultimate' "$DIAG_DIR/ardyil-120-processes.txt" | head -n 4 || true)"
printf '%s\n' "$ACTIVITY_STATE" > "$DIAG_DIR/ardyil-120-resumed-activity.txt"

if [ -z "$PROCESS_STATE" ]; then
  echo "::error::ARDYIL 120.0 process was not listed after launch."
  log_failure_context
  exit 1
fi

if ! printf '%s' "$ACTIVITY_STATE" | grep -Fq 'com.ardyil.ultimate/.MainActivity'; then
  echo "::error::ARDYIL 120.0 MainActivity was not confirmed as resumed."
  log_failure_context
  exit 1
fi

if [ "$READY" -ne 1 ]; then
  echo "::error::ARDYIL 120.0 Activity remained alive but did not report its first draw within 45 seconds."
  log_failure_context
  exit 1
fi

echo "ARDYIL 120.0 update and Android 13 first-draw smoke test passed."
