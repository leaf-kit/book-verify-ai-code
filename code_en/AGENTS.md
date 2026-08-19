# Writing code in this repository

Only what has come up in review more than three times. One in, one out.

- Handle money with `Decimal`. Never count money with `float`.
- Absence is `None` and nothing else. No empty string, no `-1` standing in for it.
- Do not catch every exception at once. If you catch, record what you did.
- Write whether an edge is inclusive or exclusive into both the code and the test.
- Do not invent default values. Ask about anything that still needs deciding.
- Do not add settings, arguments, or future-proofing nobody asked for.
- Keep a function inside one screen. Split it when it grows past that.
- Write the failing test first.
- One change carries one purpose.
- No line goes past 88 columns.
