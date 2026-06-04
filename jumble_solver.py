import json
import sys
from collections import defaultdict
from itertools import combinations


def load_index(json_path: str) -> dict[str, list[str]]:
    # Loading dictionary from JSON file
    with open(json_path, "r") as f:
        raw = json.load(f)

    index = defaultdict(list)

    # Grouping words by their sorted-letter signature
    for word in raw:
        word = word.lower()

        if word.isalpha():
            key = "".join(sorted(word))
            index[key].append(word)

    return dict(index)


def generate_subsets(input_word: str) -> set[str]:
    word = input_word.lower()
    results = set()

    # Generating all possible letter combinations while omitting single letters
    for length in range(2, len(word) + 1):

        for combo in combinations(word, length):
            key = "".join(sorted(combo))
            results.add(key)

    return results


def find_matches(index: dict[str, list[str]], input_word: str) -> list[str]:
    results = set()

    for key in generate_subsets(input_word):

        if key in index:
            results.update(index[key])

    # Removing original word if it exists
    results.discard(input_word.lower())

    # Sorting length wise, then alphabetical
    return sorted(results, key=lambda w: (-len(w), w))


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python jumble_solver.py words_dictionary.json <word>")
        sys.exit(1)

    json_path = sys.argv[1]
    word = sys.argv[2]

    print("Loading dictionary")
    index = load_index(json_path)

    print(f"Searching matches for '{word}': \n")
    matches = find_matches(index, word)

    if matches:
        print("Possible matches:")
        for w in matches:
            print(w)
    else:
        print("No matches found.")


if __name__ == "__main__":
    main()