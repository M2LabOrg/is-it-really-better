"""Chapter 1: is a gain bigger than the noise?"""
import random


def _score(results):
    return 100 * sum(results) / len(results)


def _permutation_p(a, b, n, seed):
    rng = random.Random(seed)
    observed = abs(_score(a) - _score(b))
    pooled = list(a) + list(b)
    extreme = 0
    for _ in range(n):
        rng.shuffle(pooled)
        fake = abs(_score(pooled[:len(a)]) - _score(pooled[len(a):]))
        if fake >= observed:
            extreme += 1
    return (extreme + 1) / (n + 1)


def compare(a, b, n=2000, seed=1):
    """Compare two lists of right (True or 1) and wrong (False or 0) results.

    Returns a dict with:
      gain  the success rate of a minus that of b, in percentage points
      low, high  a 95% bootstrap interval for the gain (each list resampled with replacement)
      p     a two-sided permutation p-value, (m + 1) / (n + 1), where m of n label shuffles
            give a gap at least as large as the observed one in either direction; it is
            never exactly zero (Phipson and Smyth, 2010)

    Results are treated as independent and unpaired. For reruns of the same questions this
    is cautious only if each question appears equally often in a and b; Chapter 3 adds a
    paired version.

    The same seed gives the same answer every time. With the default n and seed the result
    matches the chapter's code exactly.
    """
    a, b = list(a), list(b)
    if not a or not b:
        raise ValueError("both lists need at least one result")
    rng = random.Random(seed)
    boots = sorted(_score(rng.choices(a, k=len(a))) - _score(rng.choices(b, k=len(b))) for _ in range(n))
    return {"gain": _score(a) - _score(b),
            "low": boots[int(0.025 * n)],
            "high": boots[int(0.975 * n) - 1],
            "p": _permutation_p(a, b, n, seed)}
