# 128 Big Numbers Divisor Sum

`main.py` computes sigma(x), the sum of all positive divisors, for up
to 128 integers below 2^62. It strips small prime factors by trial
division, splits the remainder with deterministic Miller-Rabin
(7 bases, exact below 2^64) and Pollard-Brent rho with batched gcd
and deterministic restarts, then multiplies the geometric series
over the factorisation in exact integer arithmetic.

Reads `/input/<id>.in`, writes `/output/<id>.out` (stdin/stdout when
no `/input` is present, for local testing).
