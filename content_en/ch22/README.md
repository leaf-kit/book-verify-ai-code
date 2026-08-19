# Chapter 22 - Checks as code

`Part 6. Automation and trust` | **English** | [한국어](../../content/ch22/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> The last chapter.

## The stops in this chapter

| Stop | Title |
|---|---|
| 22.1 | Planting rules in the repository |
| 22.2 | The order in CI |
| 22.3 | What to measure and what not to |
| 22.4 | Your own checklist |

## The chapter in five lines

- Made the same remark three times and it goes into the repository
- A guidance file gives it before writing, a hook tells you before pushing
- Cheap checks first, people last
- Numbers attach to the flow, not to a person
- A checklist spends its space on what cannot be undone
- Fold sixty-one lines into your team's seven
- That is as far as this goes. The rest continues in your own repository.

## Words this chapter defines

| Word | What it means |
|---|---|
| guidance file | the rules document an AI reads before writing code |
| hook | a check wired into commit or push that runs automatically |
| CI | where a server automatically takes pushed code and checks it |
| fail fast | stopping at the first failure instead of running the later checks |
| metric | measuring a team's state as a number |
| gaming | making the number look good instead of doing the work |
| checklist | the list you work through in order while reviewing |
| folding | deleting the lines your team does not use, to make it short |

## Somebody said it first

> "Automate what you can, and use people for what is left" [received wisdom]  
> The gist of what Martin Fowler wrote about continuous integration  
> The original is about builds, so the context differs from review.  
> The order is the same. Machine first, person last.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/AGENTS.md`](../../code_en/AGENTS.md)
- [`code_en/asis/path78/out-order.txt`](../../code_en/asis/path78/out-order.txt)
- [`code_en/asis/path79/out-metrics.txt`](../../code_en/asis/path79/out-metrics.txt)
- [`code_en/ci/gate_order.py`](../../code_en/ci/gate_order.py)
- [`code_en/hooks/pre_commit.py`](../../code_en/hooks/pre_commit.py)
- [`code_en/metrics/roundtrips.py`](../../code_en/metrics/roundtrips.py)
- [`code_en/reviewshop/refund.py`](../../code_en/reviewshop/refund.py)

## Where this check is loose

- One, I hold a strong position on metrics. I am against per-person numbers, and I have seen teams run well on them. My experience may be narrow.
- Two, how far to grow the automated checks depends on team size. Attach ten checks to a team of three and they spend their time fixing checks.
- Three, the seven lines are my team's. Somewhere regulated needs far more, and there the answer is not shortening it but **splitting who reads which line**.

---

Previous [Chapter 21 How far to trust it](../ch21/README.md) | [Full contents](../../README.en.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
