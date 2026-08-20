<div align="center">

<img src="img/cover-front-en.png" width="360" alt="How to Verify AI-Written Code">

# How to Verify AI-Written Code

### Surviving as a reviewer, not a coder

61 verification checks to catch AI-generated Python before it reaches production


![PDF](https://img.shields.io/badge/PDF-377p-1f6f5c) ![checks](https://img.shields.io/badge/checks-61-2f6f9f) ![Python](https://img.shields.io/badge/Python-3.12-3776ab) ![examples](https://img.shields.io/badge/examples-93%20tests%20passing-4c9a2a) ![License](https://img.shields.io/badge/License-free%20with%20credit-888888)

**[Download the PDF](https://github.com/leaf-kit/book-verify-ai-code/releases/latest)** &nbsp;&middot;&nbsp; [한국어](README.md) &nbsp;&middot;&nbsp; [Chapters](#chapters) &nbsp;&middot;&nbsp; [Example code](code_en/)

</div>

---

An AI just handed you 200 lines. You read them and everything looks right. Do you merge?

This book is for the person who has thirty minutes to answer that.
One sentence, do not read the code, count the branches, unpacked into 61 verification checks.

The PDF is attached to [releases](https://github.com/leaf-kit/book-verify-ai-code/releases). This repository holds the per-chapter summaries and every example file.
The summary gives you the move. The book gives you the reason.

## What the book covers

| What | Where |
|---|---|
| Spotting the tells of AI-written code in thirty seconds | Ch. 1-3 |
| What separates a good result from a bad one, and how to ask | Ch. 4-6 |
| Counting branches and following exception paths | Ch. 7-8 |
| Boundary values, None, hidden state | Ch. 9-11 |
| Side effects, bloat, data structures, security, specs, structure, reading at scale | Ch. 12-18 |
| AI-written tests, reviewing with tools, trust grades, checks as code | Ch. 19-22 |

## Chapters


**Before we start**

- [Before we start](content_en/ch00/README.md)

**Part 1. What goes wrong**

- [Chapter 1. The tells of AI-written code](content_en/ch01/README.md) - 5 stops
- [Chapter 2. How people write, how AI writes](content_en/ch02/README.md) - 5 stops
- [Chapter 3. Practice at spotting tells](content_en/ch03/README.md) - 5 stops

**Part 2. Sorting the good from the bad**

- [Chapter 4. Good AI code and bad AI code](content_en/ch04/README.md) - 5 stops
- [Chapter 5. How to review](content_en/ch05/README.md) - 4 stops
- [Chapter 6. How to ask](content_en/ch06/README.md) - 4 stops

**Part 3. Paths**

- [Chapter 7. Counting branches](content_en/ch07/README.md) - 3 stops
- [Chapter 8. Exceptions and early returns](content_en/ch08/README.md) - 3 stops

**Part 4. Where values end**

- [Chapter 9. Edges and off by one](content_en/ch09/README.md) - 3 stops
- [Chapter 10. None, empty, and zero](content_en/ch10/README.md) - 3 stops
- [Chapter 11. Hidden state](content_en/ch11/README.md) - 3 stops

**Part 5. The wider view**

- [Chapter 12. Side effects and data flow](content_en/ch12/README.md) - 3 stops
- [Chapter 13. Bloat](content_en/ch13/README.md) - 4 stops
- [Chapter 14. Data structures and cost](content_en/ch14/README.md) - 3 stops
- [Chapter 15. Contracts and trust boundaries](content_en/ch15/README.md) - 4 stops
- [Chapter 16. Reviewing a spec file](content_en/ch16/README.md) - 5 stops
- [Chapter 17. Architecture calls](content_en/ch17/README.md) - 4 stops
- [Chapter 18. Reading somebody else's code at scale](content_en/ch18/README.md) - 3 stops

**Part 6. Automation and trust**

- [Chapter 19. Tests an AI wrote](content_en/ch19/README.md) - 3 stops
- [Chapter 20. Faster than the tool, helped by the tool](content_en/ch20/README.md) - 3 stops
- [Chapter 21. How far to trust it](content_en/ch21/README.md) - 5 stops
- [Chapter 22. Checks as code](content_en/ch22/README.md) - 4 stops

## Example code

The book does not invent a new example per chapter. One payments and refunds service grows across all twenty-two chapters.

- [`code_en/`](code_en/) - every file the English edition quotes. Comments in English
- [`code/`](code/) - the same code as quoted by the Korean edition. Comments in Korean

The two trees have identical line counts per file, because the book cites code by line number.

```bash
cd code_en
python3 -m pytest tests -q
```

When all 93 tests pass, every line of code printed in the book runs.

Each folder carries a README.md saying what is inside it and which stop uses it.

Everything under `asis/` is a real artifact from a coding agent, not bad code written to look bad.
Each folder holds the request (`ask.md`), the untouched reply (`got.py`), the date and attempt count (`note.md`),
the same reply with comments marking the defect (`marked.py`), and the fix (`fixed.py`).

## Get the PDF

**[Download the latest release](https://github.com/leaf-kit/book-verify-ai-code/releases/latest)**

| Edition | Pages | File |
|---|---|---|
| English | 377 | [`verify-ai-code-en`](https://github.com/leaf-kit/book-verify-ai-code/releases/latest) |
| 한국어 | 357 | [`verify-ai-code-ko`](https://github.com/leaf-kit/book-verify-ai-code/releases/latest) |

The version suffix is the build date, as in `verify-ai-code-en-v2026.08.20.pdf`.

Older editions stay up in the [release list](https://github.com/leaf-kit/book-verify-ai-code/releases), so a page number you cited keeps pointing at the same page.

The PDF is never committed to this repository. Stacking one per release makes the clone heavy for everyone.

## Corrections

This book earns trust by correcting itself, not by being right the first time.

- [Fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml) - a wrong year, figure, or claim about how code behaves
- [Refutation](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=02-refutation.yml) - you disagree with a verdict
- [Source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml) - established and received wisdom are mixed up
- [Link suggestion](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=04-link-suggestion.yml) - you know a better primary source

Every quotation, paper, and company practice cited in the book is listed in [SOURCES.en.md](SOURCES.en.md).
The book body prints no URLs, because a URL on paper dies in a few years. They live in [LINKS.md](LINKS.md) instead.

## License

The book may be redistributed for free. Copying, redistribution, printing, and use in classes or internal training are all allowed.
One condition: credit. Name the author (leaf meta) and the book title.

The Python code in `code/` and `code_en/` is looser still. Copy it straight into your company repository.

Details in [LICENSE](LICENSE).

## Author

leaf meta. Metacognition engineer. Someone who thinks about thinking.
