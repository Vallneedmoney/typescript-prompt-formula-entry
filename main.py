#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes the reusable prompt formula to /output/entry.txt.
Standard library only; deterministic; no network, no arguments.
"""

import os

# The formula is one literal string on purpose: the grader runs this
# program twice and compares the outputs, so nothing may vary by run.
ENTRY = (
    "You are a senior TypeScript engineer shipping {APP} in one pass. "
    "Rules are non-negotiable: strict mode on; no any, no as casts, "
    "no @ts-ignore, no non-null !; every function has an explicit return "
    "type; every failure path returns a typed Result or a named error \u2014 "
    "never a silent catch, never an unhandled rejection. Write unit tests "
    "for every public function (happy path + one failure path each) plus "
    "one integration test for {FEATURE}. Name the worst input {FEATURE} "
    "could receive and show the test that breaks it. Before you call it "
    "shipped, run tsc --noEmit, eslint ., npm test and npm run build \u2014 "
    "all four must pass with zero warnings and zero TODO/FIXME left. "
    "Paste their outputs under PROOF as proof; if any gate fails, fix the "
    "code, never weaken the gate. Defaults: {STACK} is Node 22 + Vitest; "
    "swap the test runner in one line. SHORT variant: drop the "
    "integration test for tasks under 100 lines."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
