import math
W,H=1340,600
HC,LC,TC,EP="#58a6ff","#3fb950","#8b949e","#f85149"
INK,MUTED,BG="#12212e","#4e5b66","#f7f6f3"
PALE=0.28
Hx=1010-120; M=520
R=-30
def rot(p,a):
    a=math.radians(a);x,y=p;return (x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a))
def dom(x0,y0,x1,y1,c,op):
    return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="16" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-opacity="{min(1,op+0.25)}" stroke-width="2"/>'
def arm(ox,rot_,side,hot):
    hx=(-34,-2) if side>0 else (2,34); lx=(2,34) if side>0 else (-34,-2)
    return (f'<g transform="translate({ox},14) rotate({rot_})">'+dom(hx[0],18,hx[1],114,HC,PALE)+dom(lx[0],18,lx[1],114,LC,PALE)
            +dom(hx[0],122,hx[1],222,HC,1 if hot else PALE)+dom(lx[0],122,lx[1],222,LC,1 if hot else PALE)+'</g>')
tipl=(22+rot((0,224),-35)[0],14+rot((0,224),-35)[1])
tg=rot(tipl,R)
Ax,Ay=Hx-60-tg[0],M-180-tg[1]
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Archivo">',f'<rect width="{W}" height="{H}" fill="{BG}"/>']
s.append(f'<rect x="{Hx-300}" y="{M}" width="600" height="40" rx="20" fill="#e6e4dd" stroke="{MUTED}" stroke-width="2" stroke-dasharray="8 7"/>')
s.append(f'<text x="{Hx+280}" y="{M+29}" font-size="24" font-weight="500" fill="{MUTED}" text-anchor="end">Cancer cell surface</text>')
s.append(f'<line x1="{Hx}" y1="{M-8}" x2="{Hx}" y2="{M+64}" stroke="{TC}" stroke-opacity=".5" stroke-width="10" stroke-linecap="round"/>')
for cy,rx,ry,hot in [(M-410,54,54,0),(M-296,58,56,0),(M-180,58,56,1),(M-62,54,56,0)]:
    op=1 if hot else PALE
    s.append(f'<ellipse cx="{Hx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{TC}" fill-opacity="{op}" stroke="{TC}" stroke-opacity="{min(1,op+.25)}" stroke-width="2"/>')
g=[f'<g transform="translate({Ax:.1f},{Ay:.1f}) rotate({R})">']
for x0,x1 in ((-34,-2),(2,34)):
    g.append(dom(x0,-114,x1,-18,HC,PALE)+dom(x0,-222,x1,-122,HC,PALE))
g.append(arm(-22,35,-1,False)); g.append(arm(22,-35,1,True)); g.append('</g>')
s+=g
s.append(f'<ellipse cx="{Hx-58}" cy="{M-180}" rx="8" ry="30" fill="{EP}"/>')
def lab(x,y,t,c,a="start",w=600,sz=30): return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="{a}">{t}</text>'
def lead(x1,y1,x2,y2): return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{MUTED}" stroke-width="2"/>'
# hot VH/VL centres (local arm coords -> global)
def g2(p_arm):
    p=rot(p_arm,-35); p=(p[0]+22,p[1]+14); p=rot(p,R); return (p[0]+Ax,p[1]+Ay)
vh=g2((-18,172)); vl=g2((18,172))
s.append(lead(vl[0]-10,vl[1]-22,vl[0]-60,vl[1]-96)); s.append(lab(vl[0]-60,vl[1]-108,"Light chain","#2a8a3c","middle"))
s.append(lead(vh[0]-10,vh[1]+22,vh[0]-60,vh[1]+96)); s.append(lab(vh[0]-60,vh[1]+130,"Heavy chain","#2f7ad1","middle"))
s.append(lab(Hx+90,M-400,"HER2 antigen",INK,"start",600,34))
s.append(lab(Hx+90,M-366,"the target protein",MUTED,"start",500,24))
s.append(lab(Hx+90,M-172,"Interface","#c9362f","start",500,26))
s.append(lead(Hx-50,M-180,Hx+84,M-180))
st=rot((0,-170),R); st=(st[0]+Ax,st[1]+Ay)
s.append(lab(st[0]-70,st[1]-14,"An antibody",INK,"end",600,34))
s.append(lab(st[0]-70,st[1]+20,"two heavy chains,",MUTED,"end",500,24))
s.append(lab(st[0]-70,st[1]+50,"two light chains",MUTED,"end",500,24))
# legend
lx,ly=24,470
s.append(f'<rect x="{lx}" y="{ly-22}" width="44" height="26" rx="10" fill="{HC}"/>')
s.append(lab(lx+60,ly,"Darker: included in the prediction",INK,"start",500,26))
s.append(f'<rect x="{lx}" y="{ly+20}" width="44" height="26" rx="10" fill="{HC}" fill-opacity="{PALE}" stroke="{HC}" stroke-opacity=".53" stroke-width="2"/>')
s.append(lab(lx+60,ly+42,"Lighter: left out of the prediction",INK,"start",500,26))
s.append('</svg>')
open('dia.svg','w').write('\n'.join(s))
