# Chapter 21 - How far to trust it

`Part 6. Automation and trust` | **English** | [한국어](../../content/ch21/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> Only this chapter sits differently.

## The stops in this chapter

| Stop | Title |
|---|---|
| 21.1 | Three zones of judgement |
| 21.2 | Trust is a grade, not a feeling |
| 21.3 | What the receiving side does |
| 21.4 | The unit you push |
| 21.5 | The team's trust agreement |

## The chapter in five lines

- Judgement splits three ways. Hand over, share, keep
- Trust is a grade. As is, with tests, rewrite
- A grade attaches to what I have to do, not to the code
- Five lines before pushing. Branches, calling twice, edges, unrequested, intent in one sentence
- One bundle goes into one sentence and fits three screens
- Whoever presses merge owns it. So the call is theirs

**What flips in the next chapter: everything a person has been doing moves into the repository.**

## Words this chapter defines

| Word | What it means |
|---|---|
| hand-over zone | the answer is settled and the work repeats |
| people-only zone | settling values. work where your name is on it when it is wrong |
| grade | a level settled in advance for how much to touch this code |
| promotion | raising a grade by adding tests or writing the edges down |
| self review | looking at your own change before pushing it |
| round trip | how many times reviewer and author passed comments back and forth |
| push unit | the bundle of changes you request review on at once |
| mixed change | different purposes gathered into one bundle |
| agreement | the standard a team settled in advance. one page is enough |
| responsibility | where your name sits when something breaks |

## Somebody said it first

> "Trust, but verify" [received wisdom]  
> A Russian proverb made famous when Ronald Reagan quoted it  
> It came from arms control talks, so the context is not code.  
> It fits this chapter anyway. Trusting and checking are not opposites.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path15/got_b.py`](../../code_en/asis/path15/got_b.py)
- [`code_en/asis/path72/out-selfcheck.txt`](../../code_en/asis/path72/out-selfcheck.txt)
- [`code_en/reviewshop/cart_total.py`](../../code_en/reviewshop/cart_total.py)
- [`code_en/selfcheck.py`](../../code_en/selfcheck.py)
- [`code_en/tests/test_delivery.py`](../../code_en/tests/test_delivery.py)

## Where this check is loose

- One, the three grades come from my team. Somewhere regulated may need finer divisions. Past four, nobody used them.
- Two, the push description format differs by team. Mine is four lines, and I have seen three work. The line about what was not done earns its place everywhere.
- Three, responsibility resting with whoever merged is my position. Some teams put it on the author. Either way, all I will say is that **settling it** is what matters.

---

Previous [Chapter 20 Faster than the tool, helped by the tool](../ch20/README.md) | [Full contents](../../README.en.md) | Next [Chapter 22 Checks as code](../ch22/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
