#!/usr/bin/env python3
"""Wave 4 / C16 Security: verify the RSA small-number example (Silberschatz 10e Fig 16.8: p=7, q=13,
m=69) and the hardness point (private key needs phi(N) = (p-1)(q-1), i.e. the factorisation of N)."""
import math, time, random

def egcd(a, b):
    if b == 0: return a, 1, 0
    g, x, y = egcd(b, a % b); return g, y, x - (a // b) * y

def modinv(a, m):
    g, x, _ = egcd(a, m); assert g == 1; return x % m

print("=== 1. Key generation (textbook values, Fig 16.8) ===")
p, q = 7, 13
N = p * q; phi = (p - 1) * (q - 1)
print(f"p = {p}, q = {q}, N = p*q = {N}, phi = (p-1)(q-1) = {phi}")
ke = 5
assert 1 < ke < phi and math.gcd(ke, phi) == 1
print(f"ke = {ke}: gcd(ke, phi) = {math.gcd(ke, phi)} (relatively prime to {phi}, and < {phi})")
kd = modinv(ke, phi)
print(f"kd = inverse of ke mod phi = {kd}; check ke*kd = {ke*kd} = {ke*kd//phi}*{phi} + {ke*kd % phi}  -> ke*kd mod {phi} = {ke*kd % phi}")
assert kd == 29 and (ke * kd) % phi == 1
print(f"public key (ke, N) = ({ke}, {N});  private key (kd, N) = ({kd}, {N})")
# candidates of ke coprime to 72 (small), to show 5 is the smallest ke > 1
cands = [e for e in range(2, phi) if math.gcd(e, phi) == 1][:6]
print("smallest e > 1 coprime to 72:", cands)

print("\n=== 2. Encrypt / decrypt message m = 69 ===")
m = 69
assert m < N
c = pow(m, ke, N)
print(f"c = m^ke mod N = {m}^{ke} mod {N} = {m**ke} mod {N} = {c}")
print(f"        (69^5 = {m**ke})")
d = pow(c, kd, N)
print(f"m' = c^kd mod N = {c}^{kd} mod {N} = {d}")
assert c == 62 and d == 69
# step-by-step square and multiply for the exam
print("square-and-multiply for 69^5 mod 91: 69^2 =", pow(69, 2, 91), ", 69^4 =", pow(69, 4, 91), ", 69^5 = 69^4*69 mod 91 =", (pow(69, 4, 91) * 69) % 91)
print("62^29 mod 91 via 29 = 16+8+4+1: 62^2 =", pow(62,2,91), ", 62^4 =", pow(62,4,91), ", 62^8 =", pow(62,8,91), ", 62^16 =", pow(62,16,91),
      "; product =", (pow(62,16,91)*pow(62,8,91)*pow(62,4,91)*pow(62,1,91)) % 91)

print("\n=== 3. Exhaustive check: every m in 0..N-1 decrypts correctly ===")
bad = [mm for mm in range(N) if pow(pow(mm, ke, N), kd, N) != mm]
print("messages tested:", N, " failures:", bad)
assert not bad
print("Wrong private exponent (28 instead of 29) on c=62:", pow(c, 28, N), "!= 69")
print("Signature direction (keys reversed): S = 69^29 mod 91 =", pow(69, kd, N), "; verify S^5 mod 91 =", pow(pow(69, kd, N), ke, N))

print("\n=== 4. Hardness: deriving kd from (ke, N) needs phi(N), which needs the factors p, q ===")
def trial_factor(n):
    t = time.perf_counter(); f = 2; steps = 0
    while f * f <= n:
        steps += 1
        if n % f == 0: return f, n // f, steps, time.perf_counter() - t
        f += 1 if f == 2 else 2
    return n, 1, steps, time.perf_counter() - t
f1, f2, s, _ = trial_factor(N)
print(f"Attacker knows only N = {N}: trial division finds {f1} x {f2} in {s} steps.")
ph = (f1 - 1) * (f2 - 1); kd2 = modinv(ke, ph)
print(f"  -> phi = {ph}, kd = {kd2}: private key recovered (so tiny N is only for illustration).")
# knowing N and phi(N) gives p, q: p+q = N - phi + 1, solve quadratic
s_ = N - phi + 1; disc = s_ * s_ - 4 * N; r = math.isqrt(disc)
print(f"  Conversely, knowing N and phi: p+q = N - phi + 1 = {s_}; p,q = ({s_}-{r})/2, ({s_}+{r})/2 = {(s_-r)//2}, {(s_+r)//2}  (phi gives the factors, so finding kd is as hard as factoring)")

def is_prime(n):
    if n < 2: return False
    for sp in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % sp == 0: return n == sp
    dd, r2 = n - 1, 0
    while dd % 2 == 0: dd //= 2; r2 += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, dd, n)
        if x in (1, n - 1): continue
        for _ in range(r2 - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def rand_prime(bits, rng):
    while True:
        c = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(c): return c

rng = random.Random(16)
print("\nTrial-division cost against N = p*q, p and q both b-bit primes (random, seed 16):")
print(f"{'b (bits of p,q)':>16} {'bits of N':>10} {'divisions':>12} {'seconds':>10}")
prev = None
for b in (14, 16, 18, 20, 22, 24):
    pp, qq = rand_prime(b, rng), rand_prime(b, rng)
    while pp == qq: qq = rand_prime(b, rng)
    f, g, steps, secs = trial_factor(pp * qq)
    print(f"{b:>16} {(pp*qq).bit_length():>10} {steps:>12} {secs:>10.4f}")
print("Trial division tests odd divisors up to the smaller prime (~2^b), i.e. ~sqrt(N): each +2 bits of p,q multiplies the work by about 4.")
print("For p, q of 1024 bits: about 2^1023 divisions, i.e. about 10^" + str(int(1023*math.log10(2))) + " (infeasible);")
print("for 2048-bit p, q (book's example size): about 2^2047 divisions, i.e. about 10^" + str(int(2047*math.log10(2))) + ". Multiplying p*q is cheap, factoring N is not.")
t = time.perf_counter(); pp, qq = rand_prime(1024, rng), rand_prime(1024, rng); NN = pp * qq; tm = time.perf_counter() - t
print(f"Generating two 1024-bit primes and multiplying them took {tm:.2f} s; N has {NN.bit_length()} bits.")

print("\n=== 5. Symmetric key count (key-management point) ===")
for n in (10, 100, 1000):
    print(f"n = {n:>4} users: pairwise symmetric keys n(n-1)/2 = {n*(n-1)//2:>7};  asymmetric key pairs = {n:>4} (one private key each)")
