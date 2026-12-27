import math,random
K='#2a1a12'
class A:
    def __init__(s,pre): s.o=[];s.n=0;s.pre=pre
    def add(s,x): s.o.append(x)
    def P(s,pts,f,sw=2,st=K,x=''): s.add('<path d="M'+'L'.join(f'{a} {b}' for a,b in pts)+f'Z" fill="{f}" stroke="{st}" stroke-width="{sw}" {x}/>')
    def L(s,pts,c=K,w=2): s.add('<path d="M'+'L'.join(f'{a} {b}' for a,b in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}"/>')
    def R(s,x,y,w,h,f,sw=2,rx=1,st=K): s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}"/>')
    def C(s,x,y,r,f,sw=0,op=1): s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{K}" stroke-width="{sw}" opacity="{op}"/>')
    def clip(s,pts,f,d,c,w=1.2,sw=2):
        s.n+=1;i=f'{s.pre}{s.n}';q='M'+'L'.join(f'{a} {b}' for a,b in pts)+'Z'
        s.add(f'<clipPath id="{i}"><path d="{q}"/></clipPath><path d="{q}" fill="{f}"/><path clip-path="url(#{i})" d="{d}" stroke="{c}" stroke-width="{w}" fill="none"/><path d="{q}" fill="none" stroke="{K}" stroke-width="{sw}"/>')
    def H(s,p,f,c,st): 
        xs=[a for a,_ in p];ys=[b for _,b in p]; s.clip(p,f,''.join(f'M{min(xs)} {y}H{max(xs)}' for y in range(int(min(ys))+st,int(max(ys)),st)),c)
    def V(s,p,f,c,st):
        xs=[a for a,_ in p];ys=[b for _,b in p]; s.clip(p,f,''.join(f'M{x} {min(ys)}V{max(ys)}' for x in range(int(min(xs))+st,int(max(xs)),st)),c)
    def S(s,p,f='#56636f',c='#455160',st=9):
        xs=[a for a,_ in p];ys=[b for _,b in p];d='';r=0
        for y in range(int(min(ys))+st,int(max(ys))+st,st):
            d+=f'M{min(xs)} {y}H{max(xs)}'+''.join(f'M{x} {y}v-{st}' for x in range(int(min(xs))+(r%2)*9,int(max(xs)),18)); r+=1
        s.clip(p,f,d,c)
    def pine(s,x,b,h,c,c2):
        s.R(x-3,b-10,6,12,'#4a3022',0)
        for k in range(3):
            t=b-h+k*h*.24;w=h*(.17+.07*k);e=t+h*.4
            s.add(f'<path d="M{x} {t:.0f}L{x+w:.0f} {e:.0f}Q{x} {e+7:.0f} {x-w:.0f} {e:.0f}Z" fill="{c if k%2 else c2}"/>')
    def tree(s,x,b,h,c,c2):
        s.R(x-4,b-h*.55,8,h*.55,'#5a3b26',0)
        for dx,dy,r,q in((-.17,.62,.2,c),(.17,.6,.21,c2),(0,.8,.24,c),(.03,.58,.17,c2)): s.C(round(x+dx*h),round(b-dy*h),round(r*h),q)
    def flag(s,x,y,k=1):
        s.n+=1;i=f'{s.pre}f{s.n}';q='M4 4Q18 12 26 26Q18 50 8 84Q0 76 -4 64Q4 34 4 4Z'
        s.add(f'<g transform="translate({x} {y}) scale({k})"><path d="M30 34L2 0" stroke="#e9dcc0" stroke-width="3"/><clipPath id="{i}"><path d="{q}"/></clipPath><g clip-path="url(#{i})"><rect x="-10" width="44" height="90" fill="#fff"/>'+''.join(f'<path d="M{-6+j*8} -4L{-16+j*8} 92" stroke="#d1343b" stroke-width="4"/>' for j in range(7))+'<path d="M-6 0H30L20 36L-6 26Z" fill="#2b4c9b"/><g fill="#fff"><circle cx="8" cy="12" r="1.7"/><circle cx="7" cy="21" r="1.7"/><circle cx="14" cy="17" r="1.7"/><circle cx="13" cy="26" r="1.7"/><circle cx="19" cy="22" r="1.7"/></g></g>'+f'<path d="{q}" fill="none" stroke="{K}" stroke-width="2"/></g>')
    def win(s,x,y,w,h,g,fr='#fff',tr='#84431f'):
        s.R(x-4,y-4,w+8,h+8,tr); s.R(x,y,w,h,g,2,1,fr); s.L([(x,y+h/2),(x+w,y+h/2)],fr,2); s.L([(x+w/2,y),(x+w/2,y+h)],fr,2)
    def adir(s,x,y,f='#b0713d',k=1): s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{K}" stroke-width="2" fill="{f}"><path d="M0 0L-3-26Q9-34 21-26L18 0Z"/><path d="M5-1L4-28M13-1L14-28" fill="none" stroke-width="1.4"/><rect x="-5" y="-4" width="28" height="6" rx="2"/><path d="M-3 2v11M21 2v11" stroke-width="3"/><rect x="-8" y="-12" width="9" height="4"/><rect x="17" y="-12" width="9" height="4"/></g>')
def front(a,glow='#ffd773',tr='#84431f'):
    """Brookwood from the drive: long roof, barnwood gable, rust skirt, corner porch"""
    a.S([(62,62),(380,62),(446,166),(0,166)])
    a.R(8,166,232,66,'#d5d0c1'); a.H([(8,166),(240,166),(240,232),(8,232)],'#d5d0c1','#b9b3a2',8)
    a.V([(8,232),(240,232),(240,292),(8,292)],'#94421f','#6d2d14',9)
    a.R(240,166,196,126,'#4b3a30')                       # porch, in shade
    a.H([(292,166),(436,166),(436,286),(292,286)],'#bdb7a6','#a39d8c',8)
    a.R(250,186,36,104,'#26394a'); a.R(256,194,24,62,'#bfe0ea',1.5); a.C(281,244,2,'#f2c464')
    a.C(296,192,15,'#ffe08a',0,.5); a.R(292,186,8,12,'#ffe9a8',1.5)
    a.win(308,196,34,44,glow)
    a.V([(90,166),(172,56),(254,166)],'#7a5238','#553522',8)
    for x,c in((116,'#8d6749'),(140,'#65432c'),(172,'#967152'),(196,'#6b4a33'),(212,'#8d6749')): 
        t=166-(1-abs(x+4-172)/82)*110; a.add(f'<path d="M{x} 164V{t+8:.0f}h7V164Z" fill="{c}"/>')
    a.P([(80,166),(172,46),(264,166),(253,166),(172,61),(91,166)],'#2f3d4a')
    a.R(84,162,176,8,tr)
    for x in(4,86,236): a.R(x,168,9,124,tr)
    a.win(30,190,34,38,glow); a.win(134,196,56,34,glow)
    a.P([(122,178),(202,178),(210,190),(114,190)],'#56636f'); a.L([(124,190),(130,204)],tr,4); a.L([(200,190),(194,204)],tr,4)
    a.R(0,162,82,7,'#2f3d4a'); a.R(262,162,184,7,'#2f3d4a')
    # porch post, rail, step
    a.R(232,286,206,7,'#c79a5d'); a.R(300,169,9,120,'#c79a5d'); a.R(426,169,9,120,'#c79a5d')
    a.R(306,246,122,7,'#d8ab6b'); a.R(306,274,122,6,'#d8ab6b'); a.L([(x,253) for x in(320,)]+[(320,274)])
    a.add('<path d="'+''.join(f'M{x} 253V274' for x in range(318,426,10))+f'" stroke="{K}" stroke-width="1.6"/>')
    a.R(242,291,54,7,'#b98455')
    a.flag(292,186,.95)
def wrap(a,cls='cabart'): return f'<svg class="{cls}" viewBox="0 0 540 417" preserveAspectRatio="xMaxYMin slice" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">'+''.join(a.o)+'</svg>'
def opt1():
    a=A('b1'); 
    for x,b,h in((30,250,190),(105,240,215),(215,230,205),(300,230,225),(400,240,235),(505,300,270)): a.pine(x,b,h,'#2c6549','#34745a')
    for x,b,h in((60,240,170),(455,300,215)): a.tree(x,b,h,'#4c8a4f','#3f7a48')
    a.add('<path d="M0 286Q200 270 540 282V417H0Z" fill="#4b7a4c"/><path d="M150 298L330 298Q430 340 540 356V417H20Q90 340 150 298Z" fill="#454f57"/><path d="M96 344Q260 338 430 340M52 384Q260 376 540 384" stroke="#384148" stroke-width="2.5" fill="none"/>')
    a.add('<g transform="translate(-4 24) scale(.91)">'); front(a); a.add('</g>')
    for x in(22,56,100,186): a.add(f'<path d="M{x-14} 300a10 10 0 0 1 3-17a13 13 0 0 1 24 0a10 10 0 0 1 3 17Z" fill="#3f8a57" stroke="{K}" stroke-width="2"/>')
    for x in(14,30,50,64,94,108,180,194): a.C(x,290,2.6,'#f2c464')
    return wrap(a)
def opt2():
    a=A('b2'); random.seed(4)
    a.add('<rect width="540" height="417" fill="#1b2c4a"/><rect y="150" width="540" height="150" fill="#2d3f5e"/>')
    for i in range(34): a.C(random.randint(6,534),random.randint(4,95),random.choice((1,1.4,2)),'#fff4cf',0,.85)
    a.C(496,42,19,'#fbeec2'); a.C(488,37,17,'#1b2c4a')
    for x,b,h in((12,300,235),(330,300,275),(400,300,250),(470,300,265),(528,300,235),(62,300,250)): a.pine(x,b,h,'#17392f','#1d463a')
    a.add('<path d="M0 306Q200 296 540 304V417H0Z" fill="#23412f"/>')
    W,WL,PO='#cbc3ae','#aaa28e','#e0b170'
    # roofs + gable
    a.S([(40,58),(480,58),(520,122),(4,122)],'#4c5866','#3c4754')
    a.V([(18,122),(470,122),(470,206),(18,206)],W,WL,12); a.V([(18,214),(470,214),(470,300),(18,300)],W,WL,12)
    a.P([(70,122),(172,22),(274,122)],'#6b4229'); a.P([(112,118),(172,58),(232,118)],'#ffce6b')
    a.L([(172,24),(172,120)],'#8a5a36',6); a.L([(118,112),(172,58),(226,112)],'#8a5a36',5)
    a.L([(154,84),(190,84)],K,4); a.L([(160,79),(184,89)],K,3); a.C(172,84,4,K)
    a.P([(58,126),(172,12),(286,126),(272,126),(172,27),(72,126)],'#3d6285')
    a.R(70,118,204,11,'#a98a68')
    a.R(2,118,58,8,'#3d6285'); a.R(284,118,238,8,'#3d6285')
    # upstairs
    g='#ffd773'
    a.R(118,138,108,68,'#3a2c25'); a.R(122,142,22,40,g); a.R(200,142,22,40,g)
    for x in(148,173): a.R(x,142,23,64,'#26394a'); a.R(x+5,148,13,50,g,1.5,1,'#fff')
    a.win(34,146,30,34,g); a.win(284,146,22,40,g)
    # downstairs
    a.win(50,236,28,32,g); a.R(82,232,26,68,'#26394a'); a.R(87,238,16,54,g,1.5); a.win(228,236,34,32,g); a.R(268,232,26,68,'#26394a'); a.R(273,238,16,54,g,1.5)
    a.adir(24,284,'#a5673a',.85)
    a.R(117,246,20,44,'#cf3038'); a.L([(127,248),(127,288)],'#fff',3); a.C(127,258,4.5,'#1c1c1c',1.5)
    a.add(f'<path d="M146 292Q142 232 180 230Q218 232 214 292" fill="#33261f" stroke="{K}" stroke-width="3"/><path d="M151 276Q152 240 180 238Q208 240 209 276Z" fill="#6b5848"/>'); a.R(148,272,64,14,'#f3efe4',2,6); a.R(186,260,15,13,'#cf3038',1.5,3); a.R(168,259,17,14,'#efe4cc',1.5,3)
    # decks
    for y in(206,296): a.R(6,y,470,9,PO)
    for y0 in(178,268):
        a.R(6,y0,470,5,PO,1.5); a.add('<path d="'+''.join(f'M{x} {y0+5}V{y0+28}' for x in range(16,470,8))+f'" stroke="{K}" stroke-width="1.3"/>'); a.R(6,y0+22,470,5,PO,1.5)
    for x in(6,108,226,300,392,468): a.R(x,126,9,178,PO)
    # string lights
    for y in(131,220):
        d='';pts=[10,112,230,304,396,472]
        for p,q in zip(pts,pts[1:]):
            d+=f'M{p} {y}Q{(p+q)/2} {y+16} {q} {y}'; n=max(3,(q-p)//17)
            for i in range(1,n):
                t=i/n; bx=p+(q-p)*t; by=y+32*t*(1-t)
                a.C(round(bx),round(by+3),7,'#ffdf8a',0,.3); a.C(round(bx),round(by+3),2.8,'#fff0b8')
        a.add(f'<path d="{d}" stroke="#1a1310" stroke-width="1.4" fill="none"/>')
    for x in(34,96,262): a.add(f'<path d="M{x-16} 318a11 11 0 0 1 3-19a14 14 0 0 1 26 0a11 11 0 0 1 3 19Z" fill="#2d6a48" stroke="{K}" stroke-width="2"/>')
    for x,y in((40,352),(120,376),(190,340),(260,384),(88,396),(230,356)): a.C(x,y,6,'#f6e27a',0,.25); a.C(x,y,2.2,'#fbf0a6')
    # fire pit
    a.C(150,358,34,'#ff9d42',0,.18); a.add(f'<path d="M150 326Q168 346 160 362H140Q132 346 150 326Z" fill="#ff8a34" stroke="{K}" stroke-width="2"/><path d="M150 342Q158 352 154 362H146Q142 352 150 342Z" fill="#ffe08a"/>')
    a.add(f'<path d="M122 366a28 9 0 0 1 56 0v6a28 9 0 0 1-56 0Z" fill="#7d8287" stroke="{K}" stroke-width="2"/><path d="M134 364v14M150 366v14M166 364v14" stroke="{K}" stroke-width="1.6"/>')
    return wrap(a)
def opt3():
    a=A('b3'); random.seed(7)
    for x,b,h in((14,190,170),(120,150,150),(232,150,160),(290,170,190),(350,200,210),(430,210,220),(505,230,235)): a.pine(x,b,h,'#2c6549','#357a58')
    for x,b,h in((60,170,150),(180,150,150),(268,190,160),(390,220,185),(470,240,200)): a.tree(x,b,h,'#5a9a4e','#478846')
    a.add('<path d="M0 184Q140 158 300 186T540 200V417H0Z" fill="#5a8f4c"/>')
    a.add('<g transform="translate(14 22) scale(.6)">'); front(a); a.add('</g>')
    a.add('<path d="M160 198Q172 214 150 232L176 234Q196 214 178 198Z" fill="#c9b78f" opacity=".9"/>')
    # creek
    a.add(f'<path d="M306 196Q250 222 262 250Q276 280 196 306Q90 338 60 417H540V300Q420 320 372 286Q318 250 336 222Q344 206 336 196Z" fill="#6b5138"/><path d="M314 196Q264 224 274 250Q288 286 208 312Q112 344 84 417H540V318Q420 330 362 294Q306 254 324 224Q332 208 328 196Z" fill="#2c6484" stroke="{K}" stroke-width="2"/>')
    a.add('<path d="M296 236q10 6 20 0M288 262q14 7 28 1M262 292q20 8 44 2M206 330q24 8 50 0M150 366q30 9 64 1M246 362q22 8 46 2M120 398q34 9 70 1M224 400q30 8 62 0" stroke="#9fd4ea" stroke-width="3" fill="none"/>')
    def rock(x,y,w,m=1): a.add(f'<path d="M{x-w} {y}Q{x-w*.9:.0f} {y-w*.8:.0f} {x-w*.1:.0f} {y-w*.85:.0f}Q{x+w*.9:.0f} {y-w*.8:.0f} {x+w} {y}Z" fill="#8b9091" stroke="{K}" stroke-width="2"/>'+(f'<path d="M{x-w*.7:.0f} {y-w*.55:.0f}Q{x-w*.4:.0f} {y-w*.8:.0f} {x-w*.1:.0f} {y-w*.8:.0f}Q{x+w*.4:.0f} {y-w*.75:.0f} {x+w*.6:.0f} {y-w*.6:.0f}Q{x} {y-w*.35:.0f} {x-w*.7:.0f} {y-w*.55:.0f}Z" fill="#6fa04e"/>' if m else ''))
    for r in((262,232,12),(334,240,11,0),(258,276,16),(214,312,19),(284,312,13,0),(152,342,22),(236,350,15,0),(100,376,24),(186,392,19),(272,390,17,0),(62,412,26)): rock(*r)
    # fire pit + chairs on the bank
    a.C(98,262,30,'#ffb14f',0,.25)
    a.adir(38,262,'#b0713d',1.05); a.adir(142,262,'#b0713d',1.05)
    a.add(f'<path d="M98 232Q114 250 107 264H89Q82 250 98 232Z" fill="#ff8a34" stroke="{K}" stroke-width="2"/><path d="M98 246Q105 255 102 264H94Q91 255 98 246Z" fill="#ffe08a"/>')
    for x in(76,90,104,118): a.add(f'<ellipse cx="{x}" cy="270" rx="9" ry="7" fill="#8b9091" stroke="{K}" stroke-width="2"/>')
    # ferns
    for x,y in((18,306),(44,338),(236,256),(20,372)): a.add(f'<path d="M{x} {y}q-14-16-20-10M{x} {y}q-6-22-12-24M{x} {y}q2-22 6-26M{x} {y}q12-18 20-12" stroke="#2f7a3f" stroke-width="4.5" fill="none"/>')
    return wrap(a)
