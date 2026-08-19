# Chapter 17 - Architecture calls

`Part 5. The wider view` | **English** | [한국어](../../content/ch17/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> One file is covered.

## The stops in this chapter

| Stop | Title |
|---|---|
| 17.1 | Good inside one file, blind between files |
| 17.2 | Where to draw a boundary |
| 17.3 | Decisions you can undo and decisions you cannot |
| 17.4 | Reading the folder shape |

## The chapter in five lines

- AI sees only what it was shown. A mismatch between files passes review twice
- The same value in two places will differ eventually
- A boundary groups things that change together. Two axes means two divisions
- A file growing large is not a reason to split it. Size is a result, not a test
- Decisions you can undo get a short remark, decisions you cannot get another reviewer
- A folder is not a category. It is a list of things opened together
- Where a new file belongs is decided by the file it will next be opened with

**What flips in the next chapter: so far it was our repository. An unfamiliar one is read differently.**

## Words this chapter defines

| Word | What it means |
|---|---|
| drift | the same rule scattered in several places and diverging |
| single source | the one place the right answer for a value is written. everything else reads it |
| boundary | the line dividing files or modules |
| axis of change | what changes together when something changes. cut on this axis and fewer places move |
| reversible decision | one that costs little to change later |
| one-way door | a decision you cannot come back through. storage formats and public contracts are the classics |
| divided by layer | folders split by kind of work. screen, service, store |
| divided by axis | grouped by what changes together. refunds, shipping, coupons |

## Somebody said it first

> "Organizations which design systems are constrained to produce designs which are copies of the communication structures of these organizations" [established]  
> Melvin Conway, from a 1968 paper  
> Look at how the files divide and you can see who talked to whom.  
> The order API and the cart page drifting apart came from the same thing.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path60/cart_page.py`](../../code_en/asis/path60/cart_page.py)
- [`code_en/asis/path60/order_api.py`](../../code_en/asis/path60/order_api.py)
- [`code_en/asis/path60/out-probe.txt`](../../code_en/asis/path60/out-probe.txt)
- [`code_en/reviewshop/policy.py`](../../code_en/reviewshop/policy.py)
- [`code_en/reviewshop/shipping_fee.py`](../../code_en/reviewshop/shipping_fee.py)

## Where this check is loose

- One, this chapter does not teach structural design. Only recognising it in review. Design belongs to other books, and a few are listed in the appendix.
- Two, the threshold of two files to touch is instinct. In a codebase with many layers three or four may be normal.
- Three, whether something can be undone is not always clear. Storage formats can be migrated and public APIs can be versioned. It is a question of cost, and I get it wrong regularly.

---

Previous [Chapter 16 Reviewing a spec file](../ch16/README.md) | [Full contents](../../README.en.md) | Next [Chapter 18 Reading somebody else's code at scale](../ch18/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
