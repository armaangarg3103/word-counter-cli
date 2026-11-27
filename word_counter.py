"""word_counter.py - a tiny command line word counter.

Usage:
    python word_counter.py sample.txt
    python word_counter.py sample.txt 3
"""

import sys
import string


# Reads a text file and returns everything in it as one string.
# How it works: opens the path in read mode with UTF-8 encoding, reads the
# whole file in one go, and returns an empty string if the file is missing.
def read_text(path):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    except FileNotFoundError:
        print("File not found: " + path)
        return ""


# Counts how many times each word appears in the text.
# How it works: splits the text on whitespace, lowercases each piece and
# strips punctuation off both ends, then adds 1 to that word's entry in a
# dictionary. Empty pieces are skipped.
def count_words(text):
    counts = {}
    for piece in text.split():
        word = piece.lower().strip(string.punctuation)
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


# Works out the three headline numbers for the file.
# How it works: counts newline-separated lines, counts whitespace-separated
# words, and takes the raw length of the string for characters. Returns them
# as a dictionary so the caller can print them in any order.
def basic_stats(text):
    return {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "characters": len(text),
    }


# Builds the "top words" report as a list of printable lines.
# How it works: takes the word-count dictionary, decides an order for the
# entries, cuts that list down to n items, and returns a header line
# followed by one formatted line per word.
def report_top_words(counts, n=5):
    header = "Top words by frequency (most used first, longer words first on a tie):"
    ordered = sorted(counts.items(), key=lambda item: (-item[1], -len(item[0])))
    lines = [header]
    for word, freq in ordered[:n]:
        lines.append("  {} ({} letters) - used {} time(s)".format(word, len(word), freq))
    return lines


# Runs the program from the command line.
# How it works: reads the file path (and optional count) from sys.argv,
# calls the other functions in order, and prints the stats followed by the
# top-words report. Exits with a usage message if no path is given.
def main():
    if len(sys.argv) < 2:
        print("Usage: python word_counter.py <file.txt> [top_n]")
        return
    path = sys.argv[1]
    top_n = int(sys.argv[2]) if len(sys.argv) > 2 else 5

    text = read_text(path)
    if not text:
        return

    stats = basic_stats(text)
    print("File: " + path)
    print("Lines: {}".format(stats["lines"]))
    print("Words: {}".format(stats["words"]))
    print("Characters: {}".format(stats["characters"]))
    print("")
    for line in report_top_words(count_words(text), top_n):
        print(line)


if __name__ == "__main__":
    main()
