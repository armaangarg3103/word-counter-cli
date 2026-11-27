# Word Counter CLI - frequency and word-length report

A small Python command line tool that reads a text file and reports how many
lines, words and characters it contains, plus a short "top words" list.

Built for UCS 745 Cloud and DevOps, Question 1 (Git and GitHub workflow).

## Requirements

Python 3 only. No third-party packages.

## How to run

```
python word_counter.py sample.txt
python word_counter.py sample.txt 3
```

The second argument is optional and sets how many words appear in the
top-words report (the default is 5).

## Functions

| Function | What it does |
| --- | --- |
| `read_text(path)` | Reads the whole file into a string. |
| `count_words(text)` | Builds a dictionary of word to count. |
| `basic_stats(text)` | Counts lines, words and characters. |
| `report_top_words(counts, n)` | Formats the top-words report lines. |
| `main()` | Reads the arguments and prints everything. |

## Example output

```
File: sample.txt
Lines: 4
Words: 32
Characters: 189

Top words (in the order they first appeared):
  git - 4
  branch - 2
  ...
```
