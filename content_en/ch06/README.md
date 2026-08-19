# Chapter 6 - How to ask

`Part 2. Sorting the good from the bad` | **English** | [한국어](../../content/ch06/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> Chapter 4 reached one conclusion.

## The stops in this chapter

| Stop | Title |
|---|---|
| 6.1 | Write the requirement as sentences first |
| 6.2 | Edges as values, and what not to do |
| 6.3 | Ask for the tests first |
| 6.4 | The sentence that asks again |

## The chapter in five lines

- Leave the requirement unwritten and the code writes it for you, and that decision hides inside
- Give an edge as two values, not as words. Then no operator has to be chosen
- Write down what not to do and that sentence stays in the code for the next person
- Take the tests first and what you judge changes from code to values
- More than three places to fix and you fix the sentence, not the code

**What flips in the next chapter: even code from a good prompt still has branches nobody walked.**

## Words this chapter defines

| Word | What it means |
|---|---|
| prompt | the sentence used to ask for code. used here to mean the requirement |
| implicit requirement | something never stated that got treated as required |
| edge as a value | instead of words like at or above, two numbers such as 49,999 and 50,000 |
| exclusion line | a line recording what this code must not do |
| tests first | receiving the pass conditions as code before any implementation |
| acceptance bar | the line where it is good enough. the tests write that line as values |
| fixing | asking for just that line in the current code to change |
| starting over | fixing the prompt and taking it again from scratch |

## Somebody said it first

> "Perfection is reached not when there is nothing left to add, but when there is nothing left to take away" [received wisdom]  
> Antoine de Saint-Exupery, Terre des Hommes, 1939. Originally about aircraft design  
> It fits a prompt exactly. It does not mean write more. It means settle what has to be settled.  
> Settle those and the code comes out shorter.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path15/got_a.py`](../../code_en/asis/path15/got_a.py)
- [`code_en/asis/path15/got_b.py`](../../code_en/asis/path15/got_b.py)
- [`code_en/asis/path20/got_a.py`](../../code_en/asis/path20/got_a.py)
- [`code_en/asis/path20/got_b.py`](../../code_en/asis/path20/got_b.py)
- [`code_en/asis/path20/out-probe.txt`](../../code_en/asis/path20/out-probe.txt)
- [`code_en/asis/path22/got.py`](../../code_en/asis/path22/got.py)
- [`code_en/asis/path22/test_first.py`](../../code_en/asis/path22/test_first.py)
- [`code_en/reviewshop/points.py`](../../code_en/reviewshop/points.py)

## Where this check is loose

- One, the five-line frame is mine and the items will differ in another domain. In data analysis or batch work I think it needs one more line about performance.
- Two, asking for tests first works well only where the requirement can be written as values. For screens or wording, where values are hard to write, it does not attach well.
- Three, the threshold of three is instinct. Not a measured number, a line I settled after doing it repeatedly. For your team it may be two or five.

---

Previous [Chapter 5 How to review](../ch05/README.md) | [Full contents](../../README.en.md) | Next [Chapter 7 Counting branches](../ch07/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
