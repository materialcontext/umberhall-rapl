import math, random
S=15; OX,OY=50,120
MW,MH=58,44
SW,SH=1400,1150
FONT="Bitstream Charter, Charter, Georgia, serif"
rnd=random.Random(3)
NAVY='#1c3a5a'; ROCK='#3d6c99'; GRIDR='#5f8bb5'; ROOM='#f6f8fa'; GRIDW='#c3d4e6'; WATER='#b9d6ec'
def P(x,y): return OX+x*S, OY+y*S
ROOMS = {
 'U8':(8,1,7,5),'U10':(16,1,4,3),'U9':(16,6,4,4),'U1':(22,1,3,3),'U3':(21,5,6,3),'U2':(27,1,5,3),
 'U15':(28,5,3,3),'U4':(33,1,5,4),'U6':(33,7,5,3),'U7':(20,10,5,3),'U11':(39,12,3,3),'U5':(39,20,5,4),
 'R1':(33,21,2,2),'R2':(24,21,9,7),'R5':(35,24,3,3),'R8':(35,15,3,3),'R4':(43,11,5,5),'R3':(13,17,7,4),
 'R6':(13,23,5,3),'R7':(27,29,3,2),
 'U16':(11,7,4,3),'U17':(39,1,3,3),'U18':(1,8,3,3),'U19':(5,8,3,3),'U20':(2,12,4,3),
 'R9':(37,18,2,2),'R11':(28,17,4,3),'P17':(46,29,2,3),'P18':(23,37,4,3),'P19':(5,28,2,2),
 'P11':(1,26,3,4),'P15':(7,28,4,4),'P1':(20,29,5,3),'P8':(33,29,5,3),'P6':(41,29,4,3),'P9':(48,14,5,4),
 'P4':(3,37,4,3),'P7':(10,37,5,4),'P5':(18,37,4,3),'P3':(33,37,7,4),'P12':(42,37,3,3),'P14':(47,37,4,3),
}
CORR = [  # (points, style)
 ([(5.6,3.5),(8,3.5)],'n'), ([(15,2.5),(16,2.5)],'n'), ([(18,4),(18,6)],'n'), ([(20,6.5),(21,6.5)],'n'),
 ([(23.5,4),(23.5,5)],'n'), ([(26.5,5),(26.5,3.5),(27,3.5)],'n'), ([(29.5,4),(29.5,5)],'s'),
 ([(32,2.5),(33,2.5)],'n'), ([(35.5,5),(35.5,7)],'n'), ([(38,8.5),(40.5,8.5),(40.5,12)],'n'),
 ([(40.5,15),(40.5,20)],'n'), ([(36.5,10),(36.5,15)],'c'), ([(36.5,18),(36.5,24)],'c'),
 ([(38,16.5),(45.5,16.5),(45.5,16)],'b'), ([(33,25.5),(35,25.5)],'n'),
 ([(24,22.5),(21,22.5),(21,19.5),(20,19.5)],'n'), ([(15.5,21),(15.5,23)],'n'),
 ([(14.5,26),(14.5,29.5),(11,29.5)],'k'), ([(28.5,28),(28.5,29)],'c'), ([(28.5,31),(28.5,32.5)],'c'),
 ([(22.5,8),(22.5,10)],'n'), ([(17.5,10),(17.5,11.5),(20,11.5)],'n'),
 ([(22.5,13),(22.5,19)],'n'), ([(22.5,19),(22.5,26)],'b'), ([(22.5,26),(22.5,29)],'n'),
 ([(12.5,6),(12.5,7)],'n'), ([(15,8.5),(16,8.5)],'n'), ([(38,2.5),(39,2.5)],'n'),
 ([(9.5,6),(9.5,9.5),(8,9.5)],'n'), ([(5,9.5),(4,9.5)],'n'), ([(2.5,11),(2.5,12)],'n'), ([(6.5,11),(6.5,12.6),(6,12.6)],'g'),
 ([(37,19),(36.6,19)],'k'), ([(29.5,20),(29.5,21)],'w'),
 ([(47,32),(47,33)],'n'), ([(24.5,36),(24.5,37)],'n'),
 # pale road links
 ([(2.5,30),(2.5,33)],'n'), ([(2.5,26),(2.5,21),(0,21)],'n'), ([(8.5,32),(8.5,33)],'n'), ([(22.5,32),(22.5,33)],'n'),
 ([(35.5,32),(35.5,33)],'n'), ([(42.5,32),(42.5,33)],'n'), ([(50.5,18),(50.5,33)],'r'), ([(48.5,18),(48.5,18.5),(44.5,18.5)],'r'),
 ([(4.5,36),(4.5,37)],'n'), ([(12.5,36),(12.5,37)],'n'), ([(19.5,36),(19.5,37)],'n'), ([(28.5,36),(28.5,44)],'n'),
 ([(36,36),(36,37)],'n'), ([(43.5,36),(43.5,37)],'n'), ([(48.5,36),(48.5,37)],'n'),
]
def poly(pts): return ' '.join(f'{P(x,y)[0]:.1f},{P(x,y)[1]:.1f}' for x,y in pts)
def esc(s): return s.replace('&','&amp;')
o=[]
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{SW}" height="{SH}" viewBox="0 0 {SW} {SH}" font-family="{FONT}">')
o.append(f'''<defs>
<pattern id="rockgrid" width="{S}" height="{S}" patternUnits="userSpaceOnUse" x="{OX}" y="{OY}"><rect width="{S}" height="{S}" fill="{ROCK}"/><path d="M0 0 H{S} M0 0 V{S}" stroke="{GRIDR}" stroke-width="0.6"/></pattern>
<pattern id="roomgrid" width="{S}" height="{S}" patternUnits="userSpaceOnUse" x="{OX}" y="{OY}"><rect width="{S}" height="{S}" fill="{ROOM}"/><path d="M0 0 H{S} M0 0 V{S}" stroke="{GRIDW}" stroke-width="0.6"/></pattern>
<pattern id="water" width="{S}" height="{S}" patternUnits="userSpaceOnUse" x="{OX}" y="{OY}"><rect width="{S}" height="{S}" fill="{WATER}"/><path d="M2 6 q2.5 -2 5 0 t5 0" stroke="#7fb0d4" fill="none" stroke-width="0.8"/><path d="M0 0 H{S} M0 0 V{S}" stroke="#a5c6df" stroke-width="0.5"/></pattern>
<pattern id="paper" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#efe6cf"/><circle cx="2" cy="3" r="0.5" fill="#e0d4b4"/></pattern>
</defs>''')
o.append(f'<rect width="{SW}" height="{SH}" fill="#e9edf1"/>')
o.append(f'<rect x="{OX}" y="{OY}" width="{MW*S}" height="{MH*S}" fill="url(#rockgrid)" stroke="{NAVY}" stroke-width="2"/>')
# surface footprint ghost
o.append(f'<rect x="{P(0,0)[0]}" y="{P(0,0)[1]}" width="{48*S}" height="{36*S}" fill="none" stroke="#d7e4f0" stroke-width="1.2" stroke-dasharray="2 5"/>')
o.append(f'<text x="{P(47.8,35.6)[0]}" y="{P(47.8,35.6)[1]}" font-size="10" text-anchor="end" fill="#d7e4f0" font-style="italic">edge of the maze above</text>')
# Pale Road band
rx,ry=P(0,33); o.append(f'<rect x="{rx}" y="{ry}" width="{MW*S}" height="{3*S}" fill="url(#roomgrid)" stroke="{NAVY}" stroke-width="2"/>')
x0,y0=P(25,32); o.append(f'<rect x="{x0}" y="{y0}" width="{6*S}" height="{5*S}" fill="url(#roomgrid)" stroke="{NAVY}" stroke-width="2"/>')
x0,y0=P(25,33); o.append(f'<rect x="{x0+1}" y="{y0}" width="{6*S-2}" height="{3*S}" fill="url(#roomgrid)"/>')
for yy in (33.9,35.1):
    a=P(0,yy); b=P(MW,yy); o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#8a97a6" stroke-width="1.2"/>')
for k in range(0,MW*2):
    a=P(k/2,33.75); o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{a[0]}" y2="{a[1]+0.5*S}" stroke="#a7b1bd" stroke-width="1"/>')
    a=P(k/2,34.95); o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{a[0]}" y2="{a[1]+0.5*S}" stroke="#a7b1bd" stroke-width="1"/>')
# corridors: outline pass, fill pass
for pts,st in CORR:
    if st=='b': continue
    o.append(f'<polyline points="{poly(pts)}" fill="none" stroke="{NAVY}" stroke-width="{S+3}" stroke-linecap="square" stroke-linejoin="miter"/>')
for pts,st in CORR:
    col={'c':WATER,'r':'#f3dcd5'}.get(st,ROOM)
    if st=='b':
        o.append(f'<polyline points="{poly(pts)}" fill="none" stroke="{ROOM}" stroke-width="{S*0.45}" stroke-dasharray="4 4"/>'); continue
    if st=='g':
        o.append(f'<polyline points="{poly(pts)}" fill="none" stroke="#e9dcf5" stroke-width="{S-2}" stroke-linecap="square"/>')
        o.append(f'<polyline points="{poly(pts)}" fill="none" stroke="#6b3d8f" stroke-width="2" stroke-dasharray="4 3"/>'); continue
    if st=='w':
        o.append(f'<polyline points="{poly(pts)}" fill="none" stroke="{WATER}" stroke-width="{S-2}" stroke-linecap="square"/>')
        a,b=P(*pts[0]); o.append(f'<path d="M{a-6} {b+3} q3 -4 6 0 t6 0" stroke="{NAVY}" fill="none" stroke-width="1.4"/>'); continue
    if st=='k':
        o.append(f'<polyline points="{poly(pts)}" fill="none" stroke="{ROOM}" stroke-width="{S-2}" stroke-linecap="square"/>')
        o.append(f'<polyline points="{poly(pts)}" fill="none" stroke="{NAVY}" stroke-width="2.4" stroke-dasharray="1.5 4"/>'); continue
    o.append(f'<polyline points="{poly(pts)}" fill="none" stroke="{col}" stroke-width="{S-2}" stroke-linecap="square" stroke-linejoin="miter"/>')
# rooms
fills={'R2':'water','R1':'water','R5':'roomgrid','R8':'water','R7':'water','R9':'water','R11':'water'}
for n,(x,y,w,h) in ROOMS.items():
    X,Y=P(x,y)
    f=fills.get(n,'roomgrid')
    if n=='P9': f='roomgrid'
    o.append(f'<rect x="{X}" y="{Y}" width="{w*S}" height="{h*S}" fill="url(#{f})" stroke="{NAVY}" stroke-width="2.2"/>')
# tower base
tx,ty=P(3.5,3.5); o.append(f'<circle cx="{tx}" cy="{ty}" r="{2.3*S}" fill="url(#roomgrid)" stroke="{NAVY}" stroke-width="2.6"/>')
o.append(f'<path d="M{tx} {ty} m0 -{1.6*S} a{1.6*S} {1.6*S} 0 1 1 -{1.6*S} {1.6*S}" fill="none" stroke="{NAVY}" stroke-width="1.4"/>')
# --- room dressing ---
def stairs(x,y,w,h,n=5,vertical=True):
    X,Y=P(x,y)
    for k in range(n+1):
        if vertical: o.append(f'<line x1="{X}" y1="{Y+k*h*S/n}" x2="{X+w*S}" y2="{Y+k*h*S/n}" stroke="{NAVY}" stroke-width="1"/>')
        else: o.append(f'<line x1="{X+k*w*S/n}" y1="{Y}" x2="{X+k*w*S/n}" y2="{Y+h*S}" stroke="{NAVY}" stroke-width="1"/>')
stairs(22.6,13,1.0,3,6)            # ramp head
stairs(22.2,1.2,1.6,1.2,4)          # U1 stair stub
for i in range(30):                 # rubble in U1
    X,Y=P(22+rnd.random()*3,1.5+rnd.random()*2.4); o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{1+rnd.random()*2:.1f}" fill="#9aa7b4"/>')
for i in range(3):                  # pillars R2
    for j in range(2):
        X,Y=P(26.5+i*2.5,23.2+j*2.6); o.append(f'<rect x="{X-4}" y="{Y-4}" width="8" height="8" fill="{NAVY}"/>')
X,Y=P(34,22); o.append(f'<circle cx="{X}" cy="{Y}" r="{0.8*S}" fill="none" stroke="{NAVY}" stroke-width="1.5"/>')
X,Y=P(35.5,1); o.append(f'<path d="M{X-1.2*S} {Y} a{1.2*S} {1.2*S} 0 0 0 {2.4*S} 0" fill="#d9c4b0" stroke="{NAVY}" stroke-width="1.6"/>')  # oven
for i in range(4):                  # wine racks
    X,Y=P(27.3+i*1.2,1.3); o.append(f'<rect x="{X}" y="{Y}" width="{0.5*S}" height="{2.4*S}" fill="#c9d6e3" stroke="{NAVY}" stroke-width="0.8"/>')
X,Y=P(21.4,6); o.append(f'<rect x="{X}" y="{Y}" width="{5.2*S}" height="{0.9*S}" fill="#dfe7ef" stroke="{NAVY}" stroke-width="1"/>')  # long table
for i in range(8):
    X,Y=P(21.8+i*0.65,6.45); o.append(f'<circle cx="{X}" cy="{Y}" r="2.2" fill="{NAVY}"/>')
for i in range(3):                  # easels U8
    X,Y=P(9.5+i*1.8,3.0); o.append(f'<path d="M{X} {Y+8} l6 -14 l6 14 M{X+2} {Y} h8" stroke="{NAVY}" fill="none" stroke-width="1.2"/>')
X,Y=P(12.8,4.3); o.append(f'<rect x="{X}" y="{Y}" width="12" height="12" fill="#a7c39a" stroke="{NAVY}"/>')  # green chair
for i in range(3):                  # vats U9
    X,Y=P(17+i*1.1,8.3); o.append(f'<circle cx="{X}" cy="{Y}" r="6" fill="#d9a441" stroke="{NAVY}"/>')
X,Y=P(17.3,1.5); o.append(f'<rect x="{X}" y="{Y}" width="{1.4*S}" height="{1.2*S}" fill="none" stroke="#b8862b" stroke-width="3"/>')  # empty frame
for i in range(5):                  # ice blocks
    X,Y=P(39.4+(i%3)*1.4,20.6+(i//3)*1.5); o.append(f'<rect x="{X}" y="{Y}" width="14" height="12" fill="#e4f2fb" stroke="#7fa8c8"/>')
for i in range(6):                  # roots R3
    X,Y=P(13.4+i*1.1,17.1); o.append(f'<path d="M{X} {Y} q4 12 -2 22 q6 10 1 20" stroke="#7a5a3a" fill="none" stroke-width="1.6"/>')
for i in range(9):                  # warren burrows
    X,Y=P(43.5+rnd.random()*4,11.5+rnd.random()*4); o.append(f'<ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="4" ry="2.6" fill="#5b4a3a"/>')
for i in range(5):                  # grubs R6
    X,Y=P(13.6+rnd.random()*3.8,23.5+rnd.random()*2); o.append(f'<ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="6" ry="2.4" fill="#e8dfc5" stroke="#8a7b5c" transform="rotate({rnd.randint(0,170)} {X:.1f} {Y:.1f})"/>')
X,Y=P(35.6,24.6); o.append(f'<rect x="{X}" y="{Y}" width="{1.8*S}" height="7" fill="#8a97a6"/><circle cx="{X+6}" cy="{Y+14}" r="4" fill="none" stroke="{NAVY}" stroke-width="1.5"/><circle cx="{X+20}" cy="{Y+14}" r="4" fill="none" stroke="{NAVY}" stroke-width="1.5"/>')
for i in range(6):                  # coffin berths
    X,Y=P(33.4+i*1.1,37.3); o.append(f'<rect x="{X}" y="{Y}" width="{0.8*S}" height="{1.8*S}" rx="3" fill="#dfe7ef" stroke="{NAVY}" stroke-width="1"/>')
for i in range(4):                  # stalls
    X,Y=P(33.2+i*1.2,29.2); o.append(f'<rect x="{X}" y="{Y}" width="{1.1*S}" height="{1.7*S}" fill="none" stroke="{NAVY}" stroke-width="1"/>')
X,Y=P(42.9,30.4); o.append(f'<circle cx="{X}" cy="{Y}" r="{1.2*S}" fill="#c98b8b" stroke="{NAVY}" stroke-width="1.5"/>')  # blood cistern
X,Y=P(9,30); o.append(f'<circle cx="{X}" cy="{Y}" r="{1.4*S}" fill="#fff6c8" stroke="#c9a227" stroke-width="2"/>')    # sun shaft
for k in range(8):
    a=k*math.pi/4; o.append(f'<line x1="{X+22*math.cos(a)}" y1="{Y+22*math.sin(a)}" x2="{X+28*math.cos(a)}" y2="{Y+28*math.sin(a)}" stroke="#c9a227" stroke-width="1.5"/>')
for i in range(40):                 # collapse east
    X,Y=P(53.5+rnd.random()*4.3,32.3+rnd.random()*4.4); o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{1.2+rnd.random()*2.6:.1f}" fill="#8796a6"/>')
X,Y=P(27.3,33.8); o.append(f'<rect x="{X}" y="{Y}" width="5" height="{1.4*S}" fill="{NAVY}"/><path d="M{X-8} {Y+3} h22 M{X-4} {Y+10} h18" stroke="{NAVY}" stroke-width="2"/>')  # signpost
X,Y=P(43.5,38); o.append(f'<circle cx="{X}" cy="{Y}" r="5" fill="#f0e3a1" stroke="{NAVY}"/>')   # shrine lamp
X,Y=P(49.8,37.3); o.append(f'<rect x="{X}" y="{Y}" width="12" height="16" fill="#e8d9b0" stroke="#8a6b2a" stroke-width="2"/>') # painted door
X,Y=P(50.5,15.8); o.append(f'<rect x="{X-9}" y="{Y-9}" width="18" height="18" fill="#2b2522" stroke="#b3261e" stroke-width="2"/>')  # digger shaft
# red flags along digger tunnel & face progress ticks
for (x,y) in ((50.5,22),(50.5,27),(46.5,18.5)):
    X,Y=P(x,y); o.append(f'<path d="M{X} {Y} v-10 l7 3 l-7 3" fill="#c0392b" stroke="#6b1d14"/>')
X,Y=P(44.5,18.5); o.append(f'<line x1="{X}" y1="{Y-9}" x2="{X}" y2="{Y+9}" stroke="#b3261e" stroke-width="3"/>')

# chute from sundial (one-way)
a=P(24.2,18.6); b=P(25.6,21.6)
o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#f2e8b0" stroke-width="3" stroke-dasharray="5 3"/>')
o.append(f'<polygon points="{b[0]-5},{b[1]-6} {b[0]+5},{b[1]-4} {b[0]+1},{b[1]+4}" fill="#f2e8b0"/>')
# up markers
def up(x,y,label,dx=10,dy=4,col='#fff3c4'):
    X,Y=P(x,y)
    o.append(f'<polygon points="{X-6},{Y+5} {X+6},{Y+5} {X},{Y-6}" fill="{col}" stroke="{NAVY}" stroke-width="1"/>')
    o.append(f'<text x="{X+dx}" y="{Y+dy}" font-size="10.5" fill="#fff3c4" font-weight="bold">{label}</text>')
up(4.9,1.3,'T1',-6,-9); up(23.5,1.0,'M10',8,-2); up(35.5,0.5,'M12 flue',14,4); up(43.3,23.3,'M15',9,4); up(34,21.8,'M18',10,-8)
up(47.2,12.3,'M14',8,4); up(9,28.6,'M5 grate',-14,-14); up(24.2,18.2,'M20',-30,-2)
up(50.5,14.2,'surface',-18,-12)
# secret door marker
X,Y=P(29.5,4.5); o.append(f'<rect x="{X-6}" y="{Y-5}" width="12" height="10" fill="{ROOM}" stroke="{NAVY}"/><text x="{X}" y="{Y+4}" font-size="10" text-anchor="middle" font-weight="bold" fill="{NAVY}">S</text>')
# off-map labels
def lbl(x,y,t,anchor='start',size=11,col='#f3f6f9',it=True):
    X,Y=P(x,y); o.append(f'<text x="{X}" y="{Y}" font-size="{size}" text-anchor="{anchor}" fill="{col}"{" font-style=\"italic\"" if it else ""}>{esc(t)}</text>')
lbl(0.3,20.4,'to the Forest Castle (Mirch)')
lbl(29.2,43.4,'south: the Heart Queen’s marches, Oswin’s venue')
lbl(57.8,38.2,'east: the Pale Court,','end'); lbl(57.8,39.2,'the long dark','end')
lbl(0.3,42.6,'west: Pale estates','start')
lbl(22.1,27.6,'ramp passes beneath','end',size=9.5); lbl(38.2,17.6,'culvert beneath',size=9.5)
lbl(51,24.5,'Hearts’ cutting',size=10); lbl(44.2,20.9,'day 2: into U5',size=9.5,col='#fde2dc')
lbl(15.0,28.4,'grub-crawl',size=9.5)

# ---- v2 dressing ----
X,Y=P(11.3,7.3); o.append(f'<rect x="{X}" y="{Y}" width="{0.4*S}" height="{2.3*S}" fill="#cfe3ef" stroke="#6f8ea3" stroke-width="1.5"/>')  # Livia's glass
X,Y=P(39.3,1.3)
for i in range(3): o.append(f'<circle cx="{X+8+i*13}" cy="{Y+10}" r="5" fill="#f0d98a" stroke="{NAVY}"/>')     # cheeses
o.append(f'<rect x="{X+2}" y="{Y+24}" width="{2.6*S}" height="8" fill="#ffffff" stroke="{NAVY}"/>')              # china shelf
for (rx_,ry_) in ((1,8),(5,8),(2,12)):
    X,Y=P(rx_,ry_); o.append(f'<rect x="{X+3}" y="{Y+3}" width="{(4 if ry_==12 else 3)*S-6}" height="{3*S-6}" fill="none" stroke="#6b3d8f" stroke-width="1" stroke-dasharray="2 2"/>')
X,Y=P(38,18.9); o.append(f'<circle cx="{X}" cy="{Y}" r="6" fill="#9aa35a" stroke="{NAVY}"/>')     # pickle well
X,Y=P(28.3,17.3); o.append(f'<path d="M{X} {Y+10} q6 -6 12 0 t12 0 t12 0 t12 0" stroke="#e8f0f7" fill="none" stroke-width="1.3"/>')
X,Y=P(46.2,29.3); o.append(f'<rect x="{X}" y="{Y}" width="{1.6*S}" height="{2.4*S}" fill="#f3e3c3" stroke="#8a6b2a" stroke-width="1.5"/><text x="{X+12}" y="{Y+22}" font-size="8" text-anchor="middle" fill="#8a6b2a">shop</text>')
X,Y=P(23.4,37.4); o.append(f'<rect x="{X}" y="{Y}" width="{3.2*S}" height="{1.2*S}" rx="4" fill="#ffffff" stroke="{NAVY}"/>')
for i in range(5): o.append(f'<circle cx="{X+6+i*10}" cy="{Y+9}" r="2.4" fill="#c98b8b"/>')
X,Y=P(5.2,28.2); o.append(f'<rect x="{X}" y="{Y}" width="{0.5*S}" height="{1.6*S}" fill="#cfe3ef" stroke="#8a1c1c" stroke-width="2"/>')   # red king's glass
# siphon: water channel crossing the crossroads
a=P(28.5,32.2); b=P(30.2,32.2); c=P(30.2,36.8)
o.append(f'<polyline points="{a[0]},{a[1]} {b[0]},{b[1]} {c[0]},{c[1]}" fill="none" stroke="#7fb0d4" stroke-width="6"/>')
o.append(f'<polyline points="{a[0]},{a[1]} {b[0]},{b[1]} {c[0]},{c[1]}" fill="none" stroke="{NAVY}" stroke-width="1" stroke-dasharray="2 2"/>')
# mouse-size drain Z1
pts=[(27.2,21),(27.2,14),(26.4,8.6)]
o.append(f'<polyline points="{poly(pts)}" fill="none" stroke="#d9b36b" stroke-width="2" stroke-dasharray="1 3"/>')
lbl(27.5,15.5,'Z1: mouse-size drain,',size=9.5,col='#f3e3b0'); lbl(27.5,16.3,'down to the vault',size=9.5,col='#f3e3b0')
up(13.8,8.3,'M11 (S)',8,4); up(38.2,18.3,'M25',9,-6)
X,Y=P(25.6,36.6); o.append(f'<polygon points="{X-5},{Y-6} {X+5},{Y-6} {X},{Y+4}" fill="#fff3c4" stroke="{NAVY}"/>')
lbl(19.0,41.2,'rabbit hole from M27 drops here',size=9.5,col='#fff3c4')
lbl(30.8,31.7,'water crosses; road dives under',size=9,col='#e8f0f7')
# badges
cent={n:(x+w/2,y+h/2) for n,(x,y,w,h) in ROOMS.items()}
cent['T6']=(3.5,5.4); cent['P2']=(26.2,35.9); cent['P13']=(55.5,31.2); cent['P10']=(45.8,19.9); cent['P16']=(31.4,34.6); cent['R10']=(31.2,20.6); cent['Z2']=(20.3,4.6)
off={'U8':(0,-1.6),'U4':(0,0.8),'U3':(-1.9,-0.9),'U2':(0,0.3),'R2':(-2.5,-1.8),'U9':(-0.6,-1.2),'U10':(-1.2,0),'P15':(1.1,-0.9),'U5':(1,0.8),'P9':(-1.2,0),'R4':(-1.5,-0.5),'P3':(0,0.8),'P6':(-1,0),'R9':(0.9,-0.9),'P17':(0,1.6),'P19':(-0.8,-1.2),'U17':(0,0.3),'R11':(-0.5,-0.3)}
for n,(x,y) in cent.items():
    dx,dy=off.get(n,(0,0)); X,Y=P(x+dx,y+dy)
    new = n in ('U16','U17','U18','U19','U20','R9','R10','R11','P16','P17','P18','P19','Z2')
    o.append(f'<circle cx="{X}" cy="{Y}" r="11.5" fill="{"#f3e0e8" if new else "#fffdf6"}" stroke="{"#7a2d52" if new else NAVY}" stroke-width="1.6"/><text x="{X}" y="{Y+3.6}" font-size="9.8" text-anchor="middle" font-weight="bold" fill="{NAVY}">{n}</text>')
# frame link markers
X,Y=P(17.9,0.4); o.append(f'<text x="{X}" y="{Y}" font-size="10" fill="#fff3c4" font-weight="bold">frame: X1</text>')
X,Y=P(49.8,41.3); o.append(f'<text x="{X}" y="{Y}" font-size="10" fill="#fff3c4" font-weight="bold">painted door: X2</text>')
# ---------- title ----------
o.append(f'<text x="{OX}" y="58" font-size="34" fill="{NAVY}">Beneath Umberhall</text>')
o.append(f'<text x="{OX+2}" y="86" font-size="15" font-style="italic" fill="#46627f">The Undercroft, the Root Cisterns, and a stretch of the Pale Road. One square = 10 ft; north is up; aligned beneath the maze.</text>')
# scale
sx,sy=OX,OY+MH*S+34
o.append(f'<g stroke="{NAVY}"><line x1="{sx}" y1="{sy}" x2="{sx+10*S}" y2="{sy}"/>'+''.join(f'<line x1="{sx+k*S}" y1="{sy-4}" x2="{sx+k*S}" y2="{sy+4}"/>' for k in range(11))+'</g>')
o.append(f'<text x="{sx}" y="{sy+18}" font-size="12" fill="{NAVY}">0</text><text x="{sx+10*S-24}" y="{sy+18}" font-size="12" fill="{NAVY}">100 ft</text>')
# ---------- right panel ----------
px=OX+MW*S+40
def box(x,y,w,h,fill,stroke,title,sub):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    o.append(f'<text x="{x+12}" y="{y+24}" font-size="17" fill="{stroke}">{esc(title)}</text>')
    for i,line in enumerate(sub): o.append(f'<text x="{x+12}" y="{y+42+i*14}" font-size="11" font-style="italic" fill="{stroke}">{esc(line)}</text>')
# Vault inset
vy=OY-10; box(px,vy,440,250,'#ece6f3','#4a2466','The vault, 40 ft below the Undercroft',
   ['The Stair of Sittings runs 200 ft north from the Sundial Court','and ends beneath the Servants’ Hall (U3). No other way in, save X5.'])
def vrect(x,y,w,h,f='#fbf9fd'): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="#4a2466" stroke-width="2"/>')
gx,gy=px+30,vy+110
vrect(gx,gy+40,210,28)                             # U12 gallery
for k in range(9): o.append(f'<line x1="{gx+k*9}" y1="{gy+40}" x2="{gx+k*9}" y2="{gy+68}" stroke="#4a2466" stroke-width="1"/>')
for k in range(7): o.append(f'<rect x="{gx+90+k*16}" y="{gy+42}" width="9" height="6" fill="#6b4a3a"/>')  # burned portraits
vrect(gx+210,gy+30,40,48)                          # U13 door room
o.append(f'<rect x="{gx+248}" y="{gy+44}" width="6" height="20" fill="#4a2466"/>')
vrect(gx+254,gy-10,140,128)                        # U14
for i,(ox_,oy_) in enumerate(((20,20),(60,14),(100,22),(20,90),(104,92))):
    o.append(f'<rect x="{gx+254+ox_}" y="{gy-10+oy_}" width="22" height="16" fill="#f3e9c9" stroke="#8a6b2a" stroke-width="1.5"/>')
o.append(f'<rect x="{gx+300}" y="{gy+40}" width="46" height="34" fill="#a7c39a" stroke="#8a6b2a" stroke-width="3"/>')
o.append(f'<text x="{gx+323}" y="{gy+85}" font-size="9.5" text-anchor="middle" fill="#4a2466" font-style="italic">the green chair</text>')
o.append(f'<rect x="{gx+270}" y="{gy+100}" width="14" height="10" fill="#fbf9fd" stroke="#4a2466"/>')
for k in range(3): o.append(f'<line x1="{gx+273+k*4}" y1="{gy+100}" x2="{gx+273+k*4}" y2="{gy+110}" stroke="#4a2466"/>')
o.append(f'<circle cx="{gx+277}" cy="{gy+124}" r="10" fill="#f3e0e8" stroke="#7a2d52" stroke-width="1.4"/><text x="{gx+277}" y="{gy+127.5}" font-size="9" text-anchor="middle" font-weight="bold">Z3</text>')
o.append(f'<polygon points="{gx-12},{gy+48} {gx-2},{gy+54} {gx-12},{gy+60}" fill="#4a2466"/><text x="{gx-22}" y="{gy+84}" font-size="10" fill="#4a2466">from M20</text>')
for n,(x,y) in (('U12',(gx+60,gy+54)),('U13',(gx+230,gy+95)),('U14',(gx+380,gy+2))):
    o.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#fffdf6" stroke="#4a2466" stroke-width="1.6"/><text x="{x}" y="{y+3.6}" font-size="9.8" text-anchor="middle" font-weight="bold" fill="#4a2466">{n}</text>')
o.append(f'<path d="M{gx+394} {gy+54} h24" stroke="#8a6b2a" stroke-width="2" stroke-dasharray="3 3"/><text x="{gx+392}" y="{gy+132}" font-size="10" fill="#8a6b2a" text-anchor="end" font-style="italic">back of the canvas: X5</text>')
# Unfinished inset (sketchy)
uy=vy+270; box(px,uy,440,330,'url(#paper)','#6e5a3c','The Unfinished (reached through paint)',
   ['Rooms of Umberhall the painter never finished. Drawn in charcoal;','nothing here is quite real, and neither are you, for long.'])
def wob(x,y,w,h,col='#5c4a30'):
    pts=[]
    for (ax,ay,bx,by) in ((x,y,x+w,y),(x+w,y,x+w,y+h),(x+w,y+h,x,y+h),(x,y+h,x,y)):
        for t in range(6):
            f=t/6; pts.append((ax+(bx-ax)*f+rnd.uniform(-1.6,1.6), ay+(by-ay)*f+rnd.uniform(-1.6,1.6)))
    s=' '.join(f'{a:.1f},{b:.1f}' for a,b in pts)
    o.append(f'<polygon points="{s}" fill="#f7f0de" fill-opacity=".75" stroke="{col}" stroke-width="1.4"/>')
    s2=' '.join(f'{a+rnd.uniform(-2,2):.1f},{b+rnd.uniform(-2,2):.1f}' for a,b in pts)
    o.append(f'<polygon points="{s2}" fill="none" stroke="{col}" stroke-width="0.7" opacity=".6"/>')
bx,by=px+20,uy+74
X={'X7':(bx+18,by+100,86,34),'X1':(bx+10,by+20,90,60),'X2':(bx+140,by+10,120,80),'X3':(bx+150,by+140,100,70),'X4':(bx+300,by+150,110,90),'X5':(bx+310,by+20,90,70),'X6':(bx+20,by+150,100,80)}
links=[('X2','X7'),('X1','X2'),('X2','X3'),('X3','X6'),('X3','X4'),('X4','X5')]
def c(n): x,y,w,h=X[n]; return x+w/2,y+h/2
for a,b in links:
    (ax,ay),(bx2,by2)=c(a),c(b); o.append(f'<path d="M{ax} {ay} Q{(ax+bx2)/2+rnd.uniform(-20,20)} {(ay+by2)/2+rnd.uniform(-20,20)} {bx2} {by2}" stroke="#5c4a30" stroke-width="7" fill="none" opacity=".25"/><path d="M{ax} {ay} L{bx2} {by2}" stroke="#5c4a30" stroke-width="1.2" stroke-dasharray="6 3" fill="none"/>')
for n,(x,y,w,h) in X.items():
    wob(x,y,w,h, '#9a8f84' if n=='X4' else '#5c4a30')
    o.append(f'<circle cx="{x+w/2}" cy="{y+h/2}" r="12" fill="#fffdf6" stroke="#5c4a30" stroke-width="1.4"/><text x="{x+w/2}" y="{y+h/2+3.6}" font-size="9.8" text-anchor="middle" font-weight="bold" fill="#5c4a30">{n}</text>')
notes=[(X['X7'],'battle canvases'),(X['X1'],'from U10’s empty frame'),(X['X2'],'painted door: P14'),(X['X5'],'cut through: U14'),(X['X4'],'blank: depthcrawl'),(X['X6'],'the studio that was')]
for (x,y,w,h),t in notes:
    o.append(f'<text x="{x+w/2}" y="{y+h+14}" font-size="10" text-anchor="middle" fill="#6e5a3c" font-style="italic">{esc(t)}</text>')
# legend
ly=uy+350
o.append(f'<text x="{px}" y="{ly}" font-size="17" fill="{NAVY}">Key to marks</text>')
items=[('rect','#fff3c4','Way up (to the room named)'),('water',WATER,'Water: culvert or cistern'),('dash',ROOM,'Passes beneath another passage'),
       ('crawl',ROOM,'Crawl: squeeze, one at a time'),('red','#f3dcd5','The Hearts’ cutting (grows daily)'),('s',ROOM,'Secret door'),('g','#e9dcf5','Door with its own gravity (U18–U20)'),('new','#f3e0e8','Area new in this revision')]
for i,(k,col,t) in enumerate(items):
    y=ly+18+i*20; x=px
    if k=='rect': o.append(f'<polygon points="{x},{y+5} {x+12},{y+5} {x+6},{y-6}" fill="{col}" stroke="{NAVY}"/>')
    elif k in ('water','red'): o.append(f'<rect x="{x}" y="{y-6}" width="22" height="11" fill="{col}" stroke="{NAVY}"/>')
    elif k=='dash': o.append(f'<rect x="{x}" y="{y-6}" width="22" height="11" fill="{ROCK}"/><line x1="{x}" y1="{y}" x2="{x+22}" y2="{y}" stroke="{ROOM}" stroke-width="5" stroke-dasharray="4 4"/>')
    elif k=='crawl': o.append(f'<rect x="{x}" y="{y-6}" width="22" height="11" fill="{ROOM}" stroke="{NAVY}"/><line x1="{x}" y1="{y}" x2="{x+22}" y2="{y}" stroke="{NAVY}" stroke-width="2" stroke-dasharray="1.5 4"/>')
    elif k=='g': o.append(f'<rect x="{x}" y="{y-6}" width="22" height="11" fill="{col}" stroke="#6b3d8f" stroke-dasharray="3 2"/>')
    elif k=='new': o.append(f'<circle cx="{x+8}" cy="{y}" r="7" fill="{col}" stroke="#7a2d52" stroke-width="1.4"/>')
    else: o.append(f'<rect x="{x}" y="{y-6}" width="14" height="11" fill="{ROOM}" stroke="{NAVY}"/><text x="{x+7}" y="{y+3}" font-size="9" text-anchor="middle" font-weight="bold">S</text>')
    o.append(f'<text x="{x+32}" y="{y+4}" font-size="12" fill="{NAVY}">{esc(t)}</text>')
# name list at bottom
names=[('T6','Tower cellar'),('U1','Collapsed Stair'),('U2','Wine Cellar'),('U3','Servants’ Hall'),('U4','Kitchen & Bake Oven'),('U5','Ice Cellar'),
('U6','Stillroom & Laundry'),('U7','Guest Descent'),('U8','Lower Studio'),('U9','Varnish Room'),('U10','Framing Shop'),('U11','Cold Passage'),
('U12','Stair of Sittings'),('U13','Vault Door'),('U14','The Vault'),('U15','Strongroom'),('R1','Well Bottom'),('R2','Great Cistern'),('R3','Root Gallery'),
('R4','Rath Warren'),('R5','Sluice Room'),('R6','Grub Nursery'),('R7','Overflow Culvert'),('R8','Laundry Culvert'),('P1','Umberhall Spur Gate'),
('P2','The Crossroads'),('P3','The Lidded Rest'),('P4','The Tollhouse'),('P5','Post Station'),('P6','Blood Cistern'),('P7','The Pawns’ Barracks'),
('P8','Night-Horse Stable'),('P9','The Spade Camp'),('P10','The Diggers’ Face'),('P11','The Forest Turn'),('P12','Shrine of the Sunless Saint'),
('P13','The Long Dark'),('P14','The Mile-House'),('P15','The Sun-Trap'),('P16','The Siphon'),('P17','The Merchant'),('P18','The Tea Siding'),('P19','The Red King’s Glass'),('U16','Livia’s Dressing Room'),('U17','Cheese Room & China'),('U18','Inverted Parlour'),('U19','Inverted Library'),('U20','Inverted Model Room'),('R9','The Pickle Well'),('R10','The Rippling Wall'),('R11','The Water House Hide'),('Z1','The Long Drain'),('Z2','The Wainscot Court'),('Z3','The Grate')]
ny=sy+44
cols=4; per=math.ceil(len(names)/cols)
for i,(n,t) in enumerate(names):
    col=i//per; row=i%per
    o.append(f'<text x="{OX+col*222}" y="{ny+row*17}" font-size="12" fill="{NAVY}"><tspan font-weight="bold">{n}</tspan>  {esc(t)}</text>')
o.append('</svg>')
open('umberhall_underground_gm.svg','w').write('\n'.join(o))
