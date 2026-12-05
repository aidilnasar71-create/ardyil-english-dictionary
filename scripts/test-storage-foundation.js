#!/usr/bin/env node
'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const htmlPath = process.argv[2];
if (!htmlPath) throw new Error('Usage: node scripts/test-storage-foundation.js <ardyil-html>');
const html = fs.readFileSync(htmlPath, 'utf8');
const start = html.indexOf("const KEY='ardyil50_offline_state_v1';");
const end = html.indexOf('function toast(msg){', start);
assert.ok(start >= 0 && end > start, 'Storage initialization block must exist');
const source = html.slice(start, end);
const nativeStorageEnabled = source.includes('let storageNativeBackupAvailable=false;');
const expectNativeStorage = process.argv.includes('--expect-native');
if (expectNativeStorage && !nativeStorageEnabled) {
  throw new Error('Native SQLite storage patch is required for this CI test mode, but was not found in the packaged HTML.');
}

function createStorage(seed = {}) {
  const values = new Map(Object.entries(seed));
  const failKeys = new Set();
  return {
    values,
    setFailKey(key) { failKeys.add(key); },
    setFailKeys(keys) { keys.forEach(key => failKeys.add(key)); },
    getItem(key) { return values.has(key) ? values.get(key) : null; },
    setItem(key, value) {
      if (failKeys.has(String(key))) throw new Error('simulated storage quota');
      values.set(String(key), String(value));
    },
    removeItem(key) { values.delete(key); }
  };
}

function createNativeBridge(initialPayload = '') {
  let payload = initialPayload;
  const writes = [];
  return {
    writes,
    get payload() { return payload; },
    loadStudentAccountsSnapshot() { return payload; },
    saveStudentAccountsSnapshot(value) {
      writes.push(String(value));
      payload = String(value);
      return true;
    }
  };
}

function createHarness(storage, nativeBridge = null) {
  const context = vm.createContext({
    localStorage: storage,
    document: { getElementById: () => null },
    window: { ArdyilNative: nativeBridge },
    $: () => null,
    toast: () => {},
    renderStats: () => {},
    setTimeout: () => 1,
    clearTimeout: () => {}
  });
  const expose = 'globalThis.__probe = {' +
    'get accounts() { return accountDb; },' +
    'set accounts(value) { accountDb = value; },' +
    'get recoveryNotice() { return storageRecoveryNotice; },' +
    'get backupAvailable() { return storageBackupAvailable; },' +
    'get nativeBackupAvailable() { return typeof storageNativeBackupAvailable !== \'undefined\' && storageNativeBackupAvailable; },' +
    'persistAccounts: persistAccounts' +
    '};';
  vm.runInContext(source + '\n' + expose, context, { timeout: 1000 });
  return context.__probe;
}

const PRIMARY = 'ardyil_student_accounts_v1';
const BACKUP = 'ardyil_student_accounts_backup_v1';
const demoAccount = (xp = 12) => ({
  username: 'demo',
  passwordSalt: 'test-salt',
  passwordHash: 'test-hash',
  profile: { displayName: 'Demo Student' },
  state: { xp, completed: ['l1'] }
});

// Browser primary and versioned backup retain their existing behavior.
const storage = createStorage();
let probe = createHarness(storage);
probe.accounts.demo = demoAccount(12);
probe.persistAccounts();
assert.equal(JSON.parse(storage.getItem(PRIMARY)).demo.state.xp, 12);
assert.equal(JSON.parse(storage.getItem(BACKUP)).schemaVersion, 1);
assert.equal(JSON.parse(storage.getItem(BACKUP)).accounts.demo.state.xp, 12);

probe.accounts.demo.state.xp = 27;
probe.persistAccounts();
storage.setItem(PRIMARY, '{corrupted-json');
probe = createHarness(storage);
assert.equal(probe.accounts.demo.state.xp, 27, 'Corrupt primary store must recover from the latest valid browser snapshot');
assert.match(probe.recoveryNotice, /dipulihkan/i);
assert.equal(JSON.parse(storage.getItem(PRIMARY)).demo.state.xp, 27, 'Recovered data should repair the browser primary store');

// Browser quota failure must not erase a successful primary account save.
const quotaStorage = createStorage();
const quotaProbe = createHarness(quotaStorage);
quotaProbe.accounts.demo = demoAccount(3);
quotaStorage.setFailKey(BACKUP);
quotaProbe.persistAccounts();
assert.equal(JSON.parse(quotaStorage.getItem(PRIMARY)).demo.state.xp, 3, 'Primary save must survive backup quota failure');
assert.equal(quotaProbe.backupAvailable, false, 'Browser backup failure must be reported');

if (nativeStorageEnabled) {

// If the primary write fails but the browser recovery backup succeeds, the save is still durable.
const browserBackupOnlyStorage = createStorage();
browserBackupOnlyStorage.setFailKey(PRIMARY);
const browserBackupOnlyProbe = createHarness(browserBackupOnlyStorage);
browserBackupOnlyProbe.accounts.demo = demoAccount(9);
assert.doesNotThrow(() => browserBackupOnlyProbe.persistAccounts(), 'A successful browser backup must count as a durable save');
assert.equal(browserBackupOnlyProbe.backupAvailable, true);
assert.equal(JSON.parse(browserBackupOnlyStorage.getItem(BACKUP)).accounts.demo.state.xp, 9);

// A valid browser primary is mirrored to app-private Android SQLite on startup.
  const primaryAccount = { demo: demoAccount(41) };
  const mirrorNative = createNativeBridge('');
  const mirrorStorage = createStorage({
    [PRIMARY]: JSON.stringify(primaryAccount)
  });
  const mirrorProbe = createHarness(mirrorStorage, mirrorNative);
  assert.equal(mirrorProbe.accounts.demo.state.xp, 41);
  assert.equal(mirrorProbe.nativeBackupAvailable, true, 'Existing primary account should be mirrored to Android storage');
  assert.equal(JSON.parse(mirrorNative.payload).demo.state.xp, 41);
  assert.equal(mirrorNative.writes.length, 1, 'Startup should persist one native recovery snapshot');
  
  // The Android snapshot is the final recovery source when both browser copies are invalid.
  const nativeRecoveryData = { demo: demoAccount(64) };
  const recoveryNative = createNativeBridge(JSON.stringify(nativeRecoveryData));
  const damagedBrowser = createStorage({
    [PRIMARY]: '{damaged-primary',
    [BACKUP]: '{damaged-backup'
  });
  const recoveryProbe = createHarness(damagedBrowser, recoveryNative);
  assert.equal(recoveryProbe.accounts.demo.state.xp, 64, 'Valid native snapshot should restore the student account');
  assert.match(recoveryProbe.recoveryNotice, /penyimpanan privat Android/i);
  assert.equal(JSON.parse(damagedBrowser.getItem(PRIMARY)).demo.state.xp, 64, 'Recovered snapshot should repair browser primary');
  assert.equal(JSON.parse(damagedBrowser.getItem(BACKUP)).accounts.demo.state.xp, 64, 'Recovered snapshot should repair browser backup');
  assert.equal(recoveryProbe.nativeBackupAvailable, true);
  
  // If browser writes fail, a successful native snapshot remains a valid save path.
  const nativeOnlyStorage = createStorage();
  nativeOnlyStorage.setFailKeys([PRIMARY, BACKUP]);
  const nativeOnly = createNativeBridge('');
  const nativeOnlyProbe = createHarness(nativeOnlyStorage, nativeOnly);
  nativeOnlyProbe.accounts.demo = demoAccount(88);
  assert.doesNotThrow(() => nativeOnlyProbe.persistAccounts(), 'Native recovery should allow a save when browser quota is exhausted');
  assert.equal(nativeOnlyProbe.backupAvailable, false);
  assert.equal(nativeOnlyProbe.nativeBackupAvailable, true);
  assert.equal(JSON.parse(nativeOnly.payload).demo.state.xp, 88);
  
  // Malformed or structurally invalid native snapshots must fail closed.
  const invalidSnapshots = [
    createNativeBridge('{not-json'),
    createNativeBridge(JSON.stringify({ Demo: demoAccount(99) })),
    createNativeBridge('[]')
  ];
  for (const invalidNative of invalidSnapshots) {
    const invalidStorage = createStorage({
      [PRIMARY]: '{invalid',
      [BACKUP]: '{"schemaVersion":99,"accounts":{}}'
    });
    const invalidProbe = createHarness(invalidStorage, invalidNative);
    assert.deepEqual(Object.keys(invalidProbe.accounts), [], 'Invalid Android snapshot must never be accepted as a student store');
    assert.equal(invalidProbe.recoveryNotice, '');
  }
  
  
  console.log('ARDYIL storage foundation PASS: browser save/restore, quota failure, SQLite mirror, native recovery, browser repair, and fail-closed invalid snapshot checks.');
} else {
  console.log('ARDYIL storage foundation PASS: legacy browser primary/backup save, corruption recovery, and quota fallback (native SQLite package patch not expected in source-only mode).');
}
