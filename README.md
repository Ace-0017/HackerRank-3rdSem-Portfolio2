# HackerRank-3rdSem-Portfolio2

Five mandatory Python 3 solutions for the B.Tech CSE Semester 3 HackerRank portfolio activity at REVA University.

## HackerRank profile

https://www.hackerrank.com/profile/aarthysuresh1728

## Complexity analysis

| Problem | Time | Auxiliary space |
|---|---|---|
| Diagonal Difference | O(n) | O(1) |
| Dynamic Array | O(n + q) amortized | O(n + q) |
| Time Conversion | O(1) | O(1) |
| Compare the Triplets | O(1) | O(1) |
| Sparse Arrays | O(n + q) expected | O(n) |

Here n is the matrix dimension, sequence count, or input string count, as applicable; q is the query count. Complexity excludes input and returned output storage. Dynamic Array can store up to q appended values, in addition to n lists. Sparse Arrays assumes bounded-length strings and average-case hash lookups; output uses O(q) space. Diagonal Difference reads O(n²) matrix entries in the full program, while the solution function visits only O(n) entries.

## Accepted submissions

Add actual screenshots to the screenshots folder using these filenames. The images will display once added.

- Diagonal Difference: ![Accepted submission](screenshots/diagonal.png)
- Dynamic Array: ![Accepted submission](screenshots/dynamic.png)
- Time Conversion: ![Accepted submission](screenshots/time.png)
- Compare the Triplets: ![Accepted submission](screenshots/triplets.png)
- Sparse Arrays: ![Accepted submission](screenshots/sparse.png)

## Skill badge

![HackerRank badge](screenshots/badge.png)

## Local testing

All five scripts passed 12 local sample and edge-case inputs, each tested with standard output and HackerRank-style OUTPUT_PATH output. Local results are not proof of online acceptance.

## Concepts

Matrix traversal, nested lists, bitwise XOR, string formatting, element-wise comparisons, hash maps and algorithmic efficiency.

## Running locally

Run a solution using Python 3, for example:

    python Diagonal-Difference/solution.py

Provide the problem input through standard input.
