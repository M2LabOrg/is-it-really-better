# isitbetter

The companion package to *Is It Really Better? Honest statistics for evaluating LLMs and AI agents* ([m2lab.io/books](https://www.m2lab.io/books/is-it-really-better)). One function per chapter, standard library only.

| Function | Chapter | What it does |
|---|---|---|
| `compare(a, b)` | 1 | Gain of a over b in percentage points, a 95% bootstrap interval for the gain, and a permutation p-value |

```python
from isitbetter import compare
compare([True, False, True, True], [False, False, True, False])
```

Install from the book's public repository:

```
pip install "isitbetter @ git+https://github.com/M2LabOrg/is-it-really-better#subdirectory=package"
```

Code: MIT licence.
