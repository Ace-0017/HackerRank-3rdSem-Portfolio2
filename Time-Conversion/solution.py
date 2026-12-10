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

# Time: O(1), auxiliary space: O(1) for fixed-length input.
def timeConversion(s):
    # Modulo handles midnight and noon correctly.
    hour = int(s[:2]) % 12
    if s[-2:] == "PM":
        hour += 12
    return f"{hour:02d}" + s[2:8]

if __name__ == "__main__":
    write_result(timeConversion(input().strip()) + "\n")
