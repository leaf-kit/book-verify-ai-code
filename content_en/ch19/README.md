# Chapter 19 - Tests an AI wrote

`Part 6. Automation and trust` | **English** | [한국어](../../content/ch19/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> There was a change I waved through because there were tests.

## The stops in this chapter

| Stop | Title |
|---|---|
| 19.1 | Tests fitted to the code |
| 19.2 | What mocks and coverage hide |
| 19.3 | Take the failing test first |

## The chapter in five lines

- Show the implementation and ask for tests and the tests describe the implementation
- Break one line of the code and see whether a test fails
- Never mock the function you are trying to verify
- Coverage counts lines executed. Not lines verified
- A test that has never been red, nobody has seen what it guards

**What flips in the next chapter: hand the verification to AI and this problem gains another layer.**

## Words this chapter defines

| Word | What it means |
|---|---|
| a test fitted to the code | a test transcribed from the implementation. it passes even when the implementation is wrong |
| breaking it on purpose | editing the code slightly and seeing whether a test fails |
| mock | a fake standing in for the real thing. it returns whatever you set |
| coverage | the share of lines executed during a test run. not the share verified |
| a red test | a test failing because there is no implementation yet |
| green confirmation | putting the implementation in and seeing that test pass |

## Somebody said it first

> "Program testing can be used to show the presence of bugs, but never to show their absence" [established]  
> Edsger Dijkstra, Notes on Structured Programming, 1970  
> The sentence from chapter 1 gets used once more.  
> This time the object is the tests we wrote. Green is not evidence here either.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path66/got_tests.py`](../../code_en/asis/path66/got_tests.py)
- [`code_en/asis/path66/out-probe.txt`](../../code_en/asis/path66/out-probe.txt)
- [`code_en/asis/path66/out-probe2.txt`](../../code_en/asis/path66/out-probe2.txt)
- [`code_en/tests/test_policy.py`](../../code_en/tests/test_policy.py)
- [`code_en/tests/test_refund_policy.py`](../../code_en/tests/test_refund_policy.py)

## Where this check is loose

- One, there are tools that break the code for you automatically. Mutation testing. I have never used one steadily in production work, so this book goes only as far as doing it by hand.
- Two, I am not saying do not use mocks. They are needed to stand in for the outside. Where the outside begins is unclear in places, and that line differs by team.
- Three, I do not ignore the coverage number entirely. A large drop is a signal. I simply do not set it as a target.

---

Previous [Chapter 18 Reading somebody else's code at scale](../ch18/README.md) | [Full contents](../../README.en.md) | Next [Chapter 20 Faster than the tool, helped by the tool](../ch20/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
