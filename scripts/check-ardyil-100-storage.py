#!/usr/bin/env python3
"""Regression checks for ARDYIL's native SQLite recovery snapshot foundation."""
from pathlib import Path
import sys

HTML_REQUIRED = [
    "function readNativeAccountsSnapshot()",
    "function mirrorNativeAccountsSnapshot(accounts)",
    "window.ArdyilNative.loadStudentAccountsSnapshot()",
    "window.ArdyilNative.saveStudentAccountsSnapshot(serialized)",
    "storageNativeBackupAvailable=mirrorNativeAccountsSnapshot(primary)",
    "storageRecoveryNotice='Data akun dipulihkan dari salinan aman di penyimpanan privat Android.'",
    "nativeStorageStatus",
    "nativeBackupAvailable:storageNativeBackupAvailable",
]
JAVA_REQUIRED = [
    "import android.database.Cursor;",
    "import android.database.sqlite.SQLiteDatabase;",
    "import android.database.sqlite.SQLiteOpenHelper;",
    "private static final class ArdyilStudentStorageDb extends SQLiteOpenHelper",
    'db.execSQL("CREATE TABLE " + STUDENT_STORAGE_TABLE',
    "private synchronized String loadStudentAccountsSnapshot()",
    "private synchronized boolean saveStudentAccountsSnapshot(String payload)",
    "bytes.length > MAX_EXPORT_BYTES",
    "payload.getBytes(java.nio.charset.StandardCharsets.UTF_8).length",
    "SQLiteDatabase.CONFLICT_REPLACE",
    "public String loadStudentAccountsSnapshot()",
    "public boolean saveStudentAccountsSnapshot(String payload)",
    "private void startNativeRecording()",
    "new TextToSpeech(this",
]
def check(path: Path, required: list[str], label: str) -> str:
    text = path.read_text(encoding="utf-8")
    missing = [token for token in required if token not in text]
    if missing:
        raise SystemExit(f"{label} missing required protection/feature: " + " | ".join(missing))
    return text
def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: check-ardyil-100-storage.py <packaged-index.html> <MainActivity.java>")
    html, java = map(Path, sys.argv[1:])
    html_text = check(html, HTML_REQUIRED, "ARDYIL WebView source")
    java_text = check(java, JAVA_REQUIRED, "ARDYIL Android bridge")
    if "DROP TABLE" in java_text.upper():
        raise SystemExit("Destructive table-drop migration is forbidden.")
    if "window.ArdyilNative.saveStudentAccountsSnapshot" not in html_text:
        raise SystemExit("Native account snapshots are not wired from the WebView.")
    print("ARDYIL 100 storage foundation PASS: SQLite snapshot, bounded JSON, localStorage fallback, recovery path, and protected audio bridge.")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
