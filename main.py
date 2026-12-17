import os
from math import gcd, isqrt

# Product of the primes up to 43: one C-speed gcd tells us whether n has
# any small factor at all, so large primes skip trial division entirely.
_SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
_PRIMORIAL = 13082761331670030

# Deterministic Miller-Rabin bases for n < 2^64.
_BASES64 = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _is_prime(n):
    """Deterministic primality for n < 2^62 (n odd, no factor <= 43)."""
    if n < 2152302898747:
        if n < 3215031751:
            if n < 9080191:
                if n < 1373653:
                    bases = (2,) if n < 2047 else (2, 3)
                else:
                    bases = (31, 73)
            elif n < 25326001:
                bases = (2, 3, 5)
            else:
                bases = (2, 3, 5, 7)
        elif n < 4759123141:
            bases = (2, 7, 61)
        else:
            bases = (2, 3, 5, 7, 11)
    else:
        bases = _BASES64
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in bases:
        a %= n
        if a == 0:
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


def _pollard(n):
    """Brent's Pollard rho with batched gcd; n composite, not a square."""
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        m = 64  # gcd batch: tuned on 31-bit semiprimes (16..256 all close,
        # 64 keeps medium factors from overshooting as far)
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > m:
                    lim = m
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                c += 1
                continue
        return g


def _factor(n, out):
    """Append the prime factors of n (n >= 2) to out, unsorted."""
    while True:
        if n == 1:
            return
        if gcd(n, _PRIMORIAL) != 1:
            for p in _SMALL:
                while n % p == 0:
                    out.append(p)
                    n //= p
                if n == 1:
                    return
            continue
        if _is_prime(n):
            out.append(n)
            return
        r = isqrt(n)
        if r * r == n:
            _factor(r, out)
            _factor(r, out)
            return
        d = _pollard(n)
        _factor(d, out)
        n //= d


def main():
    try:
        name = os.listdir("/input")[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
    except (OSError, IndexError):
        import sys
        data = sys.stdin.buffer.read()
        name = None
    nums = list(map(int, data.split()))
    cache = {}
    lines = []
    for n in nums[1:nums[0] + 1]:
        line = cache.get(n)
        if line is None:
            out = []
            _factor(n, out)
            out.sort()
            line = " ".join(map(str, out))
            cache[n] = line
        lines.append(line)
    text = "\n".join(lines) + "\n"
    if name is None:
        import sys
        sys.stdout.write(text)
    else:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
            f.write(text)


if __name__ == "__main__":
    main()
