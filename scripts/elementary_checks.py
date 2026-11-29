"""Numerical checks of the elementary inequalities in the paper.

These checks do not prove anything. They confirm, over a finite range, the
inequalities that the paper proves in general, and they guard against typos in
the constants.

  1. Lemma 3.6. For primes l = 1 mod 4, with X = sqrt(l)/2,
        sum_{m <= X} d(m) = sum_{a <= X} floor(X/a) <= X(1 + log X) <= X^2 = l/4.
  2. Introduction. log |numerator of B_i| = O(i log i) for even i.
  3. Section 2.3. log 7 + log 11 <= 18, used for the constant B = 36 c5 2^A.

Requires Python 3 and sympy.
"""

import math

from sympy import bernoulli, divisor_count, primerange


def lemma_3_6(limit=200_000):
    failures = 0
    checked = 0
    for l in primerange(5, limit):
        if l % 4 != 1:
            continue
        X = math.sqrt(l) / 2
        S = sum(int(X // a) for a in range(1, int(X) + 1))
        ok = S <= X * (1 + math.log(X)) + 1e-9 <= X * X + 1e-9 and S < l
        failures += not ok
        checked += 1
    X = 37.3
    lhs = sum(int(X // a) for a in range(1, int(X) + 1))
    rhs = sum(divisor_count(m) for m in range(1, int(X) + 1))
    assert lhs == rhs
    print(f"Lemma 3.6: {checked} primes l = 1 mod 4 below {limit}, {failures} failures")


def bernoulli_growth(top=400):
    worst = max(
        math.log(abs(bernoulli(i).p)) / (i * math.log(i)) for i in range(2, top + 1, 2)
    )
    print(f"Bernoulli numerators: max of log|num B_i| / (i log i) for even i <= {top} is {worst:.3f}")


def constant():
    value = math.log(7) + math.log(11)
    assert value <= 18
    print(f"Section 2.3: log 7 + log 11 = {value:.3f} <= 18")


if __name__ == "__main__":
    lemma_3_6()
    bernoulli_growth()
    constant()
