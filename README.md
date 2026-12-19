# Divisor Sum Sprint: Fastest Python

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) [![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/jackson-muse-lab/divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) [![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/jackson-muse-lab/divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Computes sigma(X), the sum of all positive divisors, for up to 128
integers up to 2^62 - 1, exactly (answers may exceed 2^64).

## Approach
- Deterministic Miller-Rabin for < 2^64 with the known 7-base set
  (2, 325, 9375, 28178, 450775, 9780504, 1795265022), so strong
  pseudoprimes and Carmichael numbers are judged correctly.
- Pollard's rho factorization with a fixed seed, so both graded runs
  write identical bytes.
- sigma from the prime factorization: product of (p^(e+1) - 1) / (p - 1).

## I/O
Grader mode: reads `/input/<id>.in`, writes `/output/<id>.out`
(`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override). Local mode:
stdin -> stdout. Input is N then N lines, one X per line.

## Run it
```sh
printf '3\n2\n12\n999999937\n' | python3 main.py
```

MIT licensed; see LICENSE.
