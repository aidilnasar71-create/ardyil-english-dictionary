#!/usr/bin/env node
'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const htmlPath = process.argv[2];
if (!htmlPath) throw new Error('Usage: node scripts/test-mistake-review-reasons.js <ardyil-html>');
const html = fs.readFileSync(htmlPath, 'utf8');

const start = html.indexOf('function getMistakeReviewReason(item,today){');
const end = html.indexOf('\\n function mistakeReviewSnapshot()', start);
assert.ok(start >= 0 && end > start, 'Smart Mistake Review reason helper must exist exactly before its snapshot function.');

const helperSource = html.slice(start, end);
const sandbox = {};
vm.runInNewContext(helperSource + '\\nglobalThis.__getReason = getMistakeReviewReason;', sandbox, { timeout: 1000 });
const reason = sandbox.__getReason;

assert.match(reason({ status: 'mastered', correctStreak: 3 }, '2026-12-05'), /Sudah dikuasai/);
assert.match(reason({ status: 'scheduled', nextDue: '2026-12-02' }, '2026-12-05'), /Terlambat sejak 2026-12-02/);
assert.match(reason({ status: 'scheduled', nextDue: '2026-12-05', lastReviewedAt: '2026-12-04T10:00:00.000Z', correctStreak: 0 }, '2026-12-05'), /belum tepat/);
assert.match(reason({ status: 'scheduled', nextDue: '2026-12-05', lastReviewedAt: '2026-12-02T10:00:00.000Z', correctStreak: 1 }, '2026-12-05'), /Jatuh tempo hari ini/);
assert.match(reason({ status: 'due', nextDue: '2026-12-05', lastWrongAt: '2026-12-05T10:00:00.000Z' }, '2026-12-05'), /Masuk antrean hari ini/);

assert.ok(html.includes('escapeAccountText(getMistakeReviewReason(item,today))'), 'Review reason must be rendered as escaped text.');
assert.ok(html.includes('snapshot.masteredCount'), 'Dashboard must explain the mastered-question count.');

console.log('ARDYIL review queue explanations PASS: new mistakes, overdue items, failed reviews, due-today items, mastered items, and safe UI rendering.');
