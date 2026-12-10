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

# Time: O(n), auxiliary space: O(1), excluding input.
def diagonalDifference(arr):
    n = len(arr)
    primary = secondary = 0
    # Visit only the two diagonals.
    for i in range(n):
        primary += arr[i][i]
        secondary += arr[i][n - i - 1]
    return abs(primary - secondary)

if __name__ == "__main__":
    n = int(input())
    arr = [list(map(int, input().split())) for _ in range(n)]
    write_result(str(diagonalDifference(arr)) + "\n")
