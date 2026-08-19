# Chapter 13 - Bloat

`Part 5. The wider view` | **English** | [한국어](../../content/ch13/README.md) | [Full contents](../../README.en.md) | [SOURCES](../../SOURCES.en.md)

> So far we looked at wrong code.

## The stops in this chapter

| Stop | Title |
|---|---|
| 13.1 | Uncalled code and layers |
| 13.2 | Defensive code everywhere |
| 13.3 | Inflation in names and comments |
| 13.4 | When the style does not match the repository |

## The chapter in five lines

- Count the hops from the caller to the line doing the work. More than two and you ask
- Defensive code belongs at the trust boundary. Rechecking a value from inside hides things
- Remove the check and something breaks, and that break is information
- Trim in order. Unused, layers, defences, names
- Remark on bloat with numbers, not adjectives
- Correct syntax that looks unlike the file next door is also worth remarking on
- Leave style remarks to the machine. From a person they become feelings

**What flips in the next chapter: shorter code is not faster code. The number of passes is a separate look.**

## Words this chapter defines

| Word | What it means |
|---|---|
| layer | a level wedged between the caller and the line doing the work |
| dead code | a function nobody calls, an unused argument, a constant nobody reads |
| defensive code | checks added in advance against bad input or state |
| contract | what this function agreed to accept. with a contract, defences shrink |
| name inflation | names growing longer and blurring the meaning instead |
| translation comment | a comment restating what the code does. zero information |
| style | not what it does but how it is written. names, layout, type notation |
| consistency | writing the same job the same way inside one repository |

## Somebody said it first

> "Perfection is reached not when there is nothing left to add, but when there is nothing left to take away" [received wisdom]  
> Antoine de Saint-Exupery, Terre des Hommes, 1939. Written about aircraft design  
> Quoted constantly in software, and the author was not talking about code.  
> It fits this chapter anyway. The whole job here is taking things away.

## Running the examples

```bash
cd code_en
python3 -m pytest tests -q
```

- [`code_en/asis/path47/got.py`](../../code_en/asis/path47/got.py)
- [`code_en/asis/path47/out-probe.txt`](../../code_en/asis/path47/out-probe.txt)
- [`code_en/asis/path85/got.py`](../../code_en/asis/path85/got.py)
- [`code_en/reviewshop/shipping_fee.py`](../../code_en/reviewshop/shipping_fee.py)
- [`code_en/reviewshop/stats.py`](../../code_en/reviewshop/stats.py)

## Where this check is loose

- One, asking at two layers is my instinct. In a codebase that splits domain layers, three layers is normal. Where there is a team convention, follow that.
- Two, saying strip the defensive code can sound dangerous. It has to happen once at the door, and chapter 15 settles where that door is.
- Three, there is no right answer on name length. I try shortening past three words, and that is a habit rather than a rule.

---

Previous [Chapter 12 Side effects and data flow](../ch12/README.md) | [Full contents](../../README.en.md) | Next [Chapter 14 Data structures and cost](../ch14/README.md)

Found something wrong in this chapter? Open a [fact error](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=01-fact-error.yml), or a [source label objection](https://github.com/leaf-kit/book-verify-ai-code/issues/new?template=03-status-label.yml).
