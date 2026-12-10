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

# Time: O(1), auxiliary space: O(1) for exactly three scores.
def compareTriplets(a, b):
    alice = bob = 0
    # Equal scores do not award either player a point.
    for i in range(3):
        if a[i] > b[i]:
            alice += 1
        elif a[i] < b[i]:
            bob += 1
    return [alice, bob]

if __name__ == "__main__":
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    write_result(" ".join(map(str, compareTriplets(a, b))) + "\n")
