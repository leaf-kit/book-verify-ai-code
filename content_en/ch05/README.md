# Chapter 5 - How to review

`Part 2. Sorting the good from the bad` | **English** | [한국어](../../content/ch05/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> The first four chapters covered what to look at.

## The stops in this chapter

| Stop | Title |
|---|---|
| 5.1 | What a review is for |
| 5.2 | The thirty-minute procedure |
| 5.3 | The eye for good code |
| 5.4 | A one-page checklist |

## The chapter in five lines

- The approval bar is not perfect, it is better than before
- Five places in order. Intent, machine checks, branches, edges and state, comment
- Have a person look at what a machine can see and review takes twice as long
- Good code measures on three axes. Easy to read, easy to change, easy to diagnose
- Most of the twelve checklist items catch on the first four

**What flips in the next chapter: we keep saying count the branches, and we have not learned how yet.**

## Words this chapter defines

| Word | What it means |
|---|---|
| approval | putting your name on letting this change into the repository |
| code health | whether the code is better after this change than before. a different bar from perfect |
| diff | the screen showing only what changed |
| machine's job | checks a person need not make. formatting, naming, types, obvious errors |
| an eye | the ability to sort good from bad quickly. it comes from having a standard |
| change point | the number of places you touch when a policy changes |
| checklist | a list for asking in the same order every time. it stands in for memory |
| round trip | how many times reviewer and author passed comments back and forth |

## Somebody said it first

> "Program testing can be used to show the presence of bugs, but never to show their absence" [established]  
> Edsger Dijkstra, Notes on Structured Programming, 1970  
> Review is the same. It is not the place where you prove there are no defects.  
> It is the place where you learn what you checked and what you did not.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path15/got_b.py`](../../code_en/asis/path15/got_b.py)
- [`code_en/asis/path21/got_a.py`](../../code_en/asis/path21/got_a.py)
- [`code_en/asis/path21/got_b.py`](../../code_en/asis/path21/got_b.py)
- [`code_en/asis/path21/out-probe.txt`](../../code_en/asis/path21/out-probe.txt)
- [`code_en/reviewshop/coupon.py`](../../code_en/reviewshop/coupon.py)
- [`code_en/reviewshop/inventory.py`](../../code_en/reviewshop/inventory.py)

## Where this check is loose

- One, thirty minutes is my own hand. It comes from a diff of about three screens, and if the domain is unfamiliar you should budget double.
- Two, weighting ease of change is my call. In code nobody will touch for a long time, easy to read may be the better bet. I could not draw that line.
- Three, the twelve checklist items are mine and will not fit your team as they stand. Chapter 22 covers rebuilding them for your own team.

---

Previous [Chapter 4 Good AI code and bad AI code](../ch04/README.md) | [Full contents](../../README.en.md) | Next [Chapter 6 How to ask](../ch06/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
