#!/usr/bin/env node
'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const htmlPath = process.argv[2];
if (!htmlPath) throw new Error('Usage: node scripts/test-adaptive-review-scheduling.js <ardyil-html>');
const html = fs.readFileSync(htmlPath, 'utf8');

const start = html.indexOf('function adaptiveReviewDueKey(item,records,today){');
const end = html.indexOf('function ensureStudentToolState()', start);
assert.ok(start >= 0 && end > start, 'Adaptive review scheduling helpers must exist before student tool state.');

const helperSource = html.slice(start, end);
const sandbox = {};
vm.runInNewContext(
  helperSource + '\nglobalThis.__helpers = { adaptiveReviewDueKey, sortAdaptiveReviewItems, getAdaptiveReviewReason };',
  sandbox,
  { timeout: 1000 }
);
const { adaptiveReviewDueKey, sortAdaptiveReviewItems, getAdaptiveReviewReason } = sandbox.__helpers;

const today = '2026-12-05';
const bank = [
  { id: 'future', word: 'future' },
  { id: 'new', word: 'new' },
  { id: 'overdue', word: 'overdue' },
  { id: 'today', word: 'today' },
  { id: 'overdue-earlier', word: 'earlier' }
];
const records = {
  future: { nextDue: '2026-12-08' },
  overdue: { nextDue: '2026-12-03' },
  today: { nextDue: today },
  'overdue-earlier': { nextDue: '2026-12-01' }
};

assert.equal(adaptiveReviewDueKey(bank[1], records, today), today, 'New words should be due immediately.');
assert.deepEqual(
  Array.from(sortAdaptiveReviewItems([bank[1], bank[0], bank[2], bank[3], bank[4]], records, today), item => item.id),
  ['overdue-earlier', 'overdue', 'new', 'today', 'future'],
  'Due words should be ordered oldest overdue first, then today, with future items last.'
);

assert.match(getAdaptiveReviewReason(null, today), /Kosakata baru/);
assert.match(getAdaptiveReviewReason({}, today), /jadwal review yang valid/);
assert.match(getAdaptiveReviewReason(records.overdue, today), /Terlambat sejak 2026-12-03/);
assert.match(getAdaptiveReviewReason(records.today, today), /Jatuh tempo hari ini/);
assert.match(getAdaptiveReviewReason(records.future, today), /2026-12-08/);

assert.ok(html.includes('escapeAccountText(getAdaptiveReviewReason(record,localDateKey()))'), 'Adaptive review reason must be rendered as escaped text.');
assert.ok(html.includes("const nextText=next?'Review berikutnya: '+next.item.word+' pada '+next.record.nextDue"), 'Completion screen must show the next scheduled word.');

console.log('ARDYIL adaptive review scheduling PASS: new, overdue, due-today, future, chronological order, and explanatory display.');
