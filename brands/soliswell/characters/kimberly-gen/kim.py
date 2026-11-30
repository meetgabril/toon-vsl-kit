import math, sys, json
INK='#221E1B'; SKIN='#EDB48A'; SKIN2='#DE9A70'; BLUSH='#F4977A'
HAIR='#5E2F20'; HAIR2='#8A4326'; HAIRHI='#B8693A'; HAIRD='#3F1D14'
CARD='#D9683F'; CARD2='#B9532F'; CARDHI='#E88459'
TEE='#34302D'; PANTS='#A9C4A3'; PANTS2='#8FAE8A'; SHOE='#FFFDF9'; SOLE='#F2E9DA'
GOLD='#F2A93B'; LILAC='#B7A1E3'; LILAC2='#8F78C9'
SW=7  # main outline

def P(x,y): return f'{x:.1f},{y:.1f}'
def path(d,fill='none',stroke=INK,sw=SW,extra=''):
    s=f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else 'stroke="none"'
    return f'<path d="{d}" fill="{fill}" {s} {extra}/>'
def circ(x,y,r,fill,stroke=INK,sw=SW):
    s=f'stroke="{stroke}" stroke-width="{sw}"' if stroke else 'stroke="none"'
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {s}/>'
def ell(x,y,rx,ry,fill,stroke=INK,sw=SW,rot=0):
    s=f'stroke="{stroke}" stroke-width="{sw}"' if stroke else 'stroke="none"'
    t=f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" {s}{t}/>'

# ---------- IK ----------
def ik(S,T,l1,l2,side=None):
    dx,dy=T[0]-S[0],T[1]-S[1]; d=math.hypot(dx,dy); d=max(min(d,l1+l2-0.5),abs(l1-l2)+1)
    ux,uy=dx/math.hypot(dx,dy),dy/math.hypot(dx,dy)
    a=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(l1*l1-a*a,0))
    bx,by=S[0]+a*ux,S[1]+a*uy
    c1=(bx+h*(-uy),by+h*ux); c2=(bx-h*(-uy),by-h*ux)
    if abs(ux)<.4: E=c1 if abs(c1[0]-350)>abs(c2[0]-350) else c2     # hanging: elbow outward
    else: E=c1 if c1[1]>c2[1] else c2                                 # reaching: elbow low
    W=(S[0]+ux*d,S[1]+uy*d)
    return E,W

# ---------- hands (local coords: wrist at 0,0, fingers point +x) ----------
def hand(kind):
    if kind=='point':
        return (path('M2,-17 Q40,-24 46,-12 L96,-7 Q108,-2 96,5 L50,9 Q42,22 24,22 Q2,22 2,0 Z',SKIN)+
                path('M44,-12 Q54,-4 46,6',stroke=INK,sw=4)+path('M34,6 Q40,14 34,20',stroke=INK,sw=3.5)+
                ell(20,-19,13,8,SKIN,INK,SW-1.5,-15))
    if kind=='open':
        f=''
        for a,l in ((-34,34),(-12,40),(10,38),(32,30)):
            r=math.radians(a); f+=f'<g transform="translate(34 0) rotate({a})">'+path('M0,-8 L%d,-8 Q%d,0 %d,8 L0,8 Z'%(l,l+8,l),SKIN,INK,SW-2)+'</g>'
        return f+path('M0,-22 Q40,-26 44,0 Q40,26 0,22 Z',SKIN)+ell(26,-26,15,8,SKIN,INK,SW-1.5,-35)
    if kind=='fist':
        return path('M0,-20 Q34,-28 44,-8 Q50,4 40,16 Q24,26 0,20 Z',SKIN)+path('M38,-12 Q28,-4 36,6',INK,INK,3.5)+path('M30,-16 Q20,-6 28,4',INK,INK,3)+ell(10,-24,14,8,SKIN,INK,SW-1.5,-10)
    if kind=='thumb':
        return path('M0,-14 Q34,-20 44,-4 Q50,8 40,18 Q24,26 0,20 Z',SKIN)+path('M36,-4 Q28,4 34,12',INK,INK,3.5)+path('M12,-14 Q10,-44 26,-58 Q42,-60 38,-44 L36,-16',SKIN)
    return path('M0,-18 Q34,-24 44,-4 Q48,12 34,20 Q16,24 0,18 Z',SKIN)+ell(14,-22,13,8,SKIN,INK,SW-1.5,-10)

def arm(S,T,side,kind,wdt=62,l1=124,l2=114,cuff=True):
    E,W=ik(S,T,l1,l2,side)
    ang=math.degrees(math.atan2(W[1]-E[1],W[0]-E[0]))
    g=''
    poly=f'M{P(*S)} L{P(*E)} L{P(*W)}'
    # sleeve tube
    g+=path(poly,'none',INK,wdt+SW*2-2)
    g+=path(poly,'none',CARD,wdt)
    # fold highlight on upper arm
    ux,uy=E[0]-S[0],E[1]-S[1]; n=math.hypot(ux,uy); nx,ny=-uy/n,ux/n
    g+=path(f'M{P(S[0]+ux*.12+nx*wdt*.28,S[1]+uy*.12+ny*wdt*.28)} L{P(S[0]+ux*.8+nx*wdt*.28,S[1]+uy*.8+ny*wdt*.28)}','none',CARDHI,6)
    # cuff
    fx,fy=W[0]-E[0],W[1]-E[1]; fn=math.hypot(fx,fy); fx/=fn; fy/=fn
    c0=(W[0]-fx*30,W[1]-fy*30)
    g+=path(f'M{P(*c0)} L{P(*W)}','none',INK,wdt+SW*2-2+2)
    g+=path(f'M{P(*c0)} L{P(*W)}','none','#C95C37',wdt+2)
    for k in (10,20):
        cx_,cy_=W[0]-fx*k,W[1]-fy*k; g+=path(f'M{P(cx_-fy*(wdt/2),cy_+fx*(wdt/2))} L{P(cx_+fy*(wdt/2),cy_-fx*(wdt/2))}','none','#8C3F22',2.5)
    hd=f'<g transform="translate({W[0]:.1f} {W[1]:.1f}) rotate({ang:.1f}) scale(1.28)">'+hand(kind)+'</g>'
    return g,hd,(E,W,ang)

# ---------- face ----------
def brows(kind,dy=0):
    L={'happy':(-2,-2),'soft':(0,0)}
    b=''
    def br(x0,x1,y,a0,a1):
        return path(f'M{x0},{y+a0} Q{(x0+x1)/2},{y-9+(a0+a1)/2} {x1},{y+a1}',stroke=HAIRD,sw=7)
    y=231+dy
    if kind=='worried': return br(288,330,y+2,2,-9)+br(372,414,y-9,-9,2)[0:0] + br(372,414,y+2,-9,2)
    if kind=='angry': return br(288,330,y,-6,5)+br(372,414,y,5,-6)
    if kind=='up': return br(288,330,y-8,2,-2)+br(372,414,y-8,-2,2)
    if kind=='tired': return br(288,330,y+4,0,3)+br(372,414,y+4,3,0)
    if kind=='one': return br(288,330,y,0,0)+br(372,414,y-12,2,-4)
    return br(288,330,y,2,-2)+br(372,414,y,-2,2)

def eye(x,y,kind,dx=0,dy=0,k=1.0):
    if kind=='closed':  # happy arc ^
        return path(f'M{x-17},{y+4} Q{x},{y-17} {x+17},{y+4}','none',INK,6)
    if kind=='calm':
        return path(f'M{x-16},{y-2} Q{x},{y+12} {x+16},{y-2}','none',INK,6)
    if kind=='half':
        return (ell(x+dx,y+4,11,10,INK,None)+'<ellipse cx="%s" cy="%s" rx="4" ry="4" fill="#fff"/>'%(x+dx+3,y+1)+
                path(f'M{x-17},{y-4} L{x+17},{y-4}','none',INK,6)+f'<path d="M{x-17},{y-4} Q{x},{y-20} {x+17},{y-4} Z" fill="{SKIN}" />'+path(f'M{x-17},{y-4} L{x+17},{y-4}','none',INK,6))
    r=1.18 if kind=='wide' else 1.0
    s=ell(x+dx,y+dy,12.5*r*k,16.5*r*k,INK,None)
    s+=ell(x+dx+4,y+dy-5,4.2,4.8,'#fff',None)+ell(x+dx-4,y+dy+6,2,2.2,'#fff',None)
    s+=path(f'M{x-16},{y-9} Q{x},{y-22} {x+16},{y-9}','none',INK,5.5)   # lash line
    s+=path(f'M{x+14},{y-9} L{x+21},{y-14}','none',INK,4)
    return s

def mouth(kind):
    if kind in('happy','laugh'):
        h=30 if kind=='happy' else 40
        d=f'M318,322 Q350,{322+h*1.5} 382,322 Q350,{328} 318,322 Z'
        return (f'<path d="M316,322 Q350,330 384,322 Q372,{322+h} 350,{322+h} Q328,{322+h} 316,322 Z" fill="#7A2A20" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                f'<path d="M321,324 Q350,332 379,324 Q376,336 350,336 Q324,336 321,324 Z" fill="#fff"/>'
                f'<ellipse cx="350" cy="{322+h-6}" rx="14" ry="7" fill="#E8735A"/>'
                +path('M316,322 Q350,330 384,322','none',INK,6))
    if kind=='smile': return path('M326,328 Q350,350 374,328','none',INK,6.5)
    if kind=='smirk': return path('M328,334 Q352,346 376,324','none',INK,6.5)
    if kind=='worried': return path('M330,343 Q350,330 370,343','none',INK,6.5)
    if kind=='flat': return path('M333,336 L367,336','none',INK,6.5)
    if kind=='tired': return path('M332,338 Q350,334 368,342','none',INK,6.5)
    if kind=='o': return ell(350,338,9,12,'#7A2A20',INK,6)
    return path('M326,328 Q350,350 374,328','none',INK,6.5)

EXPR={ # eyes, brows, mouth, blush
 'happy':('open','happy','happy',1),'smile':('open','soft','smile',1),'proud':('closed','soft','happy',1),
 'cheeky':('wink','one','smirk',1),'hopeful':('open','up','smile',1),'worried':('open','worried','worried',0),
 'tired':('half','tired','tired',0),'surprised':('wide','up','o',1),'laugh':('closed','happy','laugh',1),
 'calm':('calm','soft','smile',1),'serious':('open','soft','flat',0),'driven':('open','angry','smile',1)}

def head(expr='smile',tilt=0,look=(0,0),brow_dy=0):
    ek,bk,mk,bl=EXPR[expr]; lx,ly=look
    g=''
    # hair back (behind head and neck)
    g+=path('M236,236 C214,140 290,100 352,100 C424,100 490,140 466,250 C486,320 498,396 486,448 C476,478 440,466 424,424 C410,404 400,380 396,372 L304,372 C300,380 290,404 276,424 C260,466 224,478 214,448 C202,396 214,320 236,236 Z',HAIR)
    g+=path('M262,330 C250,380 252,420 262,452','none',HAIRD,5)+path('M440,330 C452,380 450,420 440,452','none',HAIRD,5)
    # ears + earrings
    g+=ell(238,282,13,20,SKIN)+ell(462,282,13,20,SKIN)
    # head
    g+=path('M350,130 C418,130 466,178 466,250 C466,326 418,378 350,378 C282,378 234,326 234,250 C234,178 282,130 350,130 Z',SKIN)
    # cheek shade + blush
    if bl: g+=ell(285,318,24,13,BLUSH,None,rot=-6)+ell(415,318,24,13,BLUSH,None,rot=6)
    g=g.replace('<ellipse cx="285"','<ellipse opacity=".55" cx="285"').replace('<ellipse cx="415"','<ellipse opacity=".55" cx="415"')
    # brows, eyes
    g+=brows(bk,brow_dy)
    if ek=='wink':
        g+=eye(310,276,ek if False else 'open',lx,ly)+eye(392,276,'closed')
    else: g+=eye(310,276,ek,lx,ly)+eye(392,276,ek,lx,ly)
    # nose
    g+=path('M346,300 Q352,308 360,303','none',SKIN2 if False else '#C4825A',5)
    g+=mouth(mk)
    # glasses
    gl=f'stroke="{LILAC2}" stroke-width="5" fill="#ffffff" fill-opacity=".16"'
    g+=f'<circle cx="310" cy="276" r="37" {gl}/><circle cx="392" cy="276" r="37" {gl}/>'
    g+=path('M347,268 Q351,261 355,268','none',LILAC2,5)+path('M273,268 L238,262','none',LILAC2,5)+path('M429,268 L462,262','none',LILAC2,5)
    g+=f'<path d="M285,252 Q298,243 312,246" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/><path d="M367,252 Q380,243 394,246" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>'
    # front hair: parted at the crown, swept fringe, forehead stays open
    g+=path('M231,266 C208,146 290,94 352,94 C428,94 492,146 469,266 L460,240 C450,206 420,170 384,158 Q356,150 334,140 Q304,166 276,194 Q248,216 231,266 Z',HAIR2)
    g+=path('M334,140 Q342,122 348,98','none',HAIRD,4)
    g+=path('M312,114 C340,122 372,134 410,166','none',HAIRHI,5)+path('M290,128 C262,150 246,190 240,226','none',HAIRHI,5)+path('M430,150 C452,176 462,206 464,238','none',HAIRHI,4)
    # hoops
    g+=path('M232,300 a11,14 0 1 0 0.1,0','none',GOLD,5)+path('M468,300 a11,14 0 1 0 0.1,0','none',GOLD,5)
    return f'<g transform="translate(350 392) scale(1.16) rotate({tilt}) translate(-350 -392)">{g}</g>'

def lock(tilt=0):  # hair draped over viewer-left shoulder (drawn after arms)
    return f'<g transform="translate(350 392) scale(1.16) rotate({tilt}) translate(-350 -392)">'+path('M250,296 C226,330 206,400 222,488 C248,512 284,490 288,446 C268,420 262,370 274,320 Z',HAIR)+path('M232,384 C224,426 226,456 236,478','none',HAIRHI,4)+'</g>'

ANK=1010
def body(lean=0):
    g=''
    g+=path(f'M256,742 L240,{ANK} L366,{ANK} L350,742 Z',PANTS)
    g+=path(f'M350,742 L366,{ANK} L460,{ANK} L444,742 Z',PANTS)
    g+=path(f'M352,760 L358,{ANK-10}','none',PANTS2,5)+path(f'M298,790 L286,{ANK-14}','none',PANTS2,4)+path(f'M408,790 L420,{ANK-14}','none',PANTS2,4)
    g+=path(f'M276,{ANK} L276,{ANK+30} L330,{ANK+30} L330,{ANK} Z',SKIN)+path(f'M388,{ANK} L388,{ANK+30} L440,{ANK+30} L440,{ANK} Z',SKIN)
    y=ANK+22
    g+=path(f'M252,{y} Q244,{y+52} 282,{y+54} L346,{y+54} Q366,{y+52} 364,{y+32} Q350,{y+6} 330,{y+2} Z',SHOE)+path(f'M250,{y+38} L364,{y+38}','none',CARD,6)
    g+=path(f'M462,{y} Q470,{y+52} 432,{y+54} L368,{y+54} Q348,{y+52} 350,{y+32} Q364,{y+6} 388,{y+2} Z',SHOE)+path(f'M464,{y+38} L350,{y+38}','none',CARD,6)
    # tee + yoke (shoulders)
    g+=path('M268,436 L432,436 L436,780 L264,780 Z',TEE)
    g+=path('M296,372 L404,372 L458,452 L242,452 Z',CARD)
    g+=path('M266,738 L434,738 L436,764 L264,764 Z',PANTS2)
    g+=path('M254,444 C232,520 228,660 232,806 L322,806 C316,700 318,560 312,452 Z',CARD)
    g+=path('M446,444 C468,520 472,660 468,806 L378,806 C384,700 382,560 388,452 Z',CARD)
    g+=path('M312,452 C316,560 316,700 322,806','none',CARD2,6)+path('M388,452 C384,560 384,700 378,806','none',CARD2,6)
    g+=path('M246,520 C242,600 240,700 242,796','none',CARDHI,5)+path('M454,520 C458,600 460,700 458,796','none',CARDHI,5)
    g+=path('M258,664 L298,664 L300,716 L262,716 Z','none',CARD2,5)+path('M442,664 L402,664 L400,716 L438,716 Z','none',CARD2,5)
    g+=path('M316,376 L316,432 Q350,472 384,432 L384,376 Z',SKIN)+path('M318,392 Q350,412 382,392','none',SKIN2,0)
    g+=path('M322,418 Q350,470 378,418 L388,440 Q350,500 312,440 Z',TEE)
    g+=path('M322,418 Q350,470 378,418','none',INK,6)
    g+=path('M328,430 Q350,488 372,430','none',GOLD,3.5)
    g+=circ(350,492,8,GOLD,INK,3.5)
    for a in range(0,360,45):
        r=math.radians(a); g+=path(f'M{350+math.cos(r)*11:.1f},{492+math.sin(r)*11:.1f} L{350+math.cos(r)*17:.1f},{492+math.sin(r)*17:.1f}','none',GOLD,3.5)
    return g

PLATE=lambda cx,cy,r: (f'<g>'+circ(cx,cy,r,'#FFFDF9',INK,SW)+circ(cx,cy,r*.78,'#FFFDF9',INK,3.5)+
    f'<path d="M{cx-r*.7},{cy} A{r*.7},{r*.7} 0 0 1 {cx+r*.7},{cy} Z" fill="#8FAE8B" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    f'<path d="M{cx},{cy} L{cx+r*.7},{cy} A{r*.7},{r*.7} 0 0 1 {cx},{cy+r*.7} Z" fill="#D9683F" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    f'<path d="M{cx},{cy} L{cx},{cy+r*.7} A{r*.7},{r*.7} 0 0 1 {cx-r*.7},{cy} Z" fill="#F2A93B" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    '</g>')

SL=(268,468); SR=(432,468)   # viewer-left / viewer-right shoulders
def polar(S,deg,L=250): r=math.radians(deg); return (S[0]+L*math.cos(r),S[1]+L*math.sin(r))
HIP_L=(258,740); HIP_R=(442,740)

POSES={
 'stand':  dict(L=('down',None),R=('down',None),expr='smile'),
 'hip':    dict(L=('hip',None),R=('down',None),expr='smile'),
 'wave':   dict(L=('down',None),R=('abs',(540,300),'open'),expr='happy'),
 'point':  dict(L=('hip',None),R=('ang',0,'point'),expr='happy'),   # viewer-right arm
 'present':dict(L=('hip',None),R=('ang',0,'open'),expr='smile'),
 'cheer':  dict(L=('abs',(150,230),'open'),R=('abs',(550,230),'open'),expr='laugh'),
 'think':  dict(L=('hip',None),R=('abs',(388,404),'fist'),expr='hopeful'),
 'shrug':  dict(L=('abs',(150,560),'open'),R=('abs',(550,560),'open'),expr='worried'),
 'thumbs': dict(L=('hip',None),R=('abs',(520,420),'thumb'),expr='proud'),
 'plate':  dict(L=('abs',(244,704),'open'),R=('abs',(456,704),'open'),expr='happy',plate=True),
}

def render(pose='stand',expr=None,ang=None,flip=False,look=None,tilt=None,shadow=True,w=700,h=1180):
    p=dict(POSES[pose]); ex=expr or p['expr']
    # left arm (viewer-left)
    def A(spec,S):
        k=spec[0]
        if k=='down': r=arm(S,(S[0]+(-12 if S[0]<350 else 12),S[1]+232),0,'relax')
        elif k=='hip': r=arm(S,((296,660) if S[0]<350 else (404,660)),0,'fist')
        elif k=='abs': r=arm(S,spec[1],0,spec[2])
        else:
            a=spec[1] if ang is None else ang
            r=arm(S,polar(S,a,226),0,spec[2])
        return r[0],r[1]
    sL,hL=A(p['L'],SL); sR,hR=A(p['R'],SR)
    lk=look or ((0,0))
    tl=tilt if tilt is not None else 0
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-130 0 960 {h}" width="960" height="{h}"><g transform="translate(0 6)">'
    if shadow: svg+=f'<ellipse cx="350" cy="{ANK+76}" rx="150" ry="15" fill="#221E1B" opacity=".14"/>'
    svg+=body()+head(ex,tl,lk)+sL+sR
    if p.get('plate'): svg+=PLATE(350,636,120)
    svg+=hL+hR
    svg+=lock(tl)+'</g></svg>'
    if flip: svg=svg.replace('<g transform="translate(0 6)">','<g transform="translate(700 6) scale(-1 1)">',1)
    return svg
if __name__=='__main__':
    pose=sys.argv[1]; out=sys.argv[2]; expr=sys.argv[3] if len(sys.argv)>3 else None
    open(out,'w').write(render(pose,expr))

def bust(expr='smile',w=360):
    svg=render('stand',expr,shadow=False)
    return svg.replace('viewBox="-130 0 960 1180" width="960" height="1180"','viewBox="168 14 364 470" width="364" height="470"')
