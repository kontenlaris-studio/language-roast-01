#!/usr/bin/env python3
"""One-Line Language Roast - make.fun entry.

One line, at most 160 characters, roasting a programming language of the
entrant's choice. The brief weighs, in order: the laugh first, then
freshness, then how true the jab is to the language people actually write.

The line roasts TypeScript:

    TypeScript caught 300 type errors, then I typed 'any' once and it
    waved all 300 through.

Why it fits: the joke is built on the one real mechanism every TypeScript
programmer has actually used - `any` opts a value out of type checking
entirely, so the famously strict checker waves everything through the
moment you type those three letters. One scene (the checker working hard,
then surrendering), one hyper-specific number (300 errors, all 300 waved
through), and the punch lands in the final clause. The `any` escape hatch
is also the fresher target: most TypeScript roasts recycle JavaScript's
old coercion jokes, while this one jabs at the safety net itself.
"""
import os

LINE = "TypeScript caught 300 type errors, then I typed 'any' once and it waved all 300 through."
# Why it fits: TypeScript's whole pitch is catching type errors before
# runtime, and `any` is the sanctioned trapdoor that switches all of it
# off. The checker does the work - 300 errors found - and then one word
# undoes every one of them. That reversal is the laugh, and it is exactly
# how the language behaves: an `any` value flows through assignments and
# calls with no complaints at all.


def main():
    # The brief caps the line at 160 characters; fail loudly rather than
    # ship an over-long entry.
    assert len(LINE) <= 160, f"line is {len(LINE)} chars, cap is 160"
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
