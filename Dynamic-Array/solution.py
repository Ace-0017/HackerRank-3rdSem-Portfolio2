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

# Time: O(n + q) amortized; auxiliary space: O(n + q).
def dynamicArray(n, queries):
    arr = [[] for _ in range(n)]
    lastAnswer = 0
    result = []
    for t, x, y in queries:
        # XOR with previous answer determines the sequence.
        idx = (x ^ lastAnswer) % n
        if t == 1:
            arr[idx].append(y)
        else:
            lastAnswer = arr[idx][y % len(arr[idx])]
            result.append(lastAnswer)
    return result

if __name__ == "__main__":
    n, q = map(int, input().split())
    queries = [list(map(int, input().split())) for _ in range(q)]
    write_result("".join(f"{v}\n" for v in dynamicArray(n, queries)))
