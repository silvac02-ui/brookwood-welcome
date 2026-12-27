import re
K='#2a1a12'
o=[]
def P(pts,fill,sw=3,extra=''):
    o.append(f'<path d="M'+'L'.join(f'{x} {y}' for x,y in pts)+f'Z" fill="{fill}" stroke="{K}" stroke-width="{sw}" {extra}/>')
def L(x1,y1,x2,y2,c=K,w=3): o.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}" fill="none"/>')
def R(x,y,w,h,f,sw=3,rx=2): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{K}" stroke-width="{sw}"/>')
n=[0]
def lined(pts,fill,line,step,w=2,shingle=False):
    n[0]+=1;i=n[0]; xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    d='M'+'L'.join(f'{x} {y}' for x,y in pts)+'Z'
    o.append(f'<clipPath id="cb{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{fill}"/>')
    g=''; y=min(ys)+step; r=0
    while y<max(ys):
        g+=f'M{min(xs)} {y}H{max(xs)}'
        if shingle:
            x=min(xs)+(r%2)*17
            while x<max(xs): g+=f'M{x} {y}v{-step}'; x+=34
        y+=step; r+=1
    o.append(f'<path clip-path="url(#cb{i})" d="{g}" stroke="{line}" stroke-width="{w}" fill="none"/><path d="{d}" fill="none" stroke="{K}" stroke-width="3.5"/>')
W,WL,WD='#d9772f','#b45a1f','#b9601f'; S,SL='#53616d','#434f5a'; T='#a34f1c'; B='#2d3136'
# pines
def pine(x,b,h,c,c2):
    o.append(f'<rect x="{x-5}" y="{b-22}" width="10" height="24" fill="#4a3022"/>')
    for k in range(3):
        t=b-h+k*h*.24; w=h*(.17+.07*k); e=t+h*.40
        o.append(f'<path d="M{x} {t:.0f}L{x+w:.0f} {e:.0f}Q{x} {e+12:.0f} {x-w:.0f} {e:.0f}Z" fill="{c if k%2 else c2}"/>')
for a in [(165,590,330),(290,560,440),(420,560,400),(560,500,390),(960,500,400),(1150,600,430),(760,400,300)]: pine(*a,'#2c6549','#34745a')
# ground
o.append('<path d="M60 612Q240 578 520 592T1200 606V900H60Z" fill="#4b7a4c"/><path d="M60 668Q300 630 620 636T1200 640V900H60Z" fill="#3d464e"/>')
o.append('<g fill="#59646d">'+''.join(f'<ellipse cx="{(i*137)%1050+110}" cy="{672+(i*53)%190}" rx="{5+i%4}" ry="3"/>' for i in range(60))+'</g>')
# smoke
o.append('<g fill="#f6f0e2"><circle cx="1096" cy="128" r="11" opacity=".75"/><circle cx="1108" cy="106" r="14" opacity=".55"/><circle cx="1096" cy="84" r="17" opacity=".35"/></g>')
# chimney + wing
lined([(1060,152),(1122,152),(1104,400),(1100,590),(1056,590)],WD,WL,16); R(1054,142,74,13,B)
lined([(846,404),(1060,404),(1060,598),(846,598)],W,WL,17)
P([(255,590),(1100,590),(1098,645),(270,630)],'#c9bfae')
lined([(893,222),(1056,222),(1056,268),(1092,268),(1106,414),(860,414)],S,SL,18,2,True)
R(918,428,68,90,T); R(926,436,52,74,'#ffd773'); L(926,473,978,473,K,4)
# body
lined([(255,392),(848,392),(848,598),(255,598)],W,WL,17)
lined([(243,222),(496,212),(500,350),(247,350)],W,WL,17)
lined([(494,212),(600,150),(560,280),(494,264)],WD,WL,17)
lined([(480,255),(580,255),(585,360),(480,360)],WD,WL,17)
lined([(606,148),(908,132),(856,414),(540,408),(574,350),(543,262)],S,SL,18,2,True)
P([(900,132),(911,132),(859,424),(850,414)],T)
lined([(208,220),(370,162),(608,150),(500,208)],S,SL,15,2,True); P([(208,220),(500,208),(608,150),(611,158),(503,219),(210,229)],T)
lined([(148,390),(243,338),(425,346),(388,402)],S,SL,15,2,True); P([(148,388),(390,398),(388,408),(150,399)],T)
P([(548,404),(856,410),(856,422),(548,416)],T)
# entry stone, door
lined([(464,398),(604,398),(604,556),(464,556)],'#b79c7e','#7d6852',15,2,True)
R(504,412,50,144,'#c22f35'); R(514,424,30,116,'#bfe0ea'); o.append('<path d="M518 470l22-34M518 500l22-34" stroke="#fff" stroke-width="4" opacity=".7"/><circle cx="549" cy="492" r="3" fill="#f2c464"/>')
R(573,440,24,108,'#2f6f8f')
o.append('<g font-family="Inter,sans-serif" font-weight="800" font-size="15" fill="#fff" text-anchor="middle">'+''.join(f'<text x="585" y="{456+i*14.3:.0f}">{c}</text>' for i,c in enumerate('WELCOME'))+'</g>')
o.append('<circle cx="642" cy="436" r="24" fill="#ffe08a" opacity=".45"/>'); R(636,428,12,15,'#ffe9a8',2.5)
o.append('<text x="642" y="470" font-family="Inter,sans-serif" font-weight="800" font-size="23" fill="#2a1a12" text-anchor="middle">237</text>')
R(694,430,48,62,T); R(701,437,34,48,'#ffd773'); L(701,461,735,461,K,3)
# deck
P([(205,552),(832,552),(832,574),(205,574)],'#8f5a35'); P([(205,574),(832,574),(832,590),(205,590)],B)
def chair(x):
    o.append(f'<g stroke="{K}" stroke-width="2.5" fill="#3f5878"><path d="M{x} 540V506Q{x+20} 488 {x+40} 506V540Z"/><path d="M{x+13} 500v40M{x+27} 500v40" fill="none"/><rect x="{x-7}" y="534" width="54" height="9" rx="3"/><path d="M{x-4} 543v18M{x+44} 543v18" stroke-width="5"/><rect x="{x-11}" y="520" width="13" height="7" rx="3"/><rect x="{x+38}" y="520" width="13" height="7" rx="3"/></g>')
chair(628); chair(705)
for x in (202,300,414,554,676,816): R(x,404,13,186 if x not in(202,300) else 226,B,2)
for a,b in ((208,418),(562,826)):
    L(a,498,b,498,B,9); L(a,545,b,545,B,6)
    o.append('<path d="'+''.join(f'M{x} 500V545' for x in range(a+14,b,14))+f'" stroke="{B}" stroke-width="2.5"/>')
# steps
for i in range(6):
    y=572+i*17; x=424-i*10; w=130-i*1; R(x,y,w,9,'#b98455',2.5); 
for a,b in(((418,500),(364,600)),((560,500),(506,600))):
    L(*a,*b,B,10); L(a[0],a[1]+66,b[0],b[1]+66,B,9); R(b[0]-7,b[1]-6,14,82,B,2)
    o.append('<path d="'+''.join(f'M{a[0]+(b[0]-a[0])*t/5:.0f} {a[1]+(b[1]-a[1])*t/5:.0f}v64' for t in range(1,5))+f'" stroke="{B}" stroke-width="3"/>')
# gable
lined([(466,306),(548,306),(580,352),(552,414)],S,SL,15,2,True)
P([(464,328),(522,404),(410,404)],'#7a3d18')
P([(388,404),(462,304),(550,412),(536,416),(462,328),(404,408)],T)
o.append(f'<g fill="{T}" stroke="{K}" stroke-width="2.5">'+''.join(f'<path d="M{x1} {y1}A11 11 0 0 {s} {x2} {y2}"/>' for x1,y1,x2,y2,s in [(462,328,447,349,1),(447,349,431,371,1),(431,371,415,393,1),(462,328,480,349,0),(480,349,498,371,0),(498,371,516,393,0)])+'</g>')
R(400,402,148,10,B,2)
# flag
L(410,430,362,372,'#e9dcc0',5)
o.append(f'<clipPath id="fl"><path d="M366 378Q392 402 410 428Q392 470 372 534Q356 520 352 502Q366 440 366 378Z"/></clipPath><g clip-path="url(#fl)"><rect x="340" y="370" width="80" height="170" fill="#fff"/>'+''.join(f'<path d="M{352+i*13} 370L{330+i*13} 545" stroke="#d1343b" stroke-width="6.5"/>' for i in range(7))+'<path d="M340 370H420L398 450L346 425Z" fill="#2b4c9b"/><g fill="#fff">'+''.join(f'<circle cx="{x}" cy="{y}" r="2.6"/>' for x,y in[(372,396),(368,412),(382,408),(378,424),(392,420),(388,434),(366,426)])+f'</g></g><path d="M366 378Q392 402 410 428Q392 470 372 534Q356 520 352 502Q366 440 366 378Z" fill="none" stroke="{K}" stroke-width="3"/>')
# bushes
o.append(f'<g fill="#3f8a57" stroke="{K}" stroke-width="3"><path d="M222 640a22 22 0 0 1 8-40a26 26 0 0 1 48 0a22 22 0 0 1 10 40Z"/><path d="M584 646a20 20 0 0 1 8-36a24 24 0 0 1 44 0a20 20 0 0 1 8 36Z"/></g>')
def svg(vb,attrs=''): return f'<svg {attrs} viewBox="{vb}" preserveAspectRatio="xMaxYMin slice" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">'+''.join(o)+'</svg>'
