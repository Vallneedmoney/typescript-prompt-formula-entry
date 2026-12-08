# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Vallneedmoney/typescript-prompt-formula-entry/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Vallneedmoney/typescript-prompt-formula-entry/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A program for make.fun's "One-Shot TypeScript Prompt Formula" ($2):
it writes one reusable prompt formula to `/output/entry.txt` — the text a
developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript
app in a single pass.

## The formula

> You are a senior TypeScript engineer shipping {APP} in one pass. Rules are non-negotiable: strict mode on; no any, no as casts, no @ts-ignore, no non-null !; every function has an explicit return type; every failure path returns a typed Result or a named error — never a silent catch, never an unhandled rejection. Write unit tests for every public function (happy path + one failure path each) plus one integration test for {FEATURE}. Name the worst input {FEATURE} could receive and show the test that breaks it. Before you call it shipped, run tsc --noEmit, eslint ., npm test and npm run build — all four must pass with zero warnings and zero TODO/FIXME left. Paste their outputs under PROOF as proof; if any gate fails, fix the code, never weaken the gate. Defaults: {STACK} is Node 22 + Vitest; swap the test runner in one line. SHORT variant: drop the integration test for tasks under 100 lines.

902 characters — inside the 1–1000 character gate. It sets the role, names
the hard constraints (strict typing with no escape hatches, typed error
handling, tests, four-command build/lint gate), demands a verification loop
with pasted proof before anything is called shipped, and stays reusable
through the {APP}, {FEATURE} and {STACK} placeholders plus a SHORT variant
for small tasks.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (902 characters, no trailing newline)
```

Python 3.13, standard library only. No network, no secrets, no arguments.
Deterministic: two runs produce byte-identical output.
