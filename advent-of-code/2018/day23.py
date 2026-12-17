"""Advent of Code 2018 Day 23: Experimental Emergency Teleportation.

Part 2 uses a best-first octree search: a box is scored by how many nanobot
ranges it intersects, ties broken by its minimum Manhattan distance from the
origin, and boxes are split in half until a single point is reached.
"""

import heapq, sys, re

def parse(path):
    bots=[]
    for line in open(path):
        line=line.strip()
        if not line: continue
        m=re.match(r'pos=<(-?\d+),(-?\d+),(-?\d+)>, r=(\d+)', line)
        x,y,z,r=[int(v) for v in m.groups()]
        bots.append((x,y,z,r))
    return bots

def d_box(b, box):
    x,y,z,_=b; x0,x1,y0,y1,z0,z1=box
    dx = x0-x if x<x0 else (x-x1 if x>x1 else 0)
    dy = y0-y if y<y0 else (y-y1 if y>y1 else 0)
    dz = z0-z if z<z0 else (z-z1 if z>z1 else 0)
    return abs(dx)+abs(dy)+abs(dz)

def d_origin(box):
    x0,x1,y0,y1,z0,z1=box
    def ax(a,b): return 0 if a<=0<=b else min(abs(a),abs(b))
    return ax(x0,x1)+ax(y0,y1)+ax(z0,z1)

def solve(bots):
    p1=max(bots,key=lambda b:b[3])
    c1=sum(1 for b in bots if abs(b[0]-p1[0])+abs(b[1]-p1[1])+abs(b[2]-p1[2])<=p1[3])
    xs=[b[0] for b in bots]; ys=[b[1] for b in bots]; zs=[b[2] for b in bots]
    box=(min(xs),max(xs),min(ys),max(ys),min(zs),max(zs))
    def cnt(box): return sum(1 for b in bots if d_box(b,box)<=b[3])
    heap=[(-cnt(box), d_origin(box), box)]
    seen=set()
    best_c=-1; best_d=None
    while heap:
        negc,d,box=heapq.heappop(heap)
        c=-negc
        if c < best_c: break
        if box in seen: continue
        seen.add(box)
        if box[0]==box[1] and box[2]==box[3] and box[4]==box[5]:
            if c>best_c or (c==best_c and (best_d is None or d<best_d)):
                best_c, best_d = c, d
            continue
        x0,x1,y0,y1,z0,z1=box
        mx=(x0+x1)//2; my=(y0+y1)//2; mz=(z0+z1)//2
        for a in ((x0,mx),(mx+1,x1)):
            if a[0]>a[1]: continue
            for b2 in ((y0,my),(my+1,y1)):
                if b2[0]>b2[1]: continue
                for c2 in ((z0,mz),(mz+1,z1)):
                    if c2[0]>c2[1]: continue
                    nb=(a[0],a[1],b2[0],b2[1],c2[0],c2[1])
                    k=cnt(nb)
                    if k==0: continue
                    if k<best_c: continue
                    heapq.heappush(heap,(-k,d_origin(nb),nb))
    return c1,best_d,best_c

if __name__=="__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    bots = parse(path)
    c1, d2, _ = solve(bots)
    print("Part 1:", c1)
    print("Part 2:", d2)
