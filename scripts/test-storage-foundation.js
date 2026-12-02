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

function createStorage(seed = {}) {
  const values = new Map(Object.entries(seed));
  let failKey = '';
  return {
    values,
    setFailKey(key) { failKey = key; },
    getItem(key) { return values.has(key) ? values.get(key) : null; },
    setItem(key, value) {
      if (key === failKey) throw new Error('simulated storage quota');
      values.set(String(key), String(value));
    },
    removeItem(key) { values.delete(key); }
  };
}

function createHarness(storage) {
  const context = vm.createContext({
    localStorage: storage,
    document: { getElementById: () => null },
    window: {},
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
    'persistAccounts: persistAccounts' +
    '};';
  vm.runInContext(source + '\n' + expose, context, { timeout: 1000 });
  return context.__probe;
}

const PRIMARY = 'ardyil_student_accounts_v1';
const BACKUP = 'ardyil_student_accounts_backup_v1';
const storage = createStorage();
let probe = createHarness(storage);

probe.accounts.demo = {
  username: 'demo',
  passwordSalt: 'test-salt',
  passwordHash: 'test-hash',
  profile: { displayName: 'Demo Student' },
  state: { xp: 12, completed: ['l1'] }
};
probe.persistAccounts();
assert.equal(JSON.parse(storage.getItem(PRIMARY)).demo.state.xp, 12);
assert.equal(JSON.parse(storage.getItem(BACKUP)).schemaVersion, 1);
assert.equal(JSON.parse(storage.getItem(BACKUP)).accounts.demo.state.xp, 12);

probe.accounts.demo.state.xp = 27;
probe.persistAccounts();
storage.setItem(PRIMARY, '{corrupted-json');
probe = createHarness(storage);
assert.equal(probe.accounts.demo.state.xp, 27, 'Corrupt primary store must recover from the latest valid snapshot');
assert.match(probe.recoveryNotice, /dipulihkan/i);
assert.equal(JSON.parse(storage.getItem(PRIMARY)).demo.state.xp, 27, 'Recovered data should repair the primary store');

const quotaStorage = createStorage();
const quotaProbe = createHarness(quotaStorage);
quotaProbe.accounts.demo = {
  username: 'demo',
  passwordSalt: 'salt',
  passwordHash: 'hash',
  profile: {},
  state: { xp: 3 }
};
quotaStorage.setFailKey(BACKUP);
quotaProbe.persistAccounts();
assert.equal(JSON.parse(quotaStorage.getItem(PRIMARY)).demo.state.xp, 3, 'Primary save must survive backup quota failure');
assert.equal(quotaProbe.backupAvailable, false, 'Backup failure must be reported in storage health');

const invalidStorage = createStorage({
  [PRIMARY]: '{invalid',
  [BACKUP]: '{"schemaVersion":99,"accounts":{}}'
});
const invalidProbe = createHarness(invalidStorage);
assert.deepEqual(Object.keys(invalidProbe.accounts), [], 'Invalid primary and unsupported snapshot must fail closed');

console.log('ARDYIL storage foundation OK: primary persistence, versioned snapshot, corruption recovery, quota fallback, and invalid snapshot rejection.');
