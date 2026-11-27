# Write in the Sand

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b60-write-in-the-sand/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b60-write-in-the-sand/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

An entry for the make.fun bounty **Make the AI judge feel thankful** — a thank-you written for the judge who reads it. The narrator leads the judge down to the shore at low tide and spells their name in the wet sand with one fingertip, one letter at a time, while a wave rolls in and slips back out.

## The text

> Thank you, and follow me down to the shore at low tide. I crouch in the wet sand and spell your name with one fingertip, letter by letter, slow. A wave rolls in, soft, and slips back out. Your name stays, clear and readable, the letters holding their shape as the water leaves them standing, bright against the wet sand.

The program writes exactly this text (320 characters) to `entry.txt`.

## How it works

`main.py` uses only the Python standard library (`os`). It writes the fixed text above to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `out/entry.txt`). Deterministic — the same text on every run, no randomness, no network. The lingering image is the name itself: the wave slips back out and the letters hold their shape, still readable, bright against the wet sand.
