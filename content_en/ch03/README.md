# Chapter 3 - Practice at spotting tells

`Part 1. What goes wrong` | **English** | [한국어](../../content/ch03/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> The last chapter showed two styles.

## The stops in this chapter

| Stop | Title |
|---|---|
| 3.1 | Four snippets side by side |
| 3.2 | When tells overlap |
| 3.3 | Asking it to write like a person |
| 3.4 | The thirty-second scanning drill |
| 3.5 | Won't this go away as AI gets better |

## The chapter in five lines

- There are four places to scan. Names, volume of explanation, how failure leaves, what goes unused
- Overlapping habits cannot ground a call. Only the habits that separate can
- Ask it to write like a person and only the style goes. The defect stays
- Two questions narrow where to look inside thirty seconds
- A scanning call is always provisional. The final call comes from branches and edges

**What flips in the next chapter: the same AI produces good code too. Style cannot separate the two.**

## Words this chapter defines

| Word | What it means |
|---|---|
| scanning | passing over with your eyes looking only for marks, not reading |
| snippet | code about the size of one function. drills use this size |
| shared habit | something people and AI both do. cannot ground a call |
| separating habit | something only one side produces. only this grounds a call |
| style request | asking about the appearance rather than the content |
| residual defect | the problem that survives a change of style |
| scanning call | a provisional judgement made before reading. only used to pick where to start |
| provisional | meaning it can change later. a scanning call always is |
| defect rate | the proportion of defects in one piece of code |
| total | the defect rate times the volume received. the number review actually faces |

## Somebody said it first

> "Debugging is twice as hard as writing the code in the first place" [established]  
> Brian Kernighan and P. J. Plauger, The Elements of Programming Style, second edition, 1978  
> Which makes thirty seconds on the first look a good trade.  
> Those thirty seconds take two hours off the far end.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path11/got.py`](../../code_en/asis/path11/got.py)
- [`code_en/asis/path11/human.py`](../../code_en/asis/path11/human.py)
- [`code_en/asis/path11/out-probe.txt`](../../code_en/asis/path11/out-probe.txt)
- [`code_en/asis/path13/got.py`](../../code_en/asis/path13/got.py)
- [`code_en/asis/path13/out-probe.txt`](../../code_en/asis/path13/out-probe.txt)
- [`code_en/asis/path14/out-probe.txt`](../../code_en/asis/path14/out-probe.txt)
- [`code_en/asis/path15/got_b.py`](../../code_en/asis/path15/got_b.py)

## Where this check is loose

- One, every snippet here is short. I am not sure this drill still works on a two-hundred-line function. Past some length attaching a tool beats scanning, and I could not draw that line.
- Two, the experiment in 3.3 is one run. Asking repeatedly might produce something else. The conclusion that the defect survives held every time I looked, though.
- Three, sharing a scanning call with the team creates bias. People read only what is labelled AI. So I keep my call to myself and say nothing.

---

Previous [Chapter 2 How people write, how AI writes](../ch02/README.md) | [Full contents](../../README.en.md) | Next [Chapter 4 Good AI code and bad AI code](../ch04/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
