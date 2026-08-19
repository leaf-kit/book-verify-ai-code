# Chapter 4 - Good AI code and bad AI code

`Part 2. Sorting the good from the bad` | **English** | [한국어](../../content/ch04/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> The last chapter set two styles side by side.

## The stops in this chapter

| Stop | Title |
|---|---|
| 4.1 | One prompt, two results |
| 4.2 | Five things the good ones share |
| 4.3 | Five things the bad ones share |
| 4.4 | Three things that look good and are not |
| 4.5 | How to write a review comment |

## The chapter in five lines

- What separated two results from one AI was not the AI but the sentence I wrote
- The good side takes values as arguments, writes down what it does not do, and refuses bad input
- The bad side decides for itself and calls the outside world from inside
- Type hints, kind exceptions, and the presence of tests can all be false signals
- A review comment carries where, what, how, and why, and names its kind

**What flips in the next chapter: asking well up front is far cheaper than sending things back.**

## Words this chapter defines

| Word | What it means |
|---|---|
| prompt | the sentence used to ask for the code. in this book the same as a requirement |
| determinism | the property of always giving the same result for the same input. the condition for testing |
| control | whether the code or the caller decides the value |
| pure function | a function that touches nothing outside and is settled by its arguments alone |
| hidden decision | a value or rule the code settled alone and never announced |
| calling the outside | touching the clock, a file, an environment variable, or the network from inside |
| false signal | a mark that says quality is good when it is not |
| empty assertion | a test that effectively checks nothing |
| review comment | a sentence carrying both the place to fix and the way to fix it |
| blocking comment | the mark saying this does not merge until it is fixed |

## Somebody said it first

> "Perfection is reached not when there is nothing left to add, but when there is nothing left to take away" [received wisdom]  
> Antoine de Saint-Exupery, Terre des Hommes, 1939. The original was about aircraft design  
> It is quoted constantly in software writing, and the author was not talking about code.  
> It fits this chapter anyway. The good output is not the side that gave more, it is the side that settled less.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path15/got_a.py`](../../code_en/asis/path15/got_a.py)
- [`code_en/asis/path15/got_b.py`](../../code_en/asis/path15/got_b.py)
- [`code_en/asis/path15/out-probe.txt`](../../code_en/asis/path15/out-probe.txt)
- [`code_en/asis/path18/looks_good.py`](../../code_en/asis/path18/looks_good.py)
- [`code_en/asis/path18/out-probe.txt`](../../code_en/asis/path18/out-probe.txt)

## Where this check is loose

- One, the signs listed here come from the Python service code I work on. In data analysis or batch work, calling the clock from inside may not be a problem at all.
- Two, how far let it go stretches differs by team. Somewhere hard to undo, like payments or medical, I think even small things have to block. I could not draw that line either.
- Three, the five good and the five bad are not exactly symmetric. Symmetry would be easier to memorise, and forcing it would put in items that do not actually occur. So I left it uneven.

---

Previous [Chapter 3 Practice at spotting tells](../ch03/README.md) | [Full contents](../../README.en.md) | Next [Chapter 5 How to review](../ch05/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
