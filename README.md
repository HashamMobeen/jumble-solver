# Jumble Solver

A command-line Python tool that takes a scrambled word and finds all real dictionary words that can be formed from its letters — including words that use only some of the letters (sub-anagrams) and words that use all of them (true anagrams).

---

## How to Run

```bash
python jumble_solver.py words_dictionary.json <word>
```

**Example:**

```bash
python jumble_solver.py words_dictionary.json dog
```

**Output:**

```
Loading dictionary
Searching matches for 'dog':

Possible matches:
god
do
go
```

---

## Word List

I used [`words_dictionary.json`](https://github.com/dwyl/english-words) from the `dwyl/english-words` repository.

**Download it:**

```bash
curl -O https://raw.githubusercontent.com/dwyl/english-words/master/words_dictionary.json
```

I went with the JSON version because it loads straight into a Python dictionary — no need to read line by line.

---

## Requirements

- Python 3.9 or higher
- No external packages — only standard library (`json`, `itertools`, `collections`, `sys`)

---

## How It Works

### The Core Idea

If you sort the letters of any two anagrams, you get the same string:

```
"dog" → sorted → "dgo"
"god" → sorted → "dgo"
```

This sorted string becomes a **key** in a hashmap. All words that share a key are anagrams of each other.

### Step 1 — Build the Index (runs once at startup)

Every word in the dictionary gets sorted into a key and stored:

```
"dgo"  →  ["dog", "god"]
"doo"  →  ["ood", "odo"]
"go"   →  ["go"]
"do"   →  ["do"]
```

This is built once and reused for every query.

### Step 2 — Generate Letter Subsets

For the input word `"dog"`, every possible combination of its letters is generated:

```
2-letter combos: do, dg, og
3-letter combos: dgo
```

Each combo is immediately sorted so it matches the hashmap keys. A `set` is used to avoid duplicates.

### Step 3 — Look Up Each Subset

Each generated key is looked up in the hashmap:

```
"do"  →  found  →  ["do"]
"dg"  →  not found
"og"  →  not found
"dgo" →  found  →  ["dog", "god"]
```

Results are collected into a set, the original input word is removed, and everything is sorted longest-first then alphabetically.

---

## Complexity Analysis

### Building the index

- W = number of words in the dictionary (~370,000)
- L = average word length

Sorting each word's letters once gives a total build time of O(W × L log L).
This runs once when the program starts.

### Answering a query

- L = length of the input word
- The number of subsets of L letters is at most **2^L**
- Each subset is sorted in O(L log L) and looked up in O(1)

**Query time: O(2^L × L log L)**

In practice L is small (jumble words are rarely longer than 10–12 letters), so 2^L stays manageable — at most a few thousand subsets.

### Memory

Storing all words in the hashmap costs **O(W × L)**.

---

## Project Structure

```
jumble_solver.py       main program
words_dictionary.json  word list (download separately, link above)
README.md              this file
```

---

## Known Behaviour

Some two-letter results like `dg` or `og` may appear — these exist in the dictionary as valid abbreviations or archaic entries. They are technically correct matches.
