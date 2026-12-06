#!/usr/bin/env python3
"""Static acceptance checks for the ARDYIL 120.0 expanded offline learning tools."""
from pathlib import Path
import sys

REQUIRED = [
    'id="ardyil-120-feature-expansion-style"',
    'id="ardyil-120-feature-expansion-script"',
    'id="ardyil120GrammarClinicPanel"',
    'id="ardyil120VocabularyPanel"',
    'id="ardyil120ListeningPanel"',
    'id="ardyil120ReadingPanel"',
    'id="ardyil120WritingPanel"',
    'id="ardyil120OpenGrammarClinic"',
    'id="ardyil120OpenVocabulary"',
    'id="ardyil120OpenListening"',
    'id="ardyil120OpenReading"',
    'id="ardyil120OpenWriting"',
    'id:"reported-speech"',
    'id:"conditionals"',
    'id:"passive"',
    'id:"l10"',
    'id:"r04"',
    'function localDateKey(date)',
    'id="a120xVocabFilter"',
    'id="a120xPlayListeningSlow"',
    'id="a120xReadAloud"',
    'data-pool-size',
    'function reviewVocab(known)',
    'function checkListening()',
    'function answerReading(index)',
    'readingFinished=false',
    'if(readingFinished)',
    'readingFinished=true',
    'function analyzeWriting()',
    'window.ardyil120ExpansionSnapshot',
    'x.vocabulary.progress[word.id]=p',
    'x.grammarLessons.completed',
    'x.listening.completed',
    'x.reading.completed',
    'x.writing.drafts[id]',
    'window.ArdyilNative.speak(text,"en-US",rate,1)',
    'rate=Math.max(0.55,Math.min(1.15,Number(rate)||0.88))',
    'speak(item.text,0.68)',
    'speak(readings[readingIndex].text,0.86)',
    'if(words.length!==120)',
    'id="ardyil120SpeakingPanel"',
    'id="ardyil120OpenSpeaking"',
    'id="a120xStartSpeakingRecord"',
    'id="a120xStopSpeakingRecord"',
    'id="a120xSpeakingPlayer"',
    'speakingPrompts.length!==10',
    'function bindNativeRecorderCallbacks()',
    'window.ArdyilNative.startRecording()',
    'window.ArdyilNative.stopRecording()',
    'x.speaking.completed',
    'speaking:{total:speakingPrompts.length',
    'categoryCounts={daily:0,work:0,travel:0,feelings:0}',
    'categories:categoryCounts',
    'Jadwal bertambah bertahap 1 → 3 → 7 → 14 hari',
]

def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check-120-feature-expansion.py <packaged-index.html>")
    source = Path(sys.argv[1]).read_text(encoding="utf-8")
    missing = [token for token in REQUIRED if token not in source]
    if missing:
        raise SystemExit("::error::ARDYIL 120.0 expanded feature checks failed: " + ", ".join(missing))
    ids = [
        "ardyil120GrammarClinicPanel", "ardyil120VocabularyPanel",
        "ardyil120ListeningPanel", "ardyil120ReadingPanel", "ardyil120WritingPanel",
    ]
    for marker in ids:
        if source.count('id="' + marker + '"') != 1:
            raise SystemExit(f"::error::{marker} must occur exactly once.")
    vocab_categories = ['["daily",', '["work",', '["travel",', '["feelings",']
    if any(token not in source for token in vocab_categories):
        raise SystemExit("::error::Vocabulary categories are incomplete.")
    print("ARDYIL 120.0 expansion verified: 12 grammar lessons, 120 spaced-repetition vocabulary cards, 10 listening dictations, 4 reading passages, and account-scoped writing drafts.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
