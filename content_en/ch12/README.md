# Chapter 12 - Side effects and data flow

`Part 5. The wider view` | **English** | [한국어](../../content/ch12/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> Chapter 11's state lived in memory.

## The stops in this chapter

| Stop | Title |
|---|---|
| 12.1 | What does this function leave behind |
| 12.2 | Is a retry the same |
| 12.3 | Two arriving at once |

## The chapter in five lines

- Call the function once and count what grew outside. More than one and reread the name
- Look at state alone and it looks idempotent. Count what it leaves to see it is not
- Retries happen whether you write them or not. Survive them rather than blocking them
- A gap between check and change lets two simultaneous requests both pass
- Concurrency is found by running across threads, not by reading

**What flips in the next chapter: so far we saw wrong code. Next is code that is right and far too long.**

## Words this chapter defines

| Word | What it means |
|---|---|
| side effect | what a function leaves in the world besides its return value |
| data flow | the road a value takes from where it enters to where it leaves |
| idempotent | sending the same request any number of times gives the result of sending it once |
| retry | deciding it failed and sending the same request again |
| race | two requests colliding over one value with no order between them |
| check then change | reading a condition and then changing a value. open the gap and it breaks |

## Somebody said it first

> "A distributed system is one in which the failure of a computer you did not even know existed can render your own computer unusable" [established]  
> Leslie Lamport, from a 1987 memo  
> With one server that sentence is still half true.  
> A second request I never made changes my result.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path44/got.py`](../../code_en/asis/path44/got.py)
- [`code_en/asis/path44/out-probe.txt`](../../code_en/asis/path44/out-probe.txt)
- [`code_en/reviewshop/redeem.py`](../../code_en/reviewshop/redeem.py)
- [`code_en/tests/test_redeem.py`](../../code_en/tests/test_redeem.py)

## Where this check is loose

- One, solving it with a lock only works inside one process. With several servers you need a conditional update at the store, which is outside this book's scope.
- Two, a concurrency test does not always catch the defect. Get lucky and it passes. So I also check by eye whether check and change are separated.
- Three, the list of what a prompt cannot stop comes from my experience. As AI improves that list will shorten. The items about context outside the code will last, I think.

---

Previous [Chapter 11 Hidden state](../ch11/README.md) | [Full contents](../../README.en.md) | Next [Chapter 13 Bloat](../ch13/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
