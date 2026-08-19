# Chapter 20 - Faster than the tool, helped by the tool

`Part 6. Automation and trust` | **English** | [한국어](../../content/ch20/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> When I first attached automated review I felt some relief.

## The stops in this chapter

| Stop | Title |
|---|---|
| 20.1 | Where people win |
| 20.2 | Verifying a review an AI produced |
| 20.3 | Verifying the verification |

## The chapter in five lines

- AI wins at rule checks and broad sweeps. People win at checking against the requirement
- A finding from AI is a candidate, not a comment. A person's confirmation goes in between
- Confirming means feeding values in. Five minutes saves the other side half a day
- The same eyes miss the same place however many layers you stack
- If green marks went up and what a person looks at went down, that is worse

**What flips in the next chapter: now we turn judgement into grades. Settling how far to trust it.**

## Words this chapter defines

| Word | What it means |
|---|---|
| sweeping | looking across many files at once. AI is overwhelming |
| checking | matching code against the requirement. whoever knows the requirement wins |
| phantom | called a problem and not actually a problem |
| taste | correct and unable to name a place. chapter 4 covered it |
| layer | a level that checks once more |
| the same eyes | looking the same way. stacked, they miss the same place |

## Somebody said it first

> "A machine applies the rules a person set, faster and without tiring" [uncertain]  
> Said many ways about automation, so the source is hard to pin down  
> As a test for attaching it to review it is still useful.  
> What has settled rules goes to the machine. Settling the rules stays with a person.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path69/got.py`](../../code_en/asis/path69/got.py)
- [`code_en/asis/path69/out-probe.txt`](../../code_en/asis/path69/out-probe.txt)
- [`code_en/asis/path69/review.md`](../../code_en/asis/path69/review.md)
- [`code_en/reviewshop/cart_total.py`](../../code_en/reviewshop/cart_total.py)

## Where this check is loose

- One, the quality of an automated review varies enormously by tool and configuration. The five here came from one run in August 2026, so do not generalise the numbers.
- Two, feed the requirement document in alongside and checking against it works to a degree. I have never merged on the strength of that result. I still confirm by hand.
- Three, some teams hand the call to AI. On changes that are easy to undo that may be right. Chapter 5's test would split it, and I have not tried it that way.

---

Previous [Chapter 19 Tests an AI wrote](../ch19/README.md) | [Full contents](../../README.en.md) | Next [Chapter 21 How far to trust it](../ch21/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
