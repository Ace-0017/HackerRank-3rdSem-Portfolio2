#!/usr/bin/env python3
import os
import sys

def write_result(text):
    # HackerRank supplies OUTPUT_PATH; locally, write to stdout.
    path = os.environ.get("OUTPUT_PATH")
    if path:
        with open(path, "w", encoding="utf-8") as output:
            output.write(text)
    else:
        sys.stdout.write(text)

# Expected time: O(n + q) for bounded-length strings.
# Auxiliary space: O(n), excluding the O(q) output list.
def matchingStrings(strings, queries):
    freq = {}
    # Count each string once, then use dictionary lookups.
    for s in strings:
        freq[s] = freq.get(s, 0) + 1
    return [freq.get(q, 0) for q in queries]

if __name__ == "__main__":
    strings = [input() for _ in range(int(input()))]
    queries = [input() for _ in range(int(input()))]
    write_result("".join(f"{v}\n" for v in matchingStrings(strings, queries)))
