#!/usr/bin/env python3
"""Add a private SQLite recovery mirror for existing ARDYIL student accounts.

The WebView localStorage format remains the primary compatibility layer. This
patch adds an app-private native snapshot as an independent recovery copy.
It never deletes or rewrites a valid account store during startup.
"""
from __future__ import annotations
import sys
from pathlib import Path

HTML_MARKER = "function readNativeAccountsSnapshot(){"
JAVA_MARKER = "private static final class ArdyilStudentStorageDb extends SQLiteOpenHelper {"

HTML_READER = r'''function readNativeAccountsSnapshot(){
 try{
  if(!window.ArdyilNative||typeof window.ArdyilNative.loadStudentAccountsSnapshot!=='function')return null;
  const raw=window.ArdyilNative.loadStudentAccountsSnapshot();
  if(typeof raw!=='string'||!raw.trim())return null;
  return normalizeAccountStore(JSON.parse(raw));
 }catch(error){return null;}
}
function mirrorNativeAccountsSnapshot(accounts){
 try{
  if(!window.ArdyilNative||typeof window.ArdyilNative.saveStudentAccountsSnapshot!=='function')return false;
  const serialized=JSON.stringify(accounts);
  if(!serialized||serialized.length>8*1024*1024)return false;
  return window.ArdyilNative.saveStudentAccountsSnapshot(serialized)===true;
 }catch(error){return false;}
}
'''

HTML_LOAD = r'''function loadAccountStore(){
 const primary=readStoredAccounts(ACCOUNTS_KEY,false);
 const backup=readStoredAccounts(ACCOUNTS_BACKUP_KEY,true);
 if(primary&&Object.keys(primary).length){
  storageNativeBackupAvailable=mirrorNativeAccountsSnapshot(primary);
  return primary;
 }
 if(backup&&Object.keys(backup).length){
  storageRecoveryNotice='Data akun dipulihkan dari cadangan lokal terakhir.';
  try{localStorage.setItem(ACCOUNTS_KEY,JSON.stringify(backup));}catch(e){}
  storageNativeBackupAvailable=mirrorNativeAccountsSnapshot(backup);
  return backup;
 }
 const nativeBackup=readNativeAccountsSnapshot();
 if(nativeBackup&&Object.keys(nativeBackup).length){
  storageNativeBackupAvailable=true;
  storageRecoveryNotice='Data akun dipulihkan dari salinan aman di penyimpanan privat Android.';
  try{
   const serialized=JSON.stringify(nativeBackup);
   localStorage.setItem(ACCOUNTS_KEY,serialized);
   localStorage.setItem(ACCOUNTS_BACKUP_KEY,JSON.stringify({schemaVersion:1,savedAt:new Date().toISOString(),accounts:nativeBackup}));
  }catch(e){}
  return nativeBackup;
 }
 return primary||{};
}
'''

HTML_PERSIST = r'''function persistAccounts(){
 const serialized=JSON.stringify(accountDb);
 let primarySaved=false;
 try{localStorage.setItem(ACCOUNTS_KEY,serialized);primarySaved=true;}catch(e){}
 storageBackupAvailable=false;
 try{
  localStorage.setItem(ACCOUNTS_BACKUP_KEY,JSON.stringify({
   schemaVersion:1,
   savedAt:new Date().toISOString(),
   accounts:accountDb
  }));
  storageBackupAvailable=true;
 }catch(e){}
 try{
  localStorage.setItem(STORAGE_META_KEY,JSON.stringify({
   schemaVersion:2,
   savedAt:new Date().toISOString(),
   accountCount:Object.keys(accountDb).length,
   backupAvailable:storageBackupAvailable,
   nativeBackupAvailable:storageNativeBackupAvailable
  }));
 }catch(e){}
 try{
  if(lastAccountId)localStorage.setItem(ACTIVE_KEY,lastAccountId);
  else localStorage.removeItem(ACTIVE_KEY);
 }catch(e){}
 storageNativeBackupAvailable=mirrorNativeAccountsSnapshot(accountDb);
 if(!primarySaved&&!storageBackupAvailable&&!storageNativeBackupAvailable){
  throw new Error('Penyimpanan browser dan salinan privat Android tidak tersedia.');
 }
 updateNativeStorageStatus();
}
function updateNativeStorageStatus(){
 const target=$('nativeStorageStatus');
 if(!target)return;
 const bridge=!!(window.ArdyilNative&&typeof window.ArdyilNative.saveStudentAccountsSnapshot==='function');
 if(!bridge){
  target.textContent='Cadangan database privat Android aktif saat aplikasi dipasang sebagai APK. Cadangan file tetap tersedia untuk pemindahan perangkat.';
  return;
 }
 target.textContent=storageNativeBackupAvailable
  ?'Salinan pemulihan privat Android: aktif · akun dan progres dicadangkan di perangkat ini.'
  :'Salinan pemulihan privat Android sedang menunggu penyimpanan akun pertama.';
}
'''

JAVA_IMPORTS = [
    "import android.content.ContentValues;",
    "import android.database.Cursor;",
    "import android.database.sqlite.SQLiteDatabase;",
    "import android.database.sqlite.SQLiteOpenHelper;",
]

JAVA_FIELDS = r'''    private static final String STUDENT_STORAGE_DB_NAME = "ardyil_student_storage.db";
    private static final String STUDENT_STORAGE_TABLE = "student_snapshot";
    private static final String STUDENT_STORAGE_KEY = "accounts";
    private static final int STUDENT_STORAGE_SCHEMA_VERSION = 1;

    private static final class ArdyilStudentStorageDb extends SQLiteOpenHelper {
        ArdyilStudentStorageDb(Context context) {
            super(context, STUDENT_STORAGE_DB_NAME, null, STUDENT_STORAGE_SCHEMA_VERSION);
        }

        @Override
        public void onCreate(SQLiteDatabase db) {
            db.execSQL("CREATE TABLE " + STUDENT_STORAGE_TABLE
                    + " (store_key TEXT PRIMARY KEY NOT NULL, payload TEXT NOT NULL,"
                    + " updated_at INTEGER NOT NULL, schema_version INTEGER NOT NULL)");
        }

        @Override
        public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
            // Preserve existing snapshots. Future schema changes must use additive migrations.
        }
    }

'''

JAVA_METHODS = r'''    private synchronized String loadStudentAccountsSnapshot() {
        ArdyilStudentStorageDb helper = new ArdyilStudentStorageDb(this);
        try {
            SQLiteDatabase db = helper.getReadableDatabase();
            try (Cursor cursor = db.query(STUDENT_STORAGE_TABLE,
                    new String[]{"payload"},
                    "store_key = ?",
                    new String[]{STUDENT_STORAGE_KEY},
                    null, null, null, "1")) {
                String payload = cursor.moveToFirst() ? cursor.getString(0) : "";
                if (payload == null || payload.getBytes(java.nio.charset.StandardCharsets.UTF_8).length
                        > MAX_EXPORT_BYTES) return "";
                return payload;
            }
        } catch (Exception ignored) {
            return "";
        } finally {
            helper.close();
        }
    }

    private synchronized boolean saveStudentAccountsSnapshot(String payload) {
        if (payload == null || payload.trim().isEmpty()) return false;
        byte[] bytes = payload.getBytes(java.nio.charset.StandardCharsets.UTF_8);
        if (bytes.length == 0 || bytes.length > MAX_EXPORT_BYTES) return false;
        try {
            new JSONObject(payload);
        } catch (Exception invalidJson) {
            return false;
        }

        ArdyilStudentStorageDb helper = new ArdyilStudentStorageDb(this);
        try {
            SQLiteDatabase db = helper.getWritableDatabase();
            ContentValues values = new ContentValues();
            values.put("store_key", STUDENT_STORAGE_KEY);
            values.put("payload", payload);
            values.put("updated_at", System.currentTimeMillis());
            values.put("schema_version", STUDENT_STORAGE_SCHEMA_VERSION);
            return db.insertWithOnConflict(STUDENT_STORAGE_TABLE, null, values,
                    SQLiteDatabase.CONFLICT_REPLACE) != -1;
        } catch (Exception ignored) {
            return false;
        } finally {
            helper.close();
        }
    }

'''

def replace_once(source: str, old: str, new: str, label: str) -> str:
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one anchor, found {count}")
    return source.replace(old, new, 1)

def patch_html(path: Path) -> None:
    source = path.read_text(encoding="utf-8")
    if HTML_MARKER in source:
        required = ["loadStudentAccountsSnapshot", "saveStudentAccountsSnapshot",
                    "nativeStorageStatus", "nativeBackupAvailable"]
        missing = [token for token in required if token not in source]
        if missing:
            raise SystemExit("HTML has a partial native-storage patch: " + ", ".join(missing))
        return
    source = replace_once(
        source,
        "let storageRecoveryNotice='';let storageBackupAvailable=true;let storageBackupWarned=false;",
        "let storageRecoveryNotice='';let storageBackupAvailable=true;let storageBackupWarned=false;let storageNativeBackupAvailable=false;",
        "HTML storage flags")
    loader_start_marker = "function loadAccountStore(){"
    loader_end_marker = "\ntry{\n accountDb=loadAccountStore();"
    loader_start = source.find(loader_start_marker)
    loader_end = source.find(loader_end_marker, loader_start)
    if loader_start < 0 or loader_end < 0 or source.find(loader_start_marker, loader_start + 1) >= 0:
        raise SystemExit("HTML account loader block could not be located uniquely.")
    source = source[:loader_start] + HTML_READER + HTML_LOAD + source[loader_end + 1:]
    if source.count("function loadAccountStore(){") != 1:
        raise SystemExit("HTML account loader replacement did not leave exactly one function.")
    old_persist_start = "function persistAccounts(){"
    old_persist_end = "\nfunction save(){"
    start = source.find(old_persist_start)
    end = source.find(old_persist_end, start)
    if start < 0 or end < 0 or source.find(old_persist_start, start + 1) >= 0:
        raise SystemExit("HTML persistAccounts block could not be located uniquely.")
    source = source[:start] + HTML_PERSIST + source[end+1:]
    source = replace_once(
        source,
        "if(!storageBackupAvailable&&!storageBackupWarned){\n    storageBackupWarned=true;\n    toast('Progres utama tersimpan, tetapi cadangan lokal tidak dapat diperbarui. Ekspor cadangan secara berkala.');\n   }",
        "if(!storageBackupAvailable&&!storageBackupWarned){\n    storageBackupWarned=true;\n    toast(storageNativeBackupAvailable?'Cadangan browser gagal diperbarui; salinan privat Android masih aktif.':'Cadangan lokal gagal diperbarui. Ekspor cadangan secara berkala.');\n   }",
        "HTML storage warning")
    source = replace_once(
        source,
        "function renderStats(){\n if(typeof window.renderArdyilMistakeReviewDashboard==='function')",
        "function renderStats(){\n updateNativeStorageStatus();\n if(typeof window.renderArdyilMistakeReviewDashboard==='function')",
        "HTML storage status refresh")
    source = replace_once(
        source,
        "Ekspor progres sebelum mengganti perangkat. Cadangan memuat profil dan progres, tetapi tidak menyimpan kata sandi. Simpan file ini secara pribadi.</p><div class=\"actions\">",
        "Ekspor progres sebelum mengganti perangkat. Cadangan memuat profil dan progres, tetapi tidak menyimpan kata sandi. Simpan file ini secara pribadi.</p><p id=\"nativeStorageStatus\" class=\"muted\" style=\"font-size:11px\" role=\"status\" aria-live=\"polite\">Status salinan pemulihan Android akan diperiksa.</p><div class=\"actions\">",
        "HTML backup status UI")
    path.write_text(source, encoding="utf-8")

def patch_java(path: Path) -> None:
    source = path.read_text(encoding="utf-8")
    if JAVA_MARKER in source:
        required = ["loadStudentAccountsSnapshot()", "saveStudentAccountsSnapshot(String payload)",
                    "SQLiteDatabase.CONFLICT_REPLACE", "STUDENT_STORAGE_TABLE"]
        missing = [token for token in required if token not in source]
        if missing:
            raise SystemExit("Java has a partial native-storage patch: " + ", ".join(missing))
        return
    for import_line in JAVA_IMPORTS:
        if import_line not in source:
            source = replace_once(source, "import android.content.Context;", "import android.content.Context;\n" + import_line,
                                  "Java import " + import_line)
    source = replace_once(source, "    private WebView webView;", JAVA_FIELDS + "    private WebView webView;", "Java storage fields")
    source = replace_once(source, "    private void configureSystemBars() {", JAVA_METHODS + "    private void configureSystemBars() {", "Java storage methods")
    bridge_anchor = "    public final class ArdyilNativeBridge {\n"
    bridge_methods = r'''    public final class ArdyilNativeBridge {
        @JavascriptInterface
        public String loadStudentAccountsSnapshot() {
            return MainActivity.this.loadStudentAccountsSnapshot();
        }

        @JavascriptInterface
        public boolean saveStudentAccountsSnapshot(String payload) {
            return MainActivity.this.saveStudentAccountsSnapshot(payload);
        }

'''
    source = replace_once(source, bridge_anchor, bridge_methods, "JavaScript bridge contract")
    path.write_text(source, encoding="utf-8")

def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: apply-100-native-storage.py <packaged-index.html> <MainActivity.java>")
    html_path, java_path = map(Path, sys.argv[1:])
    if not html_path.is_file() or not java_path.is_file():
        raise SystemExit("Both the packaged HTML and Android MainActivity.java must exist.")
    patch_html(html_path)
    patch_java(java_path)
    print("ARDYIL 100 foundation applied: private SQLite account snapshot with localStorage compatibility and recovery fallback.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
