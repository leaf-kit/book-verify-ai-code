# Chapter 15 - Contracts and trust boundaries

`Part 5. The wider view` | **English** | [한국어](../../content/ch15/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> So far we looked inside functions.

## The stops in this chapter

| Stop | Title |
|---|---|
| 15.1 | The promise a signature makes |
| 15.2 | Who supplies this input |
| 15.3 | How to see whether code is safe |
| 15.4 | Missing packages and stale versions |

## The chapter in five lines

- A type hint is a promise, not a check. The checking is done by a tool in CI
- Trace a value back to its source and the boundary appears. Check once, there
- Count the places a value becomes a command. Queries, shells, paths, eval
- A secret that got into the code does not get deleted. It gets reissued
- Look up an unfamiliar package name before installing it

**What flips in the next chapter: the code is covered, and we have not looked at the document that made it.**

## Words this chapter defines

| Word | What it means |
|---|---|
| contract | the promise about what this function takes and returns |
| a lying type | a hint is written and something else actually comes out |
| trust boundary | the line where values from outside meet values made inside |
| check point | once, at that line. do it again inside and it becomes chapter 13's defensive code |
| injection | something entered as a value becoming the grammar of a command or query |
| secret | API keys, passwords, tokens. in the code they stay in the history forever |
| missing package | a plausible name that does not exist. an invented name |
| supply chain | the road by which code we never wrote enters our program |

## Somebody said it first

> "Be conservative in what you send, be liberal in what you accept" [received wisdom]  
> A principle John Postel wrote into a standards document around 1980  
> There is now plenty of argument that being liberal in what you accept is what causes incidents.  
> So this book narrows what it accepts, and keeps that line in one place.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path53/got.py`](../../code_en/asis/path53/got.py)
- [`code_en/asis/path53/out-probe.txt`](../../code_en/asis/path53/out-probe.txt)
- [`code_en/asis/path53/probe.py`](../../code_en/asis/path53/probe.py)
- [`code_en/reviewshop/search.py`](../../code_en/reviewshop/search.py)

## Where this check is loose

- One, looking at only three security items is my standard. Somewhere regulated, like finance or medical, you have to look at far more, and that needs a dedicated person.
- Two, this book barely covers permission checks. The shape differs so much by domain that I could not settle it in a line. I get as far as saying check on the server too.
- Three, the missing-package problem is shrinking as AI improves. The mistake of picking a package with a similar name will last. People make that one too.

---

Previous [Chapter 14 Data structures and cost](../ch14/README.md) | [Full contents](../../README.en.md) | Next [Chapter 16 Reviewing a spec file](../ch16/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
