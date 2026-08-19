# Chapter 11 - Hidden state

`Part 4. Where values end` | **English** | [한국어](../../content/ch11/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> Values are covered.

## The stops in this chapter

| Stop | Title |
|---|---|
| 11.1 | Call it twice |
| 11.2 | Aliases and shallow copies |
| 11.3 | Globals, class variables, caches |

## The chapter in five lines

- Call it twice with the same arguments. A different result means state somewhere
- A mutable default is made once at definition and every call shares it
- `copy` copies the surface. The inner dict is the same one
- Find a value living outside the function and ask when it gets cleared
- The defects here sit where the docstring and the code disagree

**What flips in the next chapter: state has been in memory so far. Once it leaves, undoing gets harder.**

## Words this chapter defines

| Word | What it means |
|---|---|
| state | a value that survives outside the function and affects the next call |
| idempotent | the property that any number of calls gives the same result as one |
| alias | two names pointing at one thing |
| shallow copy | a copy that builds a new surface and points at the original inside |
| global | a value at module level. it survives as long as the process does |
| cache | stored results. change the source and the cache does not change |

## Somebody said it first

> "Explicit is better than implicit" [established]  
> Tim Peters, the Zen of Python  
> Hidden state is implicitness at its extreme. It is written nowhere in the code.  
> So reading does not catch it. Calling it does.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path41/got.py`](../../code_en/asis/path41/got.py)
- [`code_en/asis/path41/out-probe.txt`](../../code_en/asis/path41/out-probe.txt)
- [`code_en/reviewshop/cart.py`](../../code_en/reviewshop/cart.py)

## Where this check is loose

- One, calling twice does not work everywhere. Code whose side effects land outside really does run twice. Then you look at it chapter 12's way.
- Two, a deep copy is not always the answer. Deep copying large data every time is slow. How far to copy depends on the size, and I could not draw that line.
- Three, this book does not cover when to clear a cache. The answer differs by domain, so I get as far as saying ask.

---

Previous [Chapter 10 None, empty, and zero](../ch10/README.md) | [Full contents](../../README.en.md) | Next [Chapter 12 Side effects and data flow](../ch12/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
