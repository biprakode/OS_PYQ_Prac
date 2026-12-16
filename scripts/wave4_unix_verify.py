#!/usr/bin/env python3
"""Wave 4 (Unix case study) verification: maximum file size under the UNIX
combined (direct + single/double/triple indirect) allocation scheme.
Covers 2023-Q10a-ii ("Give an idea about the maximum size of a file in Unix") - the
printed question gives no block size / pointer size / number of direct entries, so the
standard assumptions are used and several variants are shown."""

KB, MB, GB, TB = 1 << 10, 1 << 20, 1 << 30, 1 << 40


def human(n):
    for unit, name in ((TB, "TiB"), (GB, "GiB"), (MB, "MiB"), (KB, "KiB")):
        if n >= unit:
            return f"{n / unit:,.4f} {name}"
    return f"{n} B"


def max_file(block, ptr, ndirect):
    per = block // ptr                      # pointers per index block
    d = ndirect * block                     # bytes via direct pointers
    s = per * block                         # single indirect
    dd = per * per * block                  # double indirect
    t = per ** 3 * block                    # triple indirect
    total = d + s + dd + t
    return per, d, s, dd, t, total


def report(title, block, ptr, ndirect):
    per, d, s, dd, t, total = max_file(block, ptr, ndirect)
    blocks = ndirect + per + per ** 2 + per ** 3
    print(f"--- {title}: block = {block} B, pointer = {ptr} B, direct = {ndirect}")
    print(f"pointers per index block = {block}/{ptr} = {per}")
    print(f"direct            : {ndirect} x {block} B = {d:,} B  ({human(d)})")
    print(f"single indirect   : {per} blocks -> {s:,} B  ({human(s)})")
    print(f"double indirect   : {per}^2 = {per**2:,} blocks -> {dd:,} B  ({human(dd)})")
    print(f"triple indirect   : {per}^3 = {per**3:,} blocks -> {t:,} B  ({human(t)})")
    print(f"total data blocks = {blocks:,}")
    print(f"MAX FILE SIZE     = {total:,} B  ({human(total)})")
    return total


print("=== 2023-Q10a-ii : maximum file size in UNIX (combined scheme) ===")
A = report("A  (primary: Bach / lecture deck, 10 direct + S + D + T)", 1 * KB, 4, 10)
print()
B = report("B  (variant: 4 KB blocks, 4-byte pointers, 10 direct)", 4 * KB, 4, 10)
print()
C = report("C  (book Sec. 14.4.3 / C.7.2 layout: 4 KB blocks, 12 direct)", 4 * KB, 4, 12)
print()

# Cross-check A and B with a brute-force block count
for name, block, ptr, nd in (("A", KB, 4, 10), ("B", 4 * KB, 4, 10), ("C", 4 * KB, 4, 12)):
    per = block // ptr
    blocks = nd + sum(per ** k for k in (1, 2, 3))
    assert blocks * block == max_file(block, ptr, nd)[5], name
print("cross-check (block count x block size) passed for A, B, C")
print()

# Book's own figure (Appendix C.7.2): 4 KB blocks, 12 direct + single + double
bsd_direct = 12 * 4096
bsd_single = 1024 * 4096
bsd_double = 1024 * 1024 * 4096
bsd_total = bsd_direct + bsd_single + bsd_double
print("--- Book check (Appendix C.7.2, 4.2BSD, no triple indirection needed)")
print(f"direct = {bsd_direct:,}  single = {bsd_single:,}  double = {bsd_double:,}")
print(f"direct+single+double = {bsd_total:,} B  (book prints 4,299,210,752)")
assert bsd_total == 4_299_210_752
print(f"2^32 = {2**32:,}  -> double indirection already exceeds 2^32: {bsd_total > 2**32}")
print(f"2^32 - 1 = {2**32 - 1:,} B (signed 32-bit seek offset: 2^31 - 1 = {2**31 - 1:,} B)")
print()

# Effect of the 32-bit size / offset field
print("--- Effect of a 32-bit file-size field (standard UNIX knowledge)")
for name, total in (("A", A), ("B", B), ("C", C)):
    cap = min(total, 2 ** 32)
    print(f"variant {name}: pointer-limited = {human(total)}; 32-bit size field cap = {human(2**32)}; "
          f"usable maximum = {human(cap)}")
print()

# How many blocks does a file of a given size need (small illustration)
print("--- Access cost illustration (variant A: 1 KB blocks, 4-byte ptrs, 10 direct)")
per = 256
ranges = [("direct", 0, 10), ("single", 10, 10 + per), ("double", 10 + per, 10 + per + per ** 2),
          ("triple", 10 + per + per ** 2, 10 + per + per ** 2 + per ** 3)]
for name, lo, hi in ranges:
    print(f"logical blocks {lo:,} .. {hi - 1:,}: {name}")
print("disk reads to reach a data block (inode already in memory): direct 1, single 2, double 3, triple 4")
