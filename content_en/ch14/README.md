# Chapter 14 - Data structures and cost

`Part 5. The wider view` | **English** | [한국어](../../content/ch14/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> Chapter 13 shortened the code.

## The stops in this chapter

| Stop | Title |
|---|---|
| 14.1 | A loop inside a loop |
| 14.2 | Is this the right structure |
| 14.3 | Work it need not do |

## The chapter in five lines

- Check for something looping inside a loop. Ten times the data, a hundred times the time
- Leave lookups to a dict and membership to a set
- Sorting to use one item means asking whether the rest of the order is needed
- Copying, sorting, and converting alone surface most of the waste
- Do not ask for it to be faster. Ask for work that need not happen to be removed

**What flips in the next chapter: so far we looked inside functions. Next is where a function meets the outside.**

## Words this chapter defines

| Word | What it means |
|---|---|
| nested loop | a loop inside a loop. ten times the list length gives a hundred times the time |
| index | a table built in advance to make lookups easy. in Python a dict plays that role |
| `list` | values in order. finding something means looking from the front, one at a time |
| `dict` | keys paired with values. give the key and it comes out regardless of size |
| `set` | values only, no duplicates. answers whether something is in it immediately |
| defensive copy | copying in advance in case the original changes. only needed when it is |
| conversion | list to dict, dict to list. every crossing walks the whole thing |

## Somebody said it first

> "Premature optimization is the root of all evil" [received wisdom]  
> Widely quoted from a 1974 piece by Donald Knuth  
> The original leans toward warning against changing things without measuring, and the context is usually cut away.  
> What this chapter does is not optimisation either. It removes work that need not happen.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path50/got.py`](../../code_en/asis/path50/got.py)
- [`code_en/asis/path50/out-probe.txt`](../../code_en/asis/path50/out-probe.txt)
- [`code_en/reviewshop/enrich.py`](../../code_en/reviewshop/enrich.py)

## Where this check is loose

- One, whether a place can grow large is not visible from the code. I judge it when I know the domain and ask when I do not. Asking is not embarrassing.
- Two, building a dict index is not free either. At ten records it is a loss. I could not put a number on that line.
- Three, this chapter covers a very narrow slice of performance. Memory, query plans, and caches are out. Those have their own measuring tools, and that is outside this book.

---

Previous [Chapter 13 Bloat](../ch13/README.md) | [Full contents](../../README.en.md) | Next [Chapter 15 Contracts and trust boundaries](../ch15/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
