#!/usr/bin/env node
'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const htmlPath = process.argv[2];
if (!htmlPath) throw new Error('Usage: node scripts/test-placement-assessment.js <ardyil-html>');
const html = fs.readFileSync(htmlPath, 'utf8');

const start = html.indexOf('const legacyPlacementQuestionsV1=[');
const end = html.indexOf('function getSavedPlacementAssessment()', start);
assert.ok(start >= 0 && end > start, 'Placement banks and normalizers must be present.');

const source = html.slice(start, end);
const sandbox = {};
vm.runInNewContext(
  source + '\nglobalThis.__api = { legacyPlacementQuestionsV1, placementQuestions, placementLevelFromScores, placementFocusStage, placementRecommendationId, normalizePlacementAssessment };',
  sandbox,
  { timeout: 2000 }
);
const api = sandbox.__api;

assert.equal(api.legacyPlacementQuestionsV1.length, 12, 'The original 12-question bank must remain available for saved students.');
assert.equal(api.placementQuestions.length, 24, 'The new diagnostic must contain 24 questions.');
assert.deepEqual(
  Array.from(new Set(api.placementQuestions.map(q => q.stage))),
  ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']
);
for (const stage of ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']) {
  assert.equal(api.placementQuestions.filter(q => q.stage === stage).length, 4, stage + ' must contain exactly four questions.');
}
assert.equal(new Set(api.placementQuestions.map(q => q.id)).size, 24, 'All placement question IDs must be unique.');

const completedAt = '2026-12-05T10:00:00.000Z';
const fullyCorrect = api.placementQuestions.map(q => ({ id: q.id, selected: q.answer }));
const c2 = api.normalizePlacementAssessment({ version: 2, completedAt, answers: fullyCorrect });
assert.ok(c2, 'A complete version-2 placement attempt must normalize.');
assert.equal(c2.level, 'C2');
assert.equal(c2.score, 24);
assert.equal(c2.total, 24);
assert.equal(c2.version, 2);
assert.equal(c2.recommendedLessonId, 'l50');

const b1StarterAnswers = api.placementQuestions.map(q => ({ id: q.id, selected: q.answer }));
b1StarterAnswers[12] = { id: api.placementQuestions[12].id, selected: 1 };
b1StarterAnswers[13] = { id: api.placementQuestions[13].id, selected: 1 };
b1StarterAnswers[14] = { id: api.placementQuestions[14].id, selected: 0 };
b1StarterAnswers[15] = { id: api.placementQuestions[15].id, selected: 0 };
const b1Starter = api.normalizePlacementAssessment({ version: 2, completedAt, answers: b1StarterAnswers });
assert.equal(b1Starter.level, 'B1', 'A learner who meets B1 but not B2 should start at the B1 band.');
assert.equal(b1Starter.recommendedLessonId, 'l43', 'The first missed B2 diagnostic item should recommend its mapped foundation lesson.');

const c1 = api.placementLevelFromScores({ A1: 4, A2: 4, B1: 4, B2: 4, C1: 4, C2: 2 });
const b2 = api.placementLevelFromScores({ A1: 4, A2: 4, B1: 4, B2: 4, C1: 2, C2: 4 });
const b1 = api.placementLevelFromScores({ A1: 4, A2: 4, B1: 4, B2: 2, C1: 4, C2: 4 });
const a2 = api.placementLevelFromScores({ A1: 4, A2: 4, B1: 2, B2: 4, C1: 4, C2: 4 });
const a1 = api.placementLevelFromScores({ A1: 4, A2: 2, B1: 4, B2: 4, C1: 4, C2: 4 });
assert.deepEqual([c1, b2, b1, a2, a1], ['C1', 'B2', 'B1', 'A2', 'A1']);

const legacyAnswers = api.legacyPlacementQuestionsV1.map(q => ({ id: q.id, selected: q.answer }));
const legacy = api.normalizePlacementAssessment({ version: 1, completedAt, answers: legacyAnswers });
assert.ok(legacy, 'Existing version-1 accounts must retain their old placement results.');
assert.equal(legacy.version, 1);
assert.equal(legacy.level, 'B1');
assert.equal(legacy.score, 12);
assert.equal(legacy.total, 12);

assert.equal(api.normalizePlacementAssessment({ version: 3, completedAt, answers: fullyCorrect }), null, 'Unknown assessment versions must be rejected.');
assert.equal(api.normalizePlacementAssessment({ version: 2, completedAt, answers: fullyCorrect.slice(1) }), null, 'Incomplete attempts must not be saved.');
const duplicate = fullyCorrect.slice();
duplicate[1] = { ...duplicate[1], id: duplicate[0].id };
assert.equal(api.normalizePlacementAssessment({ version: 2, completedAt, answers: duplicate }), null, 'Duplicate IDs must be rejected.');
const invalidChoice = fullyCorrect.slice();
invalidChoice[0] = { ...invalidChoice[0], selected: 99 };
assert.equal(api.normalizePlacementAssessment({ version: 2, completedAt, answers: invalidChoice }), null, 'Out-of-range answers must be rejected.');

assert.ok(html.includes('dari 24 soal grammar, struktur, dan nuansa bahasa tertulis'), 'The diagnostic limits must be disclosed.');
assert.ok(html.includes('bukan sertifikasi CEFR resmi'), 'The UI must not claim official CEFR certification.');
assert.ok(html.includes('Tes 24 soal tertulis A1–C2'), 'The entry screen must state the new assessment scope.');

console.log('ARDYIL placement diagnostic PASS: 24 questions across A1-C2, stage progression, invalid-input rejection, and version-1 student-result compatibility.');
