#!/usr/bin/env python3
"""Wave 4, chapter C14 (File-System Implementation): code checks for the numbers used in the answers.
2024-Q4C has no numbers in the printed question, so an ILLUSTRATIVE sweep (book's own B=512, pointer=4 bytes) is computed.
Run: python3 -I wave4_ch14_verify.py > ../wave4_ch14_verify_output.txt"""
import math

def hdr(t): print("\n" + "=" * 8, t, "=" * 8)

# ---------------------------------------------------------------- 2024-Q4C
hdr("2024-Q4C  blocks needed: linked vs indexed (illustrative; printed question gives no numbers)")
B, P = 512, 4                      # block size and block-address (pointer) size in bytes (book's example, 14.4.2)
user = B - P                       # data bytes per linked block (508)
ptrs = B // P                      # pointers per index block (128)
print(f"block B={B} B, pointer P={P} B  ->  linked data/block = {user} B ; pointers per index block = {ptrs}")
print(f"linked pointer overhead = {P}/{B} = {100*P/B:.2f} %  (book: 0.78 %)")
print("\nAssumption set A: indexed = data blocks + index blocks (linked scheme of index blocks, 128 data pointers per index block).")
print("                  linked  = data blocks only (the pointer lives inside each data block, so it costs space, not extra blocks).")
print(f"{'file size (bytes)':>18} {'linked blocks':>14} {'idx data':>9} {'idx index':>10} {'indexed total':>14} {'same?':>6}")
rows = [1, 100, 508, 512, 1000, 5000, 20000, 65536, 100000, 1_000_000, 10_000_000]
for N in rows:
    lk = math.ceil(N / user)
    d = math.ceil(N / B)
    ix = math.ceil(d / ptrs)
    print(f"{N:>18} {lk:>14} {d:>9} {ix:>10} {d+ix:>14} {'yes' if lk == d+ix else 'NO':>6}")
print("\nSame sweep but ignoring the index blocks (only data blocks counted for indexed):")
print(f"{'file size (bytes)':>18} {'linked':>8} {'indexed data only':>18}")
for N in rows:
    print(f"{N:>18} {math.ceil(N/user):>8} {math.ceil(N/B):>18}")
print("\nFile of exactly n=100 user blocks of 512 B of data (e.g. 51200 B):")
N = 100 * 512
print(f"   linked  : ceil({N}/{user}) = {math.ceil(N/user)} blocks")
print(f"   indexed : {math.ceil(N/B)} data + {math.ceil(math.ceil(N/B)/ptrs)} index = {math.ceil(N/B)+math.ceil(math.ceil(N/B)/ptrs)} blocks")
print("Small files: 1-block file -> linked 1 block, indexed 2 blocks (whole index block for one pointer).")
print("Sweep of every file size N = 1..2,000,000 bytes (assumption set A):")
lt = eq = gt = 0
for N in range(1, 2_000_001):
    lk = math.ceil(N/user); d = math.ceil(N/B); t = d + math.ceil(d/ptrs)
    if lk < t: lt += 1
    elif lk == t: eq += 1
    else: gt += 1
print(f"   linked < indexed: {lt:,} sizes ; equal: {eq:,} sizes ; linked > indexed: {gt:,} sizes")
print("   => the two counts agree for many sizes and differ for others; neither technique is always smaller. Linked loses 4 B inside every block;")
print("      indexed spends whole extra blocks on index blocks (at least one, even for a 1-block file). So 'same number of blocks' is NOT guaranteed.")

# ---------------------------------------------------------------- free-space example (book 14.5.1)
hdr("Free-space example of Silberschatz 14.5.1: free blocks 2-5, 8-13, 17-18, 25-27 on a 33-block disk")
free = [2,3,4,5,8,9,10,11,12,13,17,18,25,26,27]
nblocks = 33
bits = "".join("1" if b in free else "0" for b in range(nblocks))
print("bit vector (1 = free):", bits)
assert bits.startswith("001111001111110001100000011100000")
# counting
runs = []
for b in free:
    if runs and runs[-1][0] + runs[-1][1] == b: runs[-1][1] += 1
    else: runs.append([b, 1])
print("counting entries (start, count):", [tuple(r) for r in runs], "-> entries:", len(runs), "vs", len(free), "single addresses")
n = 4
# first-block layout per the book: block 2 holds [3,4,5,8]; 3,4,5 free; 8 holds [9,10,11,12]; 12 holds [13,17,18,25]; 25 holds [26,27]
lay = {}
cur = free[0]; rest = free[1:]
while rest:
    lst = rest[:n]; lay[cur] = lst
    if len(lst) < n: break
    cur = lst[-1]; rest = rest[n:]
print("grouping layout (block holding the list -> addresses stored):", lay)
# hold the first-fit search for 5 consecutive blocks
def first_fit_bits(k):
    run = 0
    for b, c in enumerate(bits):
        run = run + 1 if c == "1" else 0
        if run == k: return b - k + 1
print("first run of 4 consecutive free blocks via bit vector starts at", first_fit_bits(4), "; of 6 at", first_fit_bits(6), "; of 7 at", first_fit_bits(7))
# first free block via word scan, 8-bit words
W = 8
words = [bits[i:i+W].ljust(W, "0") for i in range(0, nblocks, W)]
zero_words = 0
for w in words:
    if int(w, 2) == 0: zero_words += 1
    else: break
off = words[zero_words].index("1")
print(f"word scan (8-bit words {words}): number of 0-valued words = {zero_words}, offset of first 1 bit = {off} -> first free block = {W}*{zero_words} + {off} = {W*zero_words+off}")

hdr("Bit-vector sizes quoted in the book (14.5.1)")
b = 1.3 * 2**30 / 512
print(f"1.3 GB disk, 512 B blocks: {b:,.0f} bits = {b/8/1024:.1f} KB; with clusters of 4 blocks = {b/4/8/1024:.1f} KB")
b = 2**40 / 2**12
print(f"1 TB disk, 4 KB blocks: 2^40/2^12 = 2^{int(math.log2(b))} bits = 2^{int(math.log2(b/8))} bytes = {b/8/2**20:.0f} MB; with clusters of 4 blocks = {b/4/8/2**20:.0f} MB")

# ---------------------------------------------------------------- external fragmentation illustration (2023-Q8e / Q8f)
hdr("External fragmentation illustration: 20-block disk, holes of 3, 2 and 3 free blocks (total 8 free)")
holes = [3, 2, 3]
req = 6
print("holes:", holes, "total free:", sum(holes), "request:", req, "blocks")
print("contiguous allocation can satisfy it:", any(h >= req for h in holes), "(largest hole =", max(holes), ")")
print("linked / indexed allocation can satisfy it:", sum(holes) >= req)

# ---------------------------------------------------------------- UNIX inode capacity (14.4.3) used in 2021-Q5a
hdr("Combined scheme (UNIX inode) capacity, 4 KB blocks, 4-byte pointers (book 14.4.3)")
Bk, Pk = 4096, 4
ppb = Bk // Pk
direct = 12
print("pointers per index block:", ppb)
print("direct :", direct, "blocks =", direct*Bk//1024, "KB")
print("single :", ppb, "blocks =", ppb*Bk//2**20, "MB")
print("double :", ppb**2, "blocks =", ppb**2*Bk//2**30, "GB")
print("triple :", ppb**3, "blocks =", ppb**3*Bk//2**40, "TB")
tot = direct + ppb + ppb**2 + ppb**3
print("total blocks:", tot, "-> max file size ~", tot*Bk/2**40, "TB (about 4 TB; a 4-byte (32-bit) block number limits the disk itself to 2^32 blocks = 16 TB)")
print("Two-level index only (book example): ", ppb**2, "blocks x 4096 B =", ppb**2*Bk/2**30, "GB")
