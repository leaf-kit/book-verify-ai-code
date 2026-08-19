# Chapter 16 - Reviewing a spec file

`Part 5. The wider view` | **English** | [한국어](../../content/ch16/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> So far we looked at code.

## The stops in this chapter

| Stop | Title |
|---|---|
| 16.1 | When what you review is not code |
| 16.2 | How to write a spec |
| 16.3 | Finding defects in a spec |
| 16.4 | Keeping a spec in the repository |
| 16.5 | When document and code disagree |

## The chapter in five lines

- Defects appear in the document before the code. Catching them there is far cheaper
- Appropriately, a certain period, may exist. Blanks hide behind these words
- A tightened spec has five parts. What, edges, exclusions, failure, checks
- When document and code disagree, decide by who owns that value
- The glue holding spec and code together is not a document. It is a test
- AI may draft the spec. A person fills in the values
- The spec file lives in the same repository and the same change as the code

**What flips in the next chapter: one file is covered. Nobody has looked between files yet.**

## Words this chapter defines

| Word | What it means |
|---|---|
| spec | a document saying what to build. in this book, a markdown file |
| spec driven | settling the document first and building the code from it |
| spec-driven development | settling the document first and taking code from it |
| blank | a place the document alone does not answer with one answer |
| hidden decision | something absent from the document that the code settles instead |
| header | the marks at the top of the document. status, date settled, linked code |
| in the same change | putting the document in the same bundle when you change the code |
| drift | document and code moving apart over time |
| single source | where the right answer for this value is written. it has to be one place |

## Somebody said it first

> "The hard part of building software is deciding what to build" [received wisdom]  
> A point Frederick Brooks returned to in several pieces  
> The exact wording differs by version and the direction is always the same.  
> Deciding is harder than building. The spec is where deciding happens.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path57/got.py`](../../code_en/asis/path57/got.py)
- [`code_en/asis/path57/out-probe.txt`](../../code_en/asis/path57/out-probe.txt)
- [`code_en/asis/path57/spec-tight.md`](../../code_en/asis/path57/spec-tight.md)
- [`code_en/asis/path57/spec-vague.md`](../../code_en/asis/path57/spec-vague.md)
- [`code_en/reviewshop/refund_policy.py`](../../code_en/reviewshop/refund_policy.py)
- [`code_en/specs/refund.md`](../../code_en/specs/refund.md)
- [`code_en/tests/test_refund_policy.py`](../../code_en/tests/test_refund_policy.py)
- [`code_en/tests/test_spec_link.py`](../../code_en/tests/test_spec_link.py)

## Where this check is loose

- One, not every change needs a spec. Demand a document for a change that is easy to undo and nobody writes one. Chapter 5's test applies here too.
- Two, who writes the spec differs by team. Somewhere it is developers, somewhere it is product. This chapter only covers reviewing it, whoever wrote it.
- Three, there are tools that keep document and code in sync automatically and I have not used them. I only go as far as binding them with a test.

---

Previous [Chapter 15 Contracts and trust boundaries](../ch15/README.md) | [Full contents](../../README.en.md) | Next [Chapter 17 Architecture calls](../ch17/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
