import random, json, heapq, sys

W, H = 48, 36

# node -> list of court rects (x0,y0,x1,y1) inclusive, in 10-ft cells
COURTS = {
    'T1':  [(6,3,7,5)],      # tower apron
    'M7':  [(9,5,12,8)],
    'M11': [(13,3,14,5)],    # chapel west porch
    'M12': [(35,2,36,4)],    # chimney east apron
    'M13': [(39,2,45,7)],
    'M9':  [(20,8,28,11)],
    'M8':  [(10,11,12,13)],
    'M6':  [(1,9,3,25)],
    'M17': [(8,15,14,20)],
    'M20': [(21,15,26,20)],
    'M19': [(30,12,35,14)],
    'M14': [(39,11,46,16)],
    'M18': [(32,19,35,22)],
    'M15': [(41,20,45,24)],
    'M5':  [(8,26,12,29)],
    'M4':  [(20,24,27,26)],
    'M3':  [(23,27,24,32)],
    'M1':  [(20,33,27,35)],
    'M2':  [(31,31,35,34)],
    'M16': [(39,28,45,33)],
}
BLOCKED = set()
for x in range(0,6):
    for y in range(0,6): BLOCKED.add((x,y))     # tower + corner
for x in range(15,35):
    for y in range(0,8): BLOCKED.add((x,y))     # manor ruin

ROUTES = [('M1','M2'),('M2','M16'),('M4','M5'),('M4','M17'),('M4','M18'),
          ('M5','M6'),('M6','T1'),('M6','M7'),('T1','M7'),('M7','M8'),
          ('M8','M11'),('M8','M17'),('M9','M19'),('M12','M13'),('M13','M14'),
          ('M13','M18'),('M14','M15'),('M15','M16'),('M16','M18'),
          ('M17','M20'),('M19','M20'),('M18','M19')]
DIRECT = [('M1','M3'),('M3','M4')]

def court_cells():
    cc = {}
    for n, rects in COURTS.items():
        for (x0,y0,x1,y1) in rects:
            for x in range(x0,x1+1):
                for y in range(y0,y1+1):
                    cc[(x,y)] = n
    return cc

def nbrs(c):
    x,y = c
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        nx,ny = x+dx,y+dy
        if 0<=nx<W and 0<=ny<H: yield (nx,ny)

def build(seed):
    rnd = random.Random(seed)
    cc = court_cells()
    owner = dict(cc)            # cell -> owner (node id or route index)
    opened = set()              # frozenset({a,b})
    noise = {(x,y): rnd.random()*3 for x in range(W) for y in range(H)}
    def free(c): return c not in owner and c not in BLOCKED
    # courts internally open
    for c,n in cc.items():
        for d in nbrs(c):
            if cc.get(d)==n: opened.add(frozenset((c,d)))
    for a,b in DIRECT:
        for c,n in cc.items():
            if n!=a: continue
            for d in nbrs(c):
                if cc.get(d)==b: opened.add(frozenset((c,d)))
    def dijk(starts, goals, allowed_extra=()):
        dist = {}; prev = {}; pq=[]
        for s in starts:
            dist[s]=0; heapq.heappush(pq,(0,s)); prev[s]=None
        while pq:
            d,c = heapq.heappop(pq)
            if d>dist.get(c,1e9): continue
            if c in goals:
                path=[]; 
                while c is not None: path.append(c); c=prev[c]
                return path[::-1]
            for n in nbrs(c):
                if not (free(n) or n in goals or n in allowed_extra): continue
                nd = d+1+noise[n]
                if nd<dist.get(n,1e9):
                    dist[n]=nd; prev[n]=c; heapq.heappush(pq,(nd,n))
        return None
    stats = {}
    def md(ri):
        a,b=ROUTES[ri]
        A=[c for c,n in cc.items() if n==a]; B=[c for c,n in cc.items() if n==b]
        return min(abs(p[0]-q[0])+abs(p[1]-q[1]) for p in A for q in B)+rnd.random()*4
    order = sorted(range(len(ROUTES)), key=md)
    for ri in order:
        a,b = ROUTES[ri]
        A = [c for c,n in cc.items() if n==a]
        B = [c for c,n in cc.items() if n==b]
        # boundary free cells
        ok=False
        for attempt in range(41):
            if attempt==40:
                path=dijk(A,set(B))
                if path and len(path)>2: corr=path[1:-1]; ok=True
                break
            xs=[c[0] for c in A+B]; ys=[c[1] for c in A+B]
            bx0,bx1=max(0,min(xs)-2),min(W-1,max(xs)+2)
            by0,by1=max(0,min(ys)-2),min(H-1,max(ys)+2)
            wp=(rnd.randint(bx0,bx1),rnd.randint(by0,by1))
            if not free(wp): continue
            p1 = dijk(A,{wp})
            if not p1: continue
            tmp = set(p1[1:])
            for c in tmp: owner[c]=('tmp',)
            p2 = dijk([wp],set(B),allowed_extra=())
            for c in tmp: del owner[c]
            if not p2: continue
            path = p1+p2[1:]
            corr = path[1:-1]
            if len(corr)<3: continue
            ok=True; break
        if not ok:
            return None, 'fail %s-%s'%(a,b)
        for c in corr: owner[c]=ri
        for u,v in zip(path,path[1:]): opened.add(frozenset((u,v)))
        stats[ri]={'from':a,'to':b,'cells':len(corr),'path':corr}
    # grow spurs from corridor cells (growing tree, newest-biased)
    active = [c for c,o in owner.items() if isinstance(o,int)]
    rnd.shuffle(active)
    while active:
        i = len(active)-1 if rnd.random()<0.75 else rnd.randrange(len(active))
        c = active[i]
        fn = [n for n in nbrs(c) if free(n)]
        if not fn: active.pop(i); continue
        n = rnd.choice(fn)
        owner[n]=owner[c]; opened.add(frozenset((c,n))); active.append(n)
    # leftovers: attach to adjacent court as nooks
    changed=True
    while changed:
        changed=False
        for x in range(W):
            for y in range(H):
                c=(x,y)
                if not free(c): continue
                cand=[n for n in nbrs(c) if n in owner and owner[n] not in ('M10',) ]
                if cand:
                    n=rnd.choice(cand); owner[c]=owner[n]; opened.add(frozenset((c,n))); changed=True
    # a few same-owner loops inside spur territory
    for x in range(W):
        for y in range(H):
            c=(x,y)
            if c in cc or c not in owner: continue
            for n in nbrs(c):
                if n in owner and n not in cc and owner[n]==owner[c] and frozenset((c,n)) not in opened:
                    if rnd.random()<0.025: opened.add(frozenset((c,n)))
    # junction counts along each corridor
    for ri,s in stats.items():
        cells=[c for c,o in owner.items() if o==ri]
        # recompute path cells: those on the main route = cells with owner ri that were in corr
    return (owner,opened,stats,cc), None

def route_junctions(owner,opened,cc,path_cells):
    j=0
    for c in path_cells:
        deg=sum(1 for n in nbrs(c) if frozenset((c,n)) in opened)
        if deg>=3: j+=1
    return j

if __name__=='__main__':
    for seed in range(int(sys.argv[1]) if len(sys.argv)>1 else 0, 500):
        res,err = build(seed)
        if res:
            print('seed',seed); break
        else: print(seed,err)
