# Chapter 18 - Reading somebody else's code at scale

`Part 5. The wider view` | **English** | [한국어](../../content/ch18/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> Around last year I kept hearing this.

## The stops in this chapter

| Stop | Title |
|---|---|
| 18.1 | Entering an unfamiliar repository |
| 18.2 | Following one road to the end |
| 18.3 | Narrowing to the place you change |

## The chapter in five lines

- Reading it all is impossible. What you need is a way not to read
- Measure the size first and the reading scope settles
- Follow one road to the end and only note the side roads
- Finish one road and write one line. That becomes the map for next time
- If the goal is judgement, count three layers. Stop when the repository boundary appears

**What flips in the next chapter: reading less means trusting the tests, and we have not looked at those.**

## Words this chapter defines

| Word | What it means |
|---|---|
| entry point | where the outside enters this code. an API route, a command line, a scheduled job |
| one road | one strand a value travels from the entry to the store |
| following | opening in order the functions a value passes through |
| side road | another flow you meet on the way. not now |
| blast radius | how far the effect reaches when this change is wrong |
| direct callers | the places calling this function by name. easy to find |

## Somebody said it first

> "Indeed, the ratio of time spent reading versus writing is well over 10 to 1" [received wisdom]  
> Robert Martin wrote this in Clean Code. The exact ratio has thin grounds and differs by version  
> The direction is the same everywhere. Reading is by far the larger share.  
> That ratio has grown since, which is what makes this chapter necessary.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path63/out-probe.txt`](../../code_en/asis/path63/out-probe.txt)
- [`code_en/asis/path63/probe.py`](../../code_en/asis/path63/probe.py)
- [`code_en/reviewshop/checkout.py`](../../code_en/reviewshop/checkout.py)
- [`code_en/reviewshop/policy.py`](../../code_en/reviewshop/policy.py)
- [`code_en/reviewshop/redeem.py`](../../code_en/reviewshop/redeem.py)

## Where this check is loose

- One, there are certainly places AI summarises well. I use it. And confirming that summary still meant following one road myself.
- Two, counting three layers works well in a language like Python where things are called by name. In a codebase heavy with reflection or injection, searching does not work.
- Three, the team slowdown is a number from my team. One sample, and other things changed over those six months too. I am careful about calling it cause.

---

Previous [Chapter 17 Architecture calls](../ch17/README.md) | [Full contents](../../README.en.md) | Next [Chapter 19 Tests an AI wrote](../ch19/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
