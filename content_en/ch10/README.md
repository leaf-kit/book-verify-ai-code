# Chapter 10 - None, empty, and zero

`Part 4. Where values end` | **English** | [한국어](../../content/ch10/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> The first cell of the edge table was missing.

## The stops in this chapter

| Stop | Title |
|---|---|
| 10.1 | Can None travel through here |
| 10.2 | The falsiness of zero and empty |
| 10.3 | Money, time, and text |

## The chapter in five lines

- None is not a value, it is the mark of no value. Follow where it is made and how far it goes
- `if not x` flattens None, zero, and empty into one branch
- Different meanings, different branches. Put `is None` first
- Money as integers, time as an argument, and ask what a character count counts
- Every defect here is quiet. Nothing raises and it turns up in settlement

**What flips in the next chapter: values covered, and we have not looked at the state holding them.**

## Words this chapter defines

| Word | What it means |
|---|---|
| None | means unknown, unsettled, not there yet. not a value but the mark of no value |
| propagation | None crossing out of one function into the next |
| falsiness | being false when read as a bool. None, 0, empty string, and empty list all qualify |
| flatten | pushing values with different meanings into one branch |
| floating point | float. decimals are approximated, so 0.1 plus 0.2 is not 0.3 |
| rounding rule | whether 0.5 goes up or down. leave it unsettled and the language decides |

## Somebody said it first

> "I call it my billion-dollar mistake. It was the invention of the null reference" [received wisdom]  
> Widely quoted from a talk Tony Hoare gave in 2009  
> The exact wording and context differ slightly between versions.  
> That Null rolling around as a value is expensive is the same story everywhere.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path38/got.py`](../../code_en/asis/path38/got.py)
- [`code_en/asis/path38/out-probe.txt`](../../code_en/asis/path38/out-probe.txt)
- [`code_en/reviewshop/pricing.py`](../../code_en/reviewshop/pricing.py)

## Where this check is loose

- One, I do not mean never use `if not`. Checking whether a list is empty, it is right. I could not write down where the safe boundary is either.
- Two, I said use Decimal, and where performance matters, integer arithmetic in whole units is better. This book's examples use integers by default and Decimal only for rate calculations.
- Three, what a character count counts differs by database and by screen, so I could not settle it in a line. I get as far as saying ask, and cannot give you the answer.

---

Previous [Chapter 9 Edges and off by one](../ch09/README.md) | [Full contents](../../README.en.md) | Next [Chapter 11 Hidden state](../ch11/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
