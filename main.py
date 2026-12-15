"""Sum of divisors sigma(x) for up to 128 integers below 2^62.

Strategy: strip small prime factors by trial division, prove the
remainder prime or split it with Pollard's rho (Brent's cycle search,
batched gcd, deterministic restarts), then multiply the geometric
series (p^(e+1) - 1) / (p - 1) over the prime factorisation.  All
arithmetic is exact Python integers, so sums past 2^64 stay correct.
"""

import sys
from math import gcd, isqrt
from os import listdir

# Miller-Rabin bases proven to decide primality for every n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def small_primes(limit=1000):
    """All primes up to limit, by a bytearray sieve of Eratosthenes."""
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            start = i * i
            sieve[start::i] = b"\x00" * ((limit - start) // i + 1)
    return [i for i, flag in enumerate(sieve) if flag]


PRIMES = small_primes()


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2^64 (n odd, no small factor)."""
    if n < 2:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """One nontrivial factor of composite n, Pollard-Brent style.

    Differences are accumulated into a product q and a single gcd is
    taken every 256 steps, so the inner loop is just two multiply-mod
    operations per step.  If a batch overshoots (gcd == n) the last
    block is replayed step by step; if even that fails (the cycle
    closed without exposing a factor, as x^2 + 1 does on 3561553),
    restart with the next polynomial constant c, deterministically,
    so two runs always write the same bytes.
    """
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        g = 1
        ys = y
        x = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            q = 1
            while k < r and g == 1:
                ys = y
                block = r - k
                if block > 256:
                    block = 256
                for _ in range(block):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += block
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n):
    """Prime factorisation of n as a dict {prime: exponent}."""
    if n == 1:
        return {}
    if is_prime(n):
        return {n: 1}
    root = isqrt(n)
    if root * root == n:
        return {p: 2 * e for p, e in factor(root).items()}
    d = rho(n)
    result = factor(d)
    for p, e in factor(n // d).items():
        result[p] = result.get(p, 0) + e
    return result


def sigma(x):
    """Sum of all positive divisors of x, 1 and x included."""
    result = 1
    n = x
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            term = 1
            power = 1
            while n % p == 0:
                n //= p
                power *= p
                term += power
            result *= term
    if n > 1:
        for p, e in factor(n).items():
            result *= (p ** (e + 1) - 1) // (p - 1)
    return result


def main():
    try:
        names = [f for f in listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read().split()
        out_path = "/output/" + name[:-3] + ".out"
    else:
        data = sys.stdin.buffer.read().split()
        out_path = None
    numbers = list(map(int, data))
    values = numbers[1:1 + numbers[0]]
    cache = {}
    lines = []
    for value in values:
        if value not in cache:
            cache[value] = sigma(value)
        lines.append(str(cache[value]))
    text = "\n".join(lines) + "\n"
    if out_path is None:
        sys.stdout.write(text)
    else:
        with open(out_path, "w") as fh:
            fh.write(text)


main()
