"""Sum of all positive divisors (sigma) of up to 128 integers up to 2^62 - 1.

Reads the single file in /input (<id>.in), writes <id>.out to /output.
Pure standard library, deterministic, no network. Python 3.13.
"""
import os
import sys
from math import gcd, isqrt

# ---------- small primes (sieve) ----------
def _primes_upto(n):
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[0:2] = b'\x00\x00'
    r = isqrt(n)
    for i in range(2, r + 1):
        if sieve[i]:
            sieve[i * i::i] = b'\x00' * (((n - i * i) // i) + 1)
    return [i for i in range(n + 1) if sieve[i]]

SMALL = _primes_upto(5000)

# ---------- deterministic Miller-Rabin for n < 2^64 ----------
def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True

# ---------- Pollard rho with Brent's cycle detection ----------
def _brent(n, c, start):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    y = start
    g = r = q = 1
    m = 128
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            step = m if m < r - k else r - k
            for _ in range(step):
                y = (y * y + c) % n
                q = (q * abs(x - y)) % n
            g = gcd(q, n)
            k += step
        r *= 2
    if g == n:
        while True:
            ys = (ys * ys + c) % n
            g = gcd(abs(x - ys), n)
            if g > 1:
                break
    return g

def _factor(n, out):
    stack = [n]
    c = 1
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out.append(m)
            continue
        d = None
        for _ in range(40):
            c = (c % 19) + 1
            d = _brent(m, c, 2)
            if 1 < d < m:
                break
        if d is None or not (1 < d < m):
            # Last resort: should not happen for n < 2^64; keep deterministic.
            out.append(m)
            continue
        stack.append(d)
        stack.append(m // d)

def factorize(n, out):
    for p in SMALL:
        if n == 1:
            return
        if p * p > n:
            out.append(n)
            return
        while n % p == 0:
            out.append(p)
            n //= p
    if n > 1:
        _factor(n, out)

def sigma(n):
    if n == 1:
        return 1
    out = []
    factorize(n, out)
    res = 1
    i = 0
    while i < len(out):
        p = out[i]
        e = 0
        while i < len(out) and out[i] == p:
            e += 1
            i += 1
        res *= (p ** (e + 1) - 1) // (p - 1)
    return res

# ---------- IO ----------
def main():
    inp = '/input'
    outd = '/output'
    os.makedirs(outd, exist_ok=True)
    name = None
    src = None
    try:
        for fn in os.listdir(inp):
            if fn.endswith('.in'):
                name = fn[:-3]
                src = os.path.join(inp, fn)
                break
    except FileNotFoundError:
        src = None
    if src is None:
        data = sys.stdin.read()
    else:
        with open(src, 'r') as f:
            data = f.read()
    nums = [int(t) for t in data.split() if t.strip()]
    if not nums:
        return
    n_count = nums[0]
    xs = nums[1:1 + n_count]
    ans = [str(sigma(x)) for x in xs]
    out_name = name if name else 'out'
    with open(os.path.join(outd, out_name + '.out'), 'w') as f:
        f.write('\n'.join(ans))
        if ans:
            f.write('\n')

if __name__ == '__main__':
    main()
