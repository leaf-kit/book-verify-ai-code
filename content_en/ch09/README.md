# Chapter 9 - Edges and off by one

`Part 4. Where values end` | **English** | [한국어](../../content/ch09/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> Branches counted and exceptions followed, so now we look at the values arriving on those branches.

## The stops in this chapter

| Stop | Title |
|---|---|
| 9.1 | Where to place edge values |
| 9.2 | Off by one |
| 9.3 | Building an edge table |

## The chapter in five lines

- Three values cover an edge. Just below, the edge itself, just above
- A slice stays quiet past the end. So a wrong value goes out looking plausible
- Code handling a length starts by asking what that length is the length of
- Settle four values per argument. Missing, one, edge, overflow
- An empty cell in the edge table is the question you send back

**What flips in the next chapter: the missing cell is the hardest. None is not a value, it is the mark of no value.**

## Words this chapter defines

| Word | What it means |
|---|---|
| edge value | the exact value at which a condition flips. inclusive means that value counts |
| end value | the smallest and largest values that can arrive |
| off by one | counting from a base that is one step out |
| inclusive and exclusive | whether the end value counts. Python slices exclude the end |
| edge table | a table settling in advance what values to feed each argument |
| overflow | very large, negative, or beyond what the type can hold |

## Somebody said it first

> "Beware of bugs in the above code. I have only proved it correct, not tried it" [established]  
> A note Donald Knuth left in 1977  
> Even the person who proved it writes that.  
> So there is no reason to skip feeding values in.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path35/got.py`](../../code_en/asis/path35/got.py)
- [`code_en/asis/path35/out-probe.txt`](../../code_en/asis/path35/out-probe.txt)
- [`code_en/reviewshop/paging.py`](../../code_en/reviewshop/paging.py)
- [`code_en/tests/test_paging.py`](../../code_en/tests/test_paging.py)

## Where this check is loose

- One, I said try three values per edge, and with four arguments the combinations grow quickly. You cannot try them all. I start with the argument that is most expensive when it fails. Instinct again.
- Two, off by one is less common in Python thanks to slices excluding the end. In another language it turns up more, so these examples may land less well.
- Three, I do not mean build the edge table every time. I build it for a function I am seeing fresh and skip it mentally on familiar code. I have missed things that way.

---

Previous [Chapter 8 Exceptions and early returns](../ch08/README.md) | [Full contents](../../README.en.md) | Next [Chapter 10 None, empty, and zero](../ch10/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
