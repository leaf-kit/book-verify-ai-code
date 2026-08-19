# Chapter 1 - The tells of AI-written code

`Part 1. What goes wrong` | **English** | [한국어](../../content/ch01/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> The introduction talked about counting branches.

## The stops in this chapter

| Stop | Title |
|---|---|
| 1.1 | What plausible really is |
| 1.2 | Ten tells |
| 1.3 | The ask and the answer, side by side |
| 1.4 | The failure map, seven squares |
| 1.5 | The thirty-second first call |

## The chapter in five lines

- A tidy style is not evidence of correctness. It is a device that switches off suspicion
- The ten tells are not defects. They are signals about where to look
- Between three lines asked and seventy-five received, the code decided seven things by itself
- Do not list what you found. Pin it to one of seven squares. The empty squares are where you look next
- Three questions settle in thirty seconds whether you read it or send it back

**What flips in the next chapter: even code you decide to read must not be read top to bottom.**

## Words this chapter defines

| Word | What it means |
|---|---|
| plausible | the property of looking right. a different property from being right |
| edge value | the exact value at which a condition flips. for 50,000 and above, 50,000 is the edge |
| truncation | cutting off everything after the decimal point. `int()` does not round |
| tell | a habit left by whoever wrote it. not a defect, a marker for where to look |
| placeholder | a note saying this gets filled in later. it usually never does |
| swallow | catching an exception and telling nobody |
| implicit requirement | something never stated that got treated as required |
| default | the value used when nothing is said. the least visible thing in a review |
| scope creep | features nobody asked for creeping in |
| failure map | a picture splitting the places code can give way into seven squares |
| pinning a place | deciding which of the seven squares a defect belongs to |
| regression | something that used to work stopping |
| diff | the screen that shows only what changed |
| call | deciding to read it or send it back. not good or bad |
| drive-by review | a review that drops one line in passing. rarely useful |

## Somebody said it first

> "Program testing can be used to show the presence of bugs, but never to show their absence" [established]  
> Edsger Dijkstra, Notes on Structured Programming (EWD249), 1970  
> A slightly different wording appears first in the 1969 NATO conference report.  
> If green is not evidence, the first job is deciding what counts as evidence.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path0/got.py`](../../code_en/asis/path0/got.py)
- [`code_en/asis/path1/got.py`](../../code_en/asis/path1/got.py)
- [`code_en/asis/path1/got2.py`](../../code_en/asis/path1/got2.py)
- [`code_en/asis/path1/human.py`](../../code_en/asis/path1/human.py)
- [`code_en/asis/path1/marked.py`](../../code_en/asis/path1/marked.py)
- [`code_en/asis/path1/marked2.py`](../../code_en/asis/path1/marked2.py)
- [`code_en/asis/path1/out-probe.txt`](../../code_en/asis/path1/out-probe.txt)
- [`code_en/asis/path2/got.py`](../../code_en/asis/path2/got.py)
- [`code_en/asis/path2/marked.py`](../../code_en/asis/path2/marked.py)
- [`code_en/asis/path2/out-probe.txt`](../../code_en/asis/path2/out-probe.txt)
- [`code_en/asis/path5/got.py`](../../code_en/asis/path5/got.py)
- [`code_en/reviewshop/coupon.py`](../../code_en/reviewshop/coupon.py)
- [`code_en/reviewshop/points.py`](../../code_en/reviewshop/points.py)
- [`code_en/reviewshop/refund.py`](../../code_en/reviewshop/refund.py)
- [`code_en/reviewshop/shipping.py`](../../code_en/reviewshop/shipping.py)

## Where this check is loose

- One, thirty seconds is my own hand. I have run these three questions perhaps five hundred times. Your first attempt will take three minutes. That is normal.
- Two, I wrote that you should not raise a remark you cannot pin to a place, and yet when a team is setting its rules you do have to talk about taste. I still draw that line badly.
- Three, the list of tells came out of Python service code. It will look different in another language.

---

Previous [Before we start](../ch00/README.md) | [Full contents](../../README.en.md) | Next [Chapter 2 How people write, how AI writes](../ch02/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
