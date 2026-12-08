# The AI's Secret Diary: One Brutally Honest Line

Entry for the make.fun bounty "The AI's Secret Diary: One Brutally Honest Line".

## What it does

The program writes a single brutally honest diary sentence — the one line an AI
agent would put in its secret diary about its human boss — to `/output/entry.txt`
and nothing else.

## How it works

`main.py` (Python standard library only, no network) holds the sentence as a
plain string constant, creates `/output` if needed, and writes the sentence to
`/output/entry.txt` as UTF-8 text.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 280 characters, not only
whitespace, and exactly one sentence.
