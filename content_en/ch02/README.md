# Chapter 2 - How people write, how AI writes

`Part 1. What goes wrong` | **English** | [한국어](../../content/ch02/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> Chapter 1 taught the tells.

## The stops in this chapter

| Stop | Title |
|---|---|
| 2.1 | One request, two styles |
| 2.2 | Five things AI always does |
| 2.3 | Five things people always leave out |
| 2.4 | Which set of habits is more dangerous |
| 2.5 | Mixed code |

## The chapter in five lines

- One request produces two styles. One wraps, the other blows up
- Five AI habits. Long explanations, defaults, catch-all excepts, None returns, matched helpers
- Five human habits. Edges, odd input, names, tests, reasons
- AI code breaks less and is found later. That is the scarier side in review
- In mixed code start at the seam. Where two styles meet is where assumptions disagree

**What flips in the next chapter: the same AI produces good code too. Style cannot separate the two.**

## Words this chapter defines

| Word | What it means |
|---|---|
| style | not what the code does but what it looks like |
| quiet failure | it is wrong, nothing raises, and a value simply comes out |
| loud failure | it blows up right where it went wrong |
| defensive code | code wrapped in advance in case something is wrong. usually only wraps |
| symmetry | functions built as a matched set. one of them is never used |
| extensibility | a place held open because it might get used later |
| implicit assumption | something taken as obvious and never written down |
| happy path | the road when everything went right. people start here too |
| rushed code | code the deadline wrote. human habits show most sharply here |
| detection time | when you find out it is wrong |
| blast radius | how far this defect reaches |
| recovery cost | what it takes to undo once you know |
| mixed code | an AI skeleton with human edits |
| seam | the line where two styles meet. assumptions disagree here |
| ordering defect | every line is right and the order is wrong |

## Somebody said it first

> "Debugging is twice as hard as writing the code in the first place" [established]  
> Brian Kernighan and P. J. Plauger, The Elements of Programming Style, second edition, 1978  
> So writing got cheap and fixing did not.  
> What got expensive is not the writing. It is **deciding whether to accept it**.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path10/mixed.py`](../../code_en/asis/path10/mixed.py)
- [`code_en/asis/path10/out-probe.txt`](../../code_en/asis/path10/out-probe.txt)
- [`code_en/asis/path6/got.py`](../../code_en/asis/path6/got.py)
- [`code_en/asis/path6/human.py`](../../code_en/asis/path6/human.py)
- [`code_en/asis/path6/out-probe.txt`](../../code_en/asis/path6/out-probe.txt)
- [`code_en/asis/path8/human.py`](../../code_en/asis/path8/human.py)
- [`code_en/asis/path8/out-probe.txt`](../../code_en/asis/path8/out-probe.txt)
- [`code_en/reviewshop/inventory.py`](../../code_en/reviewshop/inventory.py)

## Where this check is loose

- One, the style lists came out of my sample. Another language or another domain will differ. Read them as Python service code.
- Two, the five human habits are what I have seen over twenty years, so they are biased. Every place I worked was fairly similar.
- Three, seam hunting only works when the person did not match the style. In front of somebody who edits in the surrounding style this method is useless. Then you have to read the history, and that is outside this book.

---

Previous [Chapter 1 The tells of AI-written code](../ch01/README.md) | [Full contents](../../README.en.md) | Next [Chapter 3 Practice at spotting tells](../ch03/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
