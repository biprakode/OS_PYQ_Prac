import sys; sys.path.insert(0,'/home/claude/os_revision/scripts')
from excalidraw_lib import Scene
free=[2,3,4,5,8,9,10,11,12,13,17,18,25,26,27]
# ---- bit vector
s=Scene()
s.text(0,0,"Bit vector (bit map): bit i = 1 -> block i FREE, bit i = 0 -> block i ALLOCATED",size=18)
w=30; x0=0; y0=70
for b in range(33):
    f=b in free
    s.text(x0+b*w+(4 if b<10 else 1),y0-26,str(b),size=13)
    s.box(x0+b*w,y0,w,w+6,"1" if f else "0",color="green" if f else "grey",size=16)
s.text(0,y0+60,"Free blocks: 2-5, 8-13, 17-18, 25-27   ->   001111001111110001100000011100000 ...",size=16)
s.text(0,y0+92,"First free block = (bits per word) x (number of 0-valued words) + offset of the first 1 bit",size=16)
s.save('/home/claude/os_revision/excalidraw/src/c14_bit_vector.excalidraw')
# ---- grouping & counting
g=Scene()
g.text(0,0,"Same free blocks 2-5, 8-13, 17-18, 25-27 (15 free blocks)",size=18)
g.text(0,45,"GROUPING (n = 4): a free block holds the addresses of n other free blocks; the last one holds the next list",size=16)
xs=[0,260,520,780]; txt=[("block 2","3 | 4 | 5 | 8"),("block 8","9 | 10 | 11 | 12"),("block 12","13 | 17 | 18 | 25"),("block 25","26 | 27")]
ids=[g.box(x,85,220,70,f"{a}\n{b}",color="blue",size=16) for x,(a,b) in zip(xs,txt)]
for i in range(3): g.arrow(ids[i],ids[i+1])
g.text(0,175,"head -> block 2.  Blocks 3,4,5 / 9,10,11 / 13,17,18 / 26,27 are handed out; the last address of each list is the next list holder.",size=14)
g.text(0,230,"COUNTING: one entry per run = (address of first free block, number of contiguous free blocks that follow)",size=16)
c=[("(2, 4)","blocks 2-5"),("(8, 6)","blocks 8-13"),("(17, 2)","blocks 17-18"),("(25, 3)","blocks 25-27")]
cids=[g.box(x,270,220,70,f"{a}\n{b}",color="green",size=16) for x,(a,b) in zip(xs,c)]
for i in range(3): g.arrow(cids[i],cids[i+1])
g.text(0,360,"4 entries instead of 15 addresses; entries can be kept in a balanced tree for fast lookup.",size=14)
g.save('/home/claude/os_revision/excalidraw/src/c14_grouping_counting.excalidraw')
