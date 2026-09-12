import maze, math, json, random, os
HERE=os.path.dirname(os.path.abspath(__file__))
from maze import W,H,nbrs
SEED=89
(owner,opened,stats,cc),_ = maze.build(SEED)
T=10                      # px per tile (5 ft)
OX,OY=50,120              # maze origin on sheet
TW,TH=2*W+1,2*H+1
SHEET_W,SHEET_H=1480,960
rnd=random.Random(7)

open_t=set()
for c in owner:
    if c in maze.BLOCKED: continue
    open_t.add((2*c[0]+1,2*c[1]+1))
for e in opened:
    a,b=tuple(e)
    open_t.add((a[0]+b[0]+1,a[1]+b[1]+1))
# courts fully open incl. corners
for n,rects in maze.COURTS.items():
    for (x0,y0,x1,y1) in rects:
        for tx in range(2*x0+1,2*x1+2):
            for ty in range(2*y0+1,2*y1+2): open_t.add((tx,ty))
# gate in outer hedge at M1
for tx in range(2*22+1,2*25+2): open_t.add((tx,TH-1))
RUIN=(15,0,34,7)   # cells
def cell_px(x,y): return OX+(2*x+1)*T, OY+(2*y+1)*T
def rect_px(x0,y0,x1,y1): return OX+(2*x0+1)*T, OY+(2*y0+1)*T, (2*(x1-x0)+1)*T, (2*(y1-y0)+1)*T
def ctr(n):
    x0,y0,x1,y1=maze.COURTS[n][0]; X,Y,Wd,Hd=rect_px(x0,y0,x1,y1); return X+Wd/2, Y+Hd/2

def inside_special(tx,ty):
    # ruin block and tower area rendered separately
    cx,cy=(tx-1)/2,(ty-1)/2
    if RUIN[0]-0.5<=cx<=RUIN[2]+0.5 and RUIN[1]-0.5<=cy<=RUIN[3]+0.5: return True
    if cx<=5.5 and cy<=5.5: return True
    return False

FONT="Bitstream Charter, Charter, Georgia, serif"
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')

def render(gm=True):
    o=[]
    SW=SHEET_W if gm else OX+TW*T+90
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{SW}" height="{SHEET_H}" viewBox="0 0 {SW} {SHEET_H}" font-family="{FONT}">')
    o.append('''<defs>
<pattern id="gravel" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#ddd2b6"/><circle cx="3" cy="4" r="0.9" fill="#b9ab8a"/><circle cx="10" cy="9" r="0.7" fill="#c4b696"/><circle cx="7" cy="12" r="0.6" fill="#b3a582"/></pattern>
<pattern id="hedge" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#3e6a33"/><circle cx="3" cy="3" r="2.2" fill="#35602c"/><circle cx="8" cy="7.5" r="2" fill="#34592b"/><circle cx="6.5" cy="2" r="1.3" fill="#4f8042"/><circle cx="1.5" cy="8" r="1.1" fill="#4a7a3e"/></pattern>
<pattern id="lawn" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#b4c38a"/><path d="M2 6 l1 -3 M6 3 l1 -2" stroke="#9aad6f" stroke-width="0.7"/></pattern>
<pattern id="flag" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#d2ccbd"/><path d="M0 0 H20 M0 10 H20 M10 0 V10 M5 10 V20 M15 10 V20" stroke="#b3ab98" stroke-width="0.8"/></pattern>
<pattern id="ash" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#5b544e"/><circle cx="3" cy="3" r="1" fill="#6f675f"/><circle cx="9" cy="8" r="1.3" fill="#48423d"/><circle cx="6" cy="10" r="0.6" fill="#8a6a52"/></pattern>
<pattern id="field" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#c9cf9f"/><path d="M3 5 q2 -3 4 0 M13 15 q2 -3 4 0" stroke="#aab57d" fill="none" stroke-width="0.8"/></pattern>
<pattern id="mud" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#8b7152"/><circle cx="3" cy="3" r="1.6" fill="#7a6246"/><circle cx="8" cy="8" r="1.2" fill="#9a805f"/></pattern>
</defs>''')
    # paper
    o.append(f'<rect width="{SW}" height="{SHEET_H}" fill="#efe6cf"/>')
    o.append('<!--MAZE-->')
    o.append(f'<rect x="{OX-26}" y="{OY-26}" width="{TW*T+52}" height="{TH*T+52}" fill="url(#field)" stroke="#8c7d5a" stroke-width="1.5"/>')
    # gravel base
    o.append(f'<rect x="{OX}" y="{OY}" width="{TW*T}" height="{TH*T}" fill="url(#gravel)"/>')
    # hedges: run-length rows, shadow then body
    runs=[]
    for ty in range(TH):
        tx=0
        while tx<TW:
            if (tx,ty) not in open_t and not inside_special(tx,ty):
                s=tx
                while tx<TW and (tx,ty) not in open_t and not inside_special(tx,ty): tx+=1
                runs.append((s,ty,tx-s))
            else: tx+=1
    o.append('<g fill="#23391d" opacity="0.55">')
    for s,ty,l in runs: o.append(f'<rect x="{OX+s*T+2}" y="{OY+ty*T+2.5}" width="{l*T}" height="{T}"/>')
    o.append('</g><g fill="url(#hedge)">')
    for s,ty,l in runs: o.append(f'<rect x="{OX+s*T}" y="{OY+ty*T}" width="{l*T}" height="{T+0.4}"/>')
    o.append('</g>')
    # court surfaces
    surf={'M1':'flag','M4':'flag','M20':'flag','M9':'flag','M3':'gravel','M13':'lawn','M17':'lawn','M19':'lawn',
          'M6':'lawn','M5':'lawn','M7':'lawn','M8':'lawn','M18':'flag','M15':'lawn','M16':'mud','M14':'mud','M2':'lawn','T1':'flag','M11':'flag','M12':'ash'}
    for n,rects in maze.COURTS.items():
        for r in rects:
            X,Y,Wd,Hd=rect_px(*r)
            o.append(f'<rect x="{X}" y="{Y}" width="{Wd}" height="{Hd}" fill="url(#{surf.get(n,"lawn")})"/>')
    # ---- features ----
    def topiary(x,y,r=5.5,fire=None):
        o.append(f'<circle cx="{x+1.5}" cy="{y+2}" r="{r}" fill="#23391d" opacity=".5"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#hedge)" stroke="#2c4a24" stroke-width="0.8"/>')
        if gm and fire:
            o.append(f'<circle cx="{x}" cy="{y}" r="{r+3.5}" fill="none" stroke="#b3261e" stroke-width="1.6"/>')
            o.append(f'<text x="{x+r+4}" y="{y-r-1}" font-size="12" fill="#fbf4df" stroke="#fbf4df" stroke-width="3.5" font-weight="bold">{fire}</text>')
            o.append(f'<text x="{x+r+4}" y="{y-r-1}" font-size="12" fill="#b3261e" font-weight="bold">{fire}</text>')
    # M6 allee of strangers: two rows of topiary
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M6'][0])
    for i in range(12):
        yy=Y+12+i*(Hd-24)/11
        topiary(X+8,yy,4.5); topiary(X+Wd-8,yy,4.5)
    # M4 four urns
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M4'][0])
    for ux,uy in ((X+14,Y+12),(X+Wd-14,Y+12),(X+14,Y+Hd-12),(X+Wd-14,Y+Hd-12)):
        o.append(f'<circle cx="{ux}" cy="{uy}" r="5" fill="#a39a88" stroke="#5e5646" stroke-width="1.2"/><circle cx="{ux}" cy="{uy}" r="2" fill="#5e5646"/>')
    # M20 sundial
    cx,cy=ctr('M20')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="#8b8270" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="16" fill="#bfb49c" stroke="#5e5646" stroke-width="1.5"/>')
    for k in range(12):
        a=k*math.pi/6
        o.append(f'<line x1="{cx+18*math.cos(a)}" y1="{cy+18*math.sin(a)}" x2="{cx+30*math.cos(a)}" y2="{cy+30*math.sin(a)}" stroke="#8b8270" stroke-width="1"/>')
    o.append(f'<polygon points="{cx},{cy-13} {cx+4},{cy+6} {cx-4},{cy+6}" fill="#4a4336"/>')
    topiary(cx+46,cy-34,6,'VII')      # painter
    # M18 well
    cx,cy=ctr('M18')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="#8f877a" stroke="#4e473d" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="8" fill="#2f4a5c"/><line x1="{cx-17}" y1="{cy}" x2="{cx+17}" y2="{cy}" stroke="#5a3f28" stroke-width="3"/>')
    # M17 knot garden: low box pattern
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M17'][0])
    kx,ky=X+Wd/2,Y+Hd/2
    o.append(f'<g fill="none" stroke="#5c8a4c" stroke-width="3.2" stroke-linecap="round">')
    o.append(f'<rect x="{X+10}" y="{Y+10}" width="{Wd-20}" height="{Hd-20}" rx="10"/>')
    o.append(f'<circle cx="{kx}" cy="{ky}" r="{min(Wd,Hd)/2-22}"/><path d="M{X+10} {Y+10} L{X+Wd-10} {Y+Hd-10} M{X+Wd-10} {Y+10} L{X+10} {Y+Hd-10}"/>')
    o.append(f'<path d="M{kx-30} {ky} q30 -34 60 0 q-30 34 -60 0"/></g>')
    topiary(kx,ky,5.5,'V')            # apprentice
    # M19 rose tunnel: arches
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M19'][0])
    for i in range(9):
        xx=X+8+i*(Wd-16)/8
        o.append(f'<line x1="{xx}" y1="{Y+5}" x2="{xx}" y2="{Y+Hd-5}" stroke="#7a4b3a" stroke-width="2.2"/><circle cx="{xx}" cy="{Y+6}" r="2.6" fill="#b5314a"/><circle cx="{xx+3}" cy="{Y+Hd-7}" r="2.2" fill="#c0475d"/>')
    o.append(f'<ellipse cx="{X+Wd/2}" cy="{Y+Hd/2}" rx="11" ry="5" fill="url(#hedge)" stroke="#2c4a24"/>')
    if gm: o.append(f'<circle cx="{X+Wd/2}" cy="{Y+Hd/2}" r="13" fill="none" stroke="#b3261e" stroke-width="1.6"/><text x="{X+Wd/2+14}" y="{Y+Hd/2-8}" font-size="12" fill="#fbf4df" stroke="#fbf4df" stroke-width="3.5" font-weight="bold">VI</text><text x="{X+Wd/2+14}" y="{Y+Hd/2-8}" font-size="12" fill="#b3261e" font-weight="bold">VI</text>')
    # M7 groom, M8 47th, M16 maid, M14 cook, M11 steward (in nave, drawn later)
    cx,cy=ctr('M7'); topiary(cx,cy,6,'I')
    cx,cy=ctr('M8'); o.append(f'<circle cx="{cx+1.5}" cy="{cy+2}" r="7" fill="#23391d" opacity=".5"/><circle cx="{cx}" cy="{cy}" r="7" fill="#6f8f3e" stroke="#2c4a24"/>')
    if gm: o.append(f'<text x="{cx}" y="{cy+3.5}" font-size="9" text-anchor="middle" fill="#fff" font-weight="bold">47</text>')
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M16'][0])
    for hx,hy,r in ((X+18,Y+18,11),(X+44,Y+26,13),(X+22,Y+Hd-20,12),(X+Wd-22,Y+Hd-22,10)):
        o.append(f'<ellipse cx="{hx}" cy="{hy}" rx="{r}" ry="{r*0.75}" fill="#6b5236" stroke="#4d3a25"/><path d="M{hx-r/2} {hy} q{r/2} -4 {r} 0" stroke="#8fa35a" fill="none"/>')
    topiary(X+Wd-18,Y+18,5.5,'III')   # maid
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M14'][0])
    o.append(f'<ellipse cx="{X+Wd/2}" cy="{Y+Hd/2}" rx="{Wd/2-14}" ry="{Hd/2-12}" fill="#6e5a41" stroke="#57462f" stroke-width="1.5"/>')
    for bx,by in ((X+14,Y+10),(X+Wd-16,Y+Hd-12),(X+Wd-30,Y+12)):
        o.append(f'<circle cx="{bx}" cy="{by}" r="3.4" fill="#2a2117"/>')
    topiary(X+16,Y+Hd-14,5.5,'II')   # cook
    # M13 feeding troughs
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M13'][0])
    for i in range(3): o.append(f'<rect x="{X+20+i*36}" y="{Y+Hd/2-5}" width="26" height="9" fill="#7a5a3a" stroke="#4d3a25"/>')
    # M15 ice house mound
    cx,cy=ctr('M15')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#9aae70" stroke="#6f7f4f" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="15" fill="#aebd84"/><rect x="{cx-5}" y="{cy+20}" width="10" height="9" fill="#4e473d"/>')
    # M5 cat topiary + grate
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M5'][0])
    cx,cy=X+Wd/2-8,Y+Hd/2
    o.append(f'<g fill="url(#hedge)" stroke="#2c4a24"><ellipse cx="{cx}" cy="{cy+4}" rx="11" ry="8"/><circle cx="{cx}" cy="{cy-9}" r="6.5"/><polygon points="{cx-6},{cy-13} {cx-3},{cy-20} {cx-1},{cy-14}"/><polygon points="{cx+6},{cy-13} {cx+3},{cy-20} {cx+1},{cy-14}"/><path d="M{cx+10} {cy+8} q10 2 8 -10" fill="none" stroke="#3e6a33" stroke-width="3"/></g>')
    gx,gy=X+Wd-20,Y+Hd-18; grate=(gx,gy)
    o.append(f'<rect x="{gx-9}" y="{gy-9}" width="18" height="18" fill="#2b2a28" stroke="#6b6558" stroke-width="1.5"/>')
    for k in range(-6,8,4): o.append(f'<line x1="{gx+k}" y1="{gy-9}" x2="{gx+k}" y2="{gy+9}" stroke="#8a8375" stroke-width="1.6"/>')
    # M2 shed
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M2'][0])
    o.append(f'<rect x="{X+14}" y="{Y+10}" width="44" height="30" fill="#8c6a47" stroke="#4d3a25" stroke-width="1.5"/><line x1="{X+14}" y1="{Y+25}" x2="{X+58}" y2="{Y+25}" stroke="#4d3a25"/>')
    for i in range(3): o.append(f'<rect x="{X+70+i*14}" y="{Y+Hd-22}" width="9" height="9" fill="#a4613c" stroke="#5a3a20"/>')
    # M1 gate lodge
    X,Y,Wd,Hd=rect_px(*maze.COURTS['M1'][0])
    o.append(f'<rect x="{X+6}" y="{Y+8}" width="30" height="26" fill="#9b8f7b" stroke="#4e473d" stroke-width="1.5"/>')
    gx=OX+(2*22+1)*T; o.append(f'<path d="M{gx} {OY+TH*T-2} h{8*T-T}" stroke="#2d2a26" stroke-width="3" stroke-dasharray="3 3"/>')
    # M9 forecourt dry fountain
    cx,cy=ctr('M9')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="20" fill="#b8b0a0" stroke="#5e5646" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="7" fill="#6a6255"/>')
    # ---- ruin ----
    rx,ry,rw,rh=rect_px(*RUIN)
    rx-=T; ry-=T; rw+=2*T; rh+=2*T
    o.append(f'<rect x="{rx+3}" y="{ry+3}" width="{rw}" height="{rh}" fill="#2a2622" opacity=".5"/>')
    o.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" fill="url(#ash)" stroke="#2f2b27" stroke-width="7"/>')
    # internal walls: chapel x15-19, hall 20-29, chimney 30-34
    def vx(cx): return OX+(2*cx)*T
    for wx in (vx(20),vx(30)):
        o.append(f'<line x1="{wx}" y1="{ry}" x2="{wx}" y2="{ry+rh}" stroke="#2f2b27" stroke-width="6" stroke-dasharray="44 14 70 12 200"/>')
    # breaches / doors
    def gap(x,y,w,h): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#ash)"/>')
    gap(OX+(2*24)*T, ry+rh-5, 3*T, 10)              # hall south door -> M9
    gap(rx-5, OY+(2*3+1)*T, 10, 3*T)                  # chapel west door -> porch
    gap(rx+rw-5, OY+(2*2+1)*T, 10, 3*T)               # chimney east gap
    # rubble
    for i in range(70):
        px=rx+10+rnd.random()*(rw-20); py=ry+10+rnd.random()*(rh-20)
        o.append(f'<rect x="{px:.1f}" y="{py:.1f}" width="{2+rnd.random()*4:.1f}" height="{2+rnd.random()*3:.1f}" fill="#8f877a" opacity=".8" transform="rotate({rnd.randint(0,80)} {px:.1f} {py:.1f})"/>')
    # chimney stack
    csx,csy=OX+(2*32)*T, OY+(2*3)*T
    o.append(f'<rect x="{csx}" y="{csy}" width="34" height="34" fill="#6d4a3a" stroke="#2f2b27" stroke-width="3"/><rect x="{csx+10}" y="{csy+10}" width="14" height="14" fill="#111"/>')
    # chapel apse & steward hedge in nave
    chx,chy=OX+(2*17+1)*T, OY+(2*3+1)*T
    topiary(chx,chy,6,'IV')
    o.append(f'<rect x="{chx-26}" y="{ry+12}" width="18" height="8" fill="#a8a090" stroke="#2f2b27"/>')  # memorial plaque
    # collapsed stair in hall
    hsx,hsy=OX+(2*23)*T, OY+(2*2)*T
    for k in range(6): o.append(f'<line x1="{hsx}" y1="{hsy+k*5}" x2="{hsx+30}" y2="{hsy+k*5}" stroke="#c9c1b0" stroke-width="2"/>')
    # gallery bridge stub pointing west from chimney? (bridge from tower top to chimney: dashed line)
    tcx,tcy=OX+(2*3+1)*T, OY+(2*3+1)*T
    if gm:
        o.append(f'<path d="M{tcx+32} {tcy-12} L{csx} {csy+6}" stroke="#6b3d8f" stroke-width="2" stroke-dasharray="7 5" fill="none"/>')
        o.append(f'<text x="{(tcx+csx)/2-60}" y="{tcy-22}" font-size="11" fill="#6b3d8f" font-style="italic">broken gallery bridge, 60 ft up (T4 to chimney)</text>')
    # tower
    o.append(f'<circle cx="{tcx+2}" cy="{tcy+3}" r="44" fill="#2a2622" opacity=".5"/><circle cx="{tcx}" cy="{tcy}" r="44" fill="#a59b89" stroke="#3b352e" stroke-width="5"/><circle cx="{tcx}" cy="{tcy}" r="30" fill="#c9bfa9" stroke="#6d6454" stroke-width="1.5"/>')
    o.append(f'<path d="M{tcx} {tcy} m0 -22 a22 22 0 1 1 -22 22" fill="none" stroke="#6d6454" stroke-width="2"/>')
    for k in range(10):
        a=-math.pi/2+k*0.15*math.pi
        o.append(f'<line x1="{tcx+8*math.cos(a)}" y1="{tcy+8*math.sin(a)}" x2="{tcx+28*math.cos(a)}" y2="{tcy+28*math.sin(a)}" stroke="#8a806d" stroke-width="1"/>')
    o.append(f'<circle cx="{tcx}" cy="{tcy}" r="6" fill="#6d6454"/>')
    # digger spoil heap outside NE
    dx,dy=OX+TW*T+4, OY+14*T
    o.append(f'<ellipse cx="{dx+8}" cy="{dy}" rx="14" ry="34" fill="#8a5a3c" stroke="#5a3a20"/><rect x="{dx}" y="{dy+40}" width="16" height="16" fill="#1d1a17" stroke="#b3261e" stroke-width="2"/>')
    o.append(f'<text x="{dx+22}" y="{dy+52}" font-size="11" fill="#6b2b1e" font-style="italic">fresh spoil,</text><text x="{dx+22}" y="{dy+64}" font-size="11" fill="#6b2b1e" font-style="italic">red flags</text>')

    # ---- v2 nooks (dead ends keyed in the revision) ----
    NK=json.load(open(os.path.join(HERE,'nooks.json')))
    def npx(k): x,y=NK[k]['cell']; return cell_px(x,y)
    x,y=npx('M21')  # stray wicket + hedgehogs
    o.append(f'<path d="M{x-6} {y+5} v-8 a6 6 0 0 1 12 0 v8" fill="none" stroke="#b3261e" stroke-width="2.2"/>')
    for hx,hy in ((x-9,y+8),(x+9,y+8),(x,y+10)):
        o.append(f'<ellipse cx="{hx}" cy="{hy}" rx="3.2" ry="2.2" fill="#6b5236"/>')
    x,y=npx('M22')  # topiary with a stone face
    o.append(f'<circle cx="{x+1.5}" cy="{y+2}" r="6" fill="#23391d" opacity=".5"/><circle cx="{x}" cy="{y}" r="6" fill="url(#hedge)" stroke="#2c4a24"/><circle cx="{x}" cy="{y-1}" r="2.6" fill="#a8a090"/>')
    x,y=npx('M23')  # boar hollow
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="#6e5a41" stroke="#4d3a25"/><circle cx="{x}" cy="{y}" r="2.4" fill="#2a2117"/>')
    x,y=npx('M24')  # grave mound, unshaped hedge
    o.append(f'<rect x="{x-7}" y="{y-3}" width="14" height="7" rx="3" fill="#8b7152" stroke="#57462f"/><circle cx="{x+9}" cy="{y-7}" r="4" fill="url(#hedge)" stroke="#2c4a24"/>')
    x,y=npx('M25')  # pickle well
    o.append(f'<circle cx="{x}" cy="{y}" r="6.5" fill="#8f877a" stroke="#4e473d" stroke-width="1.5"/><circle cx="{x}" cy="{y}" r="3.6" fill="#9aa35a"/>')
    x,y=npx('M26')  # looking-glass arbour
    o.append(f'<path d="M{x-7} {y+6} v-7 a7 7 0 0 1 14 0 v7" fill="none" stroke="#7a4b3a" stroke-width="2"/><rect x="{x-4}" y="{y-5}" width="8" height="10" fill="#cfe3ef" stroke="#6f8ea3"/><line x1="{x-2}" y1="{y-3}" x2="{x+2}" y2="{y+1}" stroke="#fff" stroke-width="1"/>')
    if gm:
        x,y=npx('M27')  # rabbit hole (GM only)
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="4.5" ry="3.2" fill="#1d1a17"/>')
        # toves at the sundial pilaster
        tcx_,tcy_=ctr('M20')
        o.append(f'<path d="M{tcx_-40} {tcy_+22} q6 -8 12 0 q6 8 12 0" fill="none" stroke="#6b3d8f" stroke-width="1.6"/><text x="{tcx_-52}" y="{tcy_+36}" font-size="10" fill="#4a2466" font-style="italic">toves</text>')
    # ---- GM overlays ----
    if gm:
        def down(x,y,label):
            o.append(f'<polygon points="{x-6},{y-5} {x+6},{y-5} {x},{y+5}" fill="#6b3d8f" stroke="#fff" stroke-width="0.8"/><text x="{x+8}" y="{y+4}" font-size="11" fill="#4a2466" font-weight="bold">{label}</text>')
        down(hsx+14,hsy+40,'U1'); down(csx+17,csy+44,'U4'); c=ctr('M15'); down(c[0],c[1]+38,'U5')
        c=ctr('M18'); down(c[0]+22,c[1]+14,'R1'); X,Y,Wd,Hd=rect_px(*maze.COURTS['M14'][0]); down(X+22,Y+6,'R4')
        down(grate[0],grate[1]+18,'P15'); c=ctr('M20'); down(c[0],c[1]+44,'U12 / R2')
        down(tcx,tcy+54,'T6 → U8'); down(dx+8,dy+70,'P9')
        # badges
        badge_pos={}
        for n in maze.COURTS:
            badge_pos[n]=ctr(n)
        badge_pos['M10']=(OX+(2*25)*T, OY+(2*5)*T); badge_pos['M11']=(chx+30,chy+24)
        badge_pos['M12']=(csx+64,csy+50); badge_pos['T1']=(tcx+54,tcy+6)
        adj={'M20':(-40,-30),'M18':(-24,-24),'M4':(0,0),'M17':(0,-40),'M9':(-40,0),'M5':(-36,-16),'M2':(34,-14),
             'M1':(46,6),'M13':(0,-18),'M16':(10,6),'M15':(-2,0),'M19':(-44,0),'M14':(18,0),'M7':(-22,-20),'M8':(-24,0),'M6':(0,0),'M3':(0,0)}
        NK=json.load(open(os.path.join(HERE,'nooks.json')))
        for k,v in NK.items():
            px_,py_=cell_px(*v['cell']); badge_pos[k]=(px_+14,py_-14)
        for n,(bx,by) in badge_pos.items():
            dx_,dy_=adj.get(n,(0,0)); bx+=dx_; by+=dy_
            nookb = n in ('M21','M22','M23','M24','M25','M26','M27')
            o.append(f'<circle cx="{bx}" cy="{by}" r="{11 if nookb else 12.5}" fill="{"#f3e0e8" if nookb else "#fbf4df"}" stroke="{"#7a2d52" if nookb else "#2d2a26"}" stroke-width="1.6"/><text x="{bx}" y="{by+4}" font-size="{9.5 if nookb else 10.5}" text-anchor="middle" font-weight="bold" fill="#2d2a26">{n}</text>')
    o.append('<!--/MAZE-->')
    # ---- frame / title ----
    title='The Umberhall Garden' 
    sub='Surface: the hedge maze, the burned manor, the north-light tower' if gm else 'As the camera obscura shows it, on a clear afternoon'
    o.append(f'<text x="{OX-24}" y="58" font-size="34" fill="#2d2a26">{title}</text>')
    o.append(f'<text x="{OX-22}" y="84" font-size="15" font-style="italic" fill="#5a5142">{sub}</text>')
    # scale & compass
    sx,sy=OX, OY+TH*T+50
    o.append(f'<g stroke="#2d2a26" fill="none"><path d="M{sx} {sy} h{20*T}"/>'+''.join(f'<path d="M{sx+k*2*T} {sy-4} v8"/>' for k in range(11))+'</g>')
    o.append(f'<text x="{sx}" y="{sy+20}" font-size="12" fill="#2d2a26">0</text><text x="{sx+20*T-20}" y="{sy+20}" font-size="12" fill="#2d2a26">100 ft</text>')
    o.append(f'<text x="{sx+20*T+20}" y="{sy+5}" font-size="12" font-style="italic" fill="#5a5142">one square of path = 5 ft; walks are gravel, hedges 9 ft tall</text>')
    cxp,cyp=OX+TW*T-30, OY-60
    o.append(f'<g transform="translate({cxp},{cyp})"><polygon points="0,-24 6,0 0,24 -6,0" fill="#2d2a26"/><polygon points="0,-24 6,0 -6,0" fill="#b3261e"/><text x="0" y="-28" font-size="13" text-anchor="middle">N</text></g>')
    return o

def side_panel_gm(o):
    px=OX+TW*T+70; py=OY-14
    o.append(f'<text x="{px}" y="{py}" font-size="20" fill="#2d2a26">The north-light tower, in section</text>')
    # tower section
    tx0,ty0=px+30,py+56
    floors=[('T5','Camera obscura (Stag)',46),('T3','Studio (Wolf)',70),('T2','Colour store (Pig)',56),('T1','Coach room (Toad)',56),('T6','Cellar (Worm)',48)]
    y=ty0; wdt=175
    o.append(f'<polygon points="{tx0-8},{y} {tx0+wdt/2},{y-26} {tx0+wdt+8},{y}" fill="#6d4a3a" stroke="#2d2a26" stroke-width="2"/>')
    o.append(f'<circle cx="{tx0+wdt/2}" cy="{y-10}" r="5" fill="#9fd0e8" stroke="#2d2a26"/>')
    o.append(f'<circle cx="{tx0+wdt+20}" cy="{y-12}" r="10" fill="#fbf4df" stroke="#2d2a26" stroke-width="1.3"/><text x="{tx0+wdt+20}" y="{y-8}" font-size="10" text-anchor="middle" font-weight="bold">T7</text><text x="{tx0+wdt+34}" y="{y-8}" font-size="11">Crow parapet</text>')
    ground_y=None
    for i,(tid,nm,h) in enumerate(floors):
        fill='#d9cfb8' if tid!='T6' else '#b9ae97'
        o.append(f'<rect x="{tx0}" y="{y}" width="{wdt}" height="{h}" fill="{fill}" stroke="#2d2a26" stroke-width="2.5"/>')
        o.append(f'<circle cx="{tx0+18}" cy="{y+14}" r="10" fill="#fbf4df" stroke="#2d2a26" stroke-width="1.3"/><text x="{tx0+18}" y="{y+18}" font-size="10" text-anchor="middle" font-weight="bold">{tid}</text>')
        o.append(f'<text x="{tx0+34}" y="{y+19}" font-size="12">{esc(nm)}</text>')
        if tid=='T1': ground_y=y+h
        y+=h
    # stair spiral line & dumbwaiter
    o.append(f'<path d="M{tx0+wdt-26} {ty0+6} ' + ''.join(f'l-14 {14} l14 {14} ' for _ in range(int((y-ty0)/28))) + '" fill="none" stroke="#8a806d" stroke-width="1.6"/>')
    o.append(f'<rect x="{tx0+4}" y="{ty0+28}" width="7" height="{ground_y-ty0-32}" fill="none" stroke="#6b3d8f" stroke-dasharray="3 2"/>')
    o.append(f'<text x="{tx0+wdt+14}" y="{ground_y-30}" font-size="10" fill="#6b3d8f" font-style="italic">dashed: dumbwaiter</text><text x="{tx0+wdt+14}" y="{ground_y-18}" font-size="10" fill="#6b3d8f" font-style="italic">shaft, T1 to T5</text>')
    # bridge from studio level
    by=ty0+46+12
    o.append(f'<path d="M{tx0+wdt} {by} h60 l6 5 l-4 4" stroke="#2d2a26" stroke-width="5" fill="none"/><text x="{tx0+wdt+4}" y="{by-8}" font-size="11">T4 gallery bridge</text>')
    o.append(f'<text x="{tx0+wdt+4}" y="{by+22}" font-size="10" font-style="italic" fill="#5a5142">breaks off; 40 ft gap</text><text x="{tx0+wdt+4}" y="{by+34}" font-size="10" font-style="italic" fill="#5a5142">to the chimney stack</text>')
    o.append(f'<line x1="{tx0-30}" y1="{ground_y}" x2="{tx0+wdt+40}" y2="{ground_y}" stroke="#4d6b3a" stroke-width="2"/><text x="{tx0-44}" y="{ground_y+4}" font-size="10" fill="#4d6b3a">ground</text>')
    o.append(f'<path d="M{tx0+wdt/2} {y} v28" stroke="#2d2a26" stroke-width="3" stroke-dasharray="4 3"/><text x="{tx0+wdt/2+6}" y="{y+22}" font-size="11">spiral on down to U8</text>')
    # legend of nodes
    ly=y+64
    o.append(f'<text x="{px}" y="{ly}" font-size="20">Courts of the maze</text>')
    names=[('M1','Lodge Gate'),('M2',"Vermeil's Shed"),('M3','The Long Allée'),('M4','Crossing of Four Urns'),('M5','The Cat Hedge'),
           ('M6','Allée of Strangers'),('M7',"Groom's Corner"),('M8','The Forty-Seventh Hedge'),('M9','Manor Forecourt'),('M10','The Burned Hall'),
           ('M11','The Chapel'),('M12','The Chimney Stack'),('M13','The Feeding Ground'),('M14','The Rath Wallow'),('M15','The Ice House'),
           ('M16','The Compost Terraces'),('M17','The Knot Garden'),('M18','The Wishing Well'),('M19',"Livia's Walk"),('M20','The Sundial Court'),
           ('M21','The Stray Wicket'),('M22','The Stone Face'),('M23','The Boar Hollow'),('M24',"Vermeil's Plot"),('M25','The Pickle Well'),('M26','The Looking-Glass Arbour'),('M27','The Rabbit Hole'),('T7','The Crow Parapet')]
    for i,(n,nm) in enumerate(names):
        col=i//14; row=i%14
        x=px+col*190; yy=ly+22+row*17
        o.append(f'<text x="{x}" y="{yy}" font-size="12.5"><tspan font-weight="bold">{n}</tspan>  {esc(nm)}</text>')
    ly+=22+14*17+14
    o.append(f'<circle cx="{px+8}" cy="{ly}" r="8" fill="none" stroke="#b3261e" stroke-width="1.6"/><text x="{px+24}" y="{ly+4}" font-size="12.5">Fire-hedge, numbered in order of death</text>')
    o.append(f'<polygon points="{px+2},{ly+18} {px+14},{ly+18} {px+8},{ly+28}" fill="#6b3d8f"/><text x="{px+24}" y="{ly+27}" font-size="12.5">Way down (to room in the key)</text>')
    o.append(f'<circle cx="{px+8}" cy="{ly+44}" r="8" fill="#f3e0e8" stroke="#7a2d52" stroke-width="1.4"/><text x="{px+24}" y="{ly+48}" font-size="12.5">Nook: a keyed dead end (new in this revision)</text>')
    o.append(f'<text x="{px}" y="{ly+72}" font-size="12" font-style="italic" fill="#5a5142">Run the maze as a pointcrawl between courts.</text>')
    o.append(f'<text x="{px}" y="{ly+88}" font-size="12" font-style="italic" fill="#5a5142">Every walk not joining two courts is a dead end.</text>')

# ---------------- Quiet Side (mirror) map ----------------
import re
def quiet():
    o=render(False)
    o.append('</svg>')
    svg='\n'.join(o)
    a=svg.index('<!--MAZE-->'); b=svg.index('<!--/MAZE-->')
    mid=svg[a:b]
    mid=re.sub(r'<text[^>]*>.*?</text>','',mid)
    cx=OX+TW*T/2
    svg=svg[:a]+f'<g transform="translate({2*cx},0) scale(-1,1)">'+mid+'</g>'+svg[b:]
    pal={'#3e6a33':'#8c9e8b','#35602c':'#82947f','#34592b':'#7c8e7a','#4f8042':'#a4b3a1','#4a7a3e':'#9aab97',
         '#ddd2b6':'#ebe9e3','#c9cf9f':'#dddfd5','#efe6cf':'#f1f0ec','#b4c38a':'#cdd2c5','#9aad6f':'#b9bfb0',
         '#23391d':'#a3aaa1','#2c4a24':'#6f7d6d','#d2ccbd':'#e1dfd9','#8b7152':'#b3aa9d','#6e5a41':'#a49c90'}
    for k,v in pal.items(): svg=svg.replace(k,v)
    svg=svg.replace('The Umberhall Garden','The Quiet Side of Umberhall')
    svg=svg.replace('As the camera obscura shows it, on a clear afternoon','Through the looking glass: left is right, and nothing makes a sound')
    NK=json.load(open(os.path.join(HERE,'nooks.json')))
    def mir(x,y): return 2*cx-x, y
    tc=cell_px(3,3); ch=ctr('M11'); sd=ctr('M20'); ar=cell_px(*NK['M26']['cell'])
    u16=cell_px(12,8); p19=cell_px(5,29)
    marks=[('Q1',mir(*ar),'the Arbour Glass'),('Q2',mir(*sd),'the household at tea'),('Q3',mir(tc[0],tc[1]),'the quiet tower'),
           ('Q4',mir(ch[0]+20,ch[1]),'the quiet chapel'),('Q5',mir(*u16),'Livia\u2019s glass (below)'),('Q6',mir(*p19),'the hunting glass (below)')]
    add=[]
    for q,(x,y),t in marks:
        dashed=' stroke-dasharray="3 2"' if 'below' in t else ''
        add.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#ffffff" stroke="#46505a" stroke-width="1.8"{dashed}/><text x="{x}" y="{y+4}" font-size="10.5" text-anchor="middle" font-weight="bold" fill="#2d3640">{q}</text>')
        add.append(f'<text x="{x+17}" y="{y+4}" font-size="11.5" font-style="italic" fill="#fff" stroke="#fff" stroke-width="3">{t}</text><text x="{x+17}" y="{y+4}" font-size="11.5" font-style="italic" fill="#2d3640">{t}</text>')
    svg=svg.replace('</svg>','\n'.join(add)+'\n</svg>')
    open('umberhall_quiet_side.svg','w').write(svg)

def main():
    for gm in (True,False):
        o=render(gm)
        if gm: side_panel_gm(o)
        o.append('</svg>')
        fn='umberhall_surface_gm.svg' if gm else 'umberhall_surface_player.svg'
        open(fn,'w').write('\n'.join(o))

    # route stats
    out=[]
    for ri,s in sorted(stats.items(), key=lambda kv:(kv[1]['from'],kv[1]['to'])):
        j=maze.route_junctions(owner,opened,cc,s['path'])
        out.append((s['from'],s['to'],s['cells']*10,j))
    json.dump(out,open('routes.json','w'))
    for r in out: print(r)
    quiet()

if __name__=='__main__':
    main()
