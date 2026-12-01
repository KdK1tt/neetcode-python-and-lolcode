# NeetCode 150: Python & LOLCODE 🐱💻

[![CI](https://github.com/KdK1tt/neetcode-python-and-lolcode/actions/workflows/ci.yml/badge.svg)](https://github.com/KdK1tt/neetcode-python-and-lolcode/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Technical interview prep with moral support. Every problem in this repository is solved twice:

1. **Idiomatic Python 3 (`solution.py`):** Clean, optimal time/space complexity for real-world technical screens.
2. **LOLCODE (`solution.lol`):** Translated into LOLCODE (`HAI 1.2 / Hai 1.3` / `lci`) to keep things FUN and force a deeper understanding of memory, loops, and state without modern standard-library crutches.

---

## Side-by-Side Example: Contains Duplicate

### Python (`O(n)` time, `O(n)` space)

```python
def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False
```

### LOLCODE (`HAI 1.2`)

```lolcode
HAI 1.2
  I HAS A N ITZ 4
  I HAS A NUM0 ITZ 1
  I HAS A NUM1 ITZ 2
  I HAS A NUM2 ITZ 3
  I HAS A NUM3 ITZ 1
  I HAS A DUP ITZ FAIL

  I HAS A SEEN_1 ITZ FAIL
  I HAS A SEEN_2 ITZ FAIL
  I HAS A SEEN_3 ITZ FAIL

  IM IN YR LOOP UPPIN YR I TIL BOTH SAEM I AN N
    I HAS A KEY ITZ SMOOSH "SEEN_" AN SRS SMOOSH "NUM" AN I MKAY MKAY
    DIFFRINT SRS KEY AN WIN, O RLY?
      YA RLY
        SRS KEY R WIN
      NO WAI
        DUP R WIN
        GTFO
    OIC
  IM OUTTA YR LOOP

  VISIBLE DUP
KTHXBYE
```
