"""Numerical checks of the elementary inequalities in the paper.

These checks do not prove anything. They confirm, over a finite range, the
inequalities that the paper proves in general, and they guard against typos in
the constants. Numbers refer to paper/main.pdf.

  1. Lemma 3.2. For q >= 7: sqrt(q) + 2 < q - 1 - 1/7, and 2 + 1/7 + 1/49 < e.
  2. Lemma 3.8. For s >= 1 and s^-1 <= u_i <= s with u1 u2 u3 = 1,
        u1 + u2 + u3 <= s + 1 + 1/s   (random sampling).
  3. Section 3.2, inequality (3.1). (2H + n)^(n(n-1)/2) <= ((n+1)^2 (H+1))^(n^2).
  4. Section 3.5. 2 e log q + 1 <= 5 (e+1) log p for q in {p, p^2}, p >= 7.
  5. Section 2.6. log 7 + log 11 <= 18, used for B = 36 c 2^A.
  6. Lemma 5.6. For primes l = 1 mod 4, with X = sqrt(l)/2,
        sum_{m <= X} d(m) = sum_{a <= X} floor(X/a) <= X(1 + log X) <= X^2 = l/4.
  7. Section 7.3. With A = 133 and B >= 1, B n^A >= 3^133 > 31 log 2 for odd n >= 3.

Requires Python 3 and sympy.
"""

import math
import random

from sympy import divisor_count, primerange


def lemma_3_2(top=10_000):
    for q in range(7, top):
        assert math.sqrt(q) + 2 < q - 1 - 1 / 7, q
    assert 2 + 1 / 7 + 1 / 49 < math.e
    print(f"Lemma 3.2: separation holds for 7 <= q < {top}, and 2 + 1/7 + 1/49 < e")


def lemma_3_8(trials=200_000, seed=0):
    rng = random.Random(seed)
    worst = -1.0
    for _ in range(trials):
        s = math.exp(rng.uniform(0, 4))
        while True:
            u1 = math.exp(rng.uniform(-math.log(s), math.log(s)))
            u2 = math.exp(rng.uniform(-math.log(s), math.log(s)))
            u3 = 1 / (u1 * u2)
            if 1 / s <= u3 <= s:
                break
        worst = max(worst, (u1 + u2 + u3) - (s + 1 + 1 / s))
    assert worst <= 1e-9
    print(f"Lemma 3.8: {trials} samples, max of (u1+u2+u3) - (s+1+1/s) = {worst:.3e}")


def weyl_bound(nmax=6, hmax=200):
    for n in range(1, nmax + 1):
        for H in range(0, hmax + 1):
            lhs = (n * (n - 1) / 2) * math.log(2 * H + n)
            rhs = n * n * math.log((n + 1) ** 2 * (H + 1))
            assert lhs <= rhs + 1e-12, (n, H)
    print(f"Inequality (3.1): checked n <= {nmax}, H <= {hmax}")


def assembly(emax=50):
    for p in primerange(7, 2000):
        for q in (p, p * p):
            for e in range(1, emax + 1):
                assert 2 * e * math.log(q) + 1 <= 5 * (e + 1) * math.log(p)
    print(f"Section 3.5: 2e log q + 1 <= 5(e+1) log p for p < 2000, e <= {emax}")


def constant():
    value = math.log(7) + math.log(11)
    assert value <= 18
    print(f"Section 2.6: log 7 + log 11 = {value:.3f} <= 18")


def lemma_5_6(limit=200_000):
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
    print(f"Lemma 5.6: {checked} primes l = 1 mod 4 below {limit}, {failures} failures")


def threshold():
    assert 133 * math.log(3) > 31 * math.log(2)
    print(f"Section 7.3: log(3^133) = {133 * math.log(3):.1f} > 31 log 2 = {31 * math.log(2):.1f}")


if __name__ == "__main__":
    lemma_3_2()
    lemma_3_8()
    weyl_bound()
    assembly()
    constant()
    lemma_5_6()
    threshold()
