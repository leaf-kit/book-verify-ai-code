# Chapter 7 - Counting branches

`Part 3. Paths` | **English** | [한국어](../../content/ch07/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> Part three starts here.

## The stops in this chapter

| Stop | Title |
|---|---|
| 7.1 | Counting branches |
| 7.2 | Hidden branches |
| 7.3 | Three paths through a loop |

## The chapter in five lines

- Once you count branches, count combinations. That gap is what nobody walked
- `else` is a branch with no name. The first place to ask about
- `and`, `or`, and defaults make branches you cannot see on screen
- One default is one branch, and that branch usually has no test
- Split a loop into zero times, once, and many times

**What flips in the next chapter: everything counted so far is the normal path. Exceptions are branches too.**

## Words this chapter defines

| Word | What it means |
|---|---|
| branch | the fork a conditional makes. one branch is one path |
| combination | three bool arguments give eight combinations. combinations usually outnumber branches |
| short circuit | `and` skips the right side when the left is false, `or` skips it when the left is true |
| hidden branch | a place that really forks without being written as a conditional |
| empty list | the case where the loop never runs. the most commonly missed place |
| accumulator | a value made before the loop and filled inside. skip the loop and its starting value goes out |

## Somebody said it first

> "Simplicity is a prerequisite for reliability" [received wisdom]  
> A line Edsger Dijkstra returned to in several pieces of writing  
> Few branches can be counted, and what can be counted can be checked.  
> At twenty branches you give up before you start.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path29/got.py`](../../code_en/asis/path29/got.py)
- [`code_en/asis/path29/out-probe.txt`](../../code_en/asis/path29/out-probe.txt)
- [`code_en/reviewshop/order.py`](../../code_en/reviewshop/order.py)

## Where this check is loose

- One, the counting recipe only works at a size you can count by hand. Past two hundred lines you have to attach a tool, and I could not put a number on that line.
- Two, counting every combination does not mean writing a test per combination. Impossible combinations get blocked at the door, and then one test is enough.
- Three, some teams manage cyclomatic complexity as a number and I never have. I hear that making the number a target pushes branches out of the function instead.

---

Previous [Chapter 6 How to ask](../ch06/README.md) | [Full contents](../../README.en.md) | Next [Chapter 8 Exceptions and early returns](../ch08/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
