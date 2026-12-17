# Crack 128: primorial gcd, tiered Miller-Rabin, Brent rho

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/goodluckigweze/crack128-dec17/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/goodluckigweze/crack128-dec17/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard)

Factors up to 128 integers below 2^62 into primes, least CPU time wins. One gcd against the primorial of the primes up to 43 strips small factors (and lets large primes skip trial division entirely), a size-tiered deterministic Miller-Rabin test (the seven bases that decide every number below 2^64, fewer for small inputs) proves primality, perfect squares are split with `isqrt`, and what is left falls to Brent's Pollard rho with a 64-step batched gcd. Duplicate inputs are answered from a cache.

## Run it

The program reads the only file in `/input` (`<id>.in`: N, then N integers) and writes the prime factors of each, non-decreasing and space-separated, to `/output/<id>.out`.

```sh
python3 main.py
```

Pure Python 3 standard library, no dependencies.

<sub>Entered on [make.fun](https://make.fun/?ref=j5snvn0z&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
