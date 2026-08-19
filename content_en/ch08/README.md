# Chapter 8 - Exceptions and early returns

`Part 3. Paths` | **English** | [한국어](../../content/ch08/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> The last chapter counted the normal branches.

## The stops in this chapter

| Stop | Title |
|---|---|
| 8.1 | Several returns mean several contracts |
| 8.2 | An exception is a branch |
| 8.3 | What is left behind |

## The chapter in five lines

- Success values and failure values leaving by the same door means the caller cannot tell them apart
- Raise failures and split them by kind. A refusal and an error are different
- Wrap `try` widely and you lose where it broke
- What is left after an exception only shows once you make it fail
- Gather the checks at the front and push writes to the back and there is nothing to roll back

**What flips in the next chapter: every branch counted, and we have not looked at where the values end.**

## Words this chapter defines

| Word | What it means |
|---|---|
| contract | the promise about what this function takes and what it returns |
| return kind | success value, failure value, exception. mix the three and the caller has to sort them |
| swallow | catching an exception and telling nobody |
| catch scope | the lines a `try` wraps. the wider it is, the less you know what you caught |
| partial failure | several stages where the early ones ran and the later ones did not |
| rollback | putting the earlier stages back. skip it and half remains |

## Somebody said it first

> "Errors should never pass silently. Unless explicitly silenced" [established]  
> Tim Peters, from the Zen of Python  
> `except Exception` is not explicit silencing.  
> It is a state of not knowing what you are silencing.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path32/got.py`](../../code_en/asis/path32/got.py)
- [`code_en/asis/path32/out-probe.txt`](../../code_en/asis/path32/out-probe.txt)
- [`code_en/reviewshop/checkout.py`](../../code_en/reviewshop/checkout.py)

## Where this check is loose

- One, gathering checks at the front only works while checks are cheap. If the check itself calls the outside world you cannot order it that way.
- Two, I said split exceptions by kind and never settled how many. I split only what the caller will handle differently. That test is instinct too.
- Three, this book does not go deep on cases that genuinely need rollback. Moving into distributed transactions leaves the scope of this book, so I stopped at reordering.

---

Previous [Chapter 7 Counting branches](../ch07/README.md) | [Full contents](../../README.en.md) | Next [Chapter 9 Edges and off by one](../ch09/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
