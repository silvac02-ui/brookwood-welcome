# chase-v11: retime deer/bear and turkey/fox, new detailed deer + rearing bear.
import re, sys
T=42.0
src=sys.argv[1]; dst=sys.argv[2]
s=open(src).read()

# ---- warp definitions: new time t -> original time u ----
def mkwarp(pts):                   # pts: [(new t, original u)], linear between, jumps allowed (repeat t)
    def w(t):
        for (t0,u0),(t1,u1) in zip(pts,pts[1:]):
            if t0<=t<t1: return u0+(u1-u0)*(t-t0)/(t1-t0)
        return pts[-1][1]
    def fwd(u):                    # original keyTime -> new time (for sparse SMIL)
        for (t0,u0),(t1,u1) in zip(pts,pts[1:]):
            if t1>t0 and u1>u0 and u0<=u<u1: return t0+(u-u0)*(t1-t0)/(u1-u0)
        for (t0,u0),(t1,u1) in zip(pts,pts[1:]):
            if u0==u==u1: return t0
        return u
    return w,fwd
W={'dr':mkwarp([(0,0),(6.85,6.85),(9.85,6.85),(13.6,10.6),(13.6,30),(37.5,30),(37.5,34.5),(41.5,39.5),(42,42)]),
   'br':mkwarp([(0,0),(8.35,8.35),(10.95,8.35),(14.6,12.0),(14.6,20),(42,20)]),
   'tk':mkwarp([(0,0),(2.8,0),(19.65,16.85),(20.5,16.85),(23.3,19.65),(23.3,30),(42,30)]),
   'fx':mkwarp([(0,0),(2.8,0),(19.75,16.95),(20.8,16.95),(25.35,21.5),(25.35,30),(42,30)])}
EMO={'dr':(8.35,9.85),'br':(8.35,9.85),'tk':(19.0,20.5),'fx':(19.0,20.5)}
OLDEMO={'dr':'0.1429;0.1655','br':'0.1429;0.1655','tk':'0.3714;0.3929','fx':'0.3714;0.3929'}
KF={'dr':'drM','br':'brM','tk':'tkM','fx':'fxM'}

def kt(t): return f'{t/T:.4f}'

# ---- CSS keyframes ----
for g,name in KF.items():
    a=s.find('@keyframes '+name+'{'); b=s.find('}}',a)+2
    fr=[(float(p)*T/100,float(x),float(y),float(o)) for p,x,y,o in
        re.findall(r'([\d.]+)%\{transform:translate\(([-\d.]+)px,([-\d.]+)px\);opacity:([\d.]+)\}',s[a:b])]
    assert len(fr)>100,(name,len(fr))
    def at(u):
        for i in range(len(fr)-1):
            if fr[i][0]<=u<=fr[i+1][0]:
                t0,x0,y0,o0=fr[i];t1,x1,y1,o1=fr[i+1];f=(u-t0)/(t1-t0) if t1>t0 else 0
                return x0+(x1-x0)*f,y0+(y1-y0)*f,o0+(o1-o0)*f
        return fr[-1][1:]
    w=W[g][0]; out=[]
    for i in range(0,841):
        t=i*0.05; x,y,o=at(w(t))
        out.append(f'{t/T*100:.3f}%{{transform:translate({x:.1f}px,{y:.1f}px);opacity:{o:.2f}}}')
    s=s[:a]+'@keyframes '+name+'{'+''.join(out)+'}'+s[b:]

# fox a little closer to the turkey when it stops
s=s.replace('.chase .fx{position:absolute;left:1000px','.chase .fx{position:absolute;left:975px')
s=s.replace('.chase svg{width:100%','.chase svg{overflow:visible;width:100%')

# ---- SMIL inside each animal ----
def div_span(cls):
    a=s.find(f'<div class="{cls}">'); 
    nxt=[s.find(f'<div class="{c}">',a+5) for c in ['dr','br','tk','fx','sqm','sqb1','acn1','tree']]
    nxt=[n for n in nxt if n>a]; b=min(nxt) if nxt else s.find('</div>\n</div>',a)
    if cls=='fx': b=s.find('</svg></div>',a)+12
    return a,b
def resample(vals,keys,mode,w):
    keys=[float(k)*T for k in keys]; out=[]
    for i in range(841):
        u=w(i*0.05); j=0
        while j+1<len(keys) and keys[j+1]<=u+1e-9: j+=1
        out.append(vals[j])
    return out
def fix_anim(tag,g):
    w,fwd=W[g]; old=OLDEMO[g]; e0,e1=EMO[g]
    m=re.search(r'keyTimes="([^"]*)"',tag)
    if not m or 'dur="42.0s"' not in tag: return tag
    ks=m.group(1)
    if ks==f'0;{old};1':
        return tag.replace(ks,f'0;{kt(e0)};{kt(e1)};1')
    keys=ks.split(';'); vals=re.search(r'values="([^"]*)"',tag).group(1).split(';')
    if len(keys)>40:
        # trembling translate: rebuild with the new scared window
        if 'type="translate"' in tag and all(v.strip() in ('0 0','-1.6 0','1.6 0') for v in vals):
            nv=[]
            for i in range(841):
                t=i*0.05
                nv.append(('-1.6 0' if i%2 else '1.6 0') if e0<=t<e1 else '0 0')
        else:
            nv=resample(vals,keys,'',w)
        nk=';'.join('1' if i==840 else f'{i*0.05/T:.4f}' for i in range(841))
        tag=re.sub(r'values="[^"]*"','values="'+';'.join(nv)+'"',tag)
        return tag.replace(f'keyTimes="{ks}"',f'keyTimes="{nk}"')
    nk=[]
    for k in keys:
        u=float(k)*T; t=fwd(u) if 0<u<T else u; nk.append(t)
    for i in range(1,len(nk)):
        if nk[i]<nk[i-1]: nk[i]=nk[i-1]
    return tag.replace(f'keyTimes="{ks}"','keyTimes="'+';'.join('0' if t==0 else ('1' if t>=T else kt(t)) for t in nk)+'"')
for g in ['tk','fx']:
    a,b=div_span(g); seg=s[a:b]
    seg=re.sub(r'<animate\w*[^>]*>',lambda m:fix_anim(m.group(0),g),seg)
    s=s[:a]+seg+s[b:]

# ---- deer and bear: new drawings, legs resampled ----
def legs_of(cls):
    a,b=div_span(cls); seg=s[a:b]
    m=re.search(r'<path d="[^"]*" stroke="[^"]*" stroke-width="[^"]*"[^>]*><animate attributeName="d" values="([^"]*)" keyTimes="([^"]*)"',seg)
    return m.group(1).split(';'),m.group(2).split(';')
dv,dk=legs_of('dr'); bv,bk=legs_of('br')
dlegs=resample(dv,dk,'',W['dr'][0]); blegs=resample(bv,bk,'',W['br'][0])
GRID=';'.join('1' if i==840 else f'{i*0.05/T:.4f}' for i in range(841))
def anim_d(vals): return f'<animate attributeName="d" values="{";".join(vals)}" keyTimes="{GRID}" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/>'
def split_legs(v):
    p=re.findall(r'M[^M]+',v); return ''.join(p[:2]),''.join(p[2:])
bfront=[split_legs(v)[0] for v in blegs]; brear=[split_legs(v)[1] for v in blegs]
def show(t0,t1): return f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;{kt(t0)};{kt(t1)};1" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/>'
def hide(t0,t1): return f'<animate attributeName="opacity" values="1;0;1;1" keyTimes="0;{kt(t0)};{kt(t1)};1" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/>'
e0,e1=EMO['dr']
trem=';'.join((('-1.6 0' if i%2 else '1.6 0') if e0<=i*0.05<e1 else '0 0') for i in range(841))
# deer tail flag & head-look keep their sparse timing through the warp
fwd=W['dr'][1]
def sk(lst): return ';'.join('0' if t==0 else ('1' if t>=T else kt(t)) for t in lst)
tailk=sk([0,fwd(6.9),fwd(7.0),fwd(10.2),fwd(10.3),T])
DEER=f'''<div class="dr"><svg viewBox="0 0 120 100"><defs><linearGradient id="dbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f4f2b"/><stop offset=".55" stop-color="#a36a3b"/><stop offset="1" stop-color="#c79766"/></linearGradient></defs><g><animateTransform attributeName="transform" type="translate" values="{trem}" keyTimes="{GRID}" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/>
 <path d="M46 58l-3 37M53 60l1 35M84 58l3 37M91 56l3 39" stroke="#6f4325" stroke-width="4.4" stroke-linecap="round">{anim_d(dlegs)}</path>
 <path d="M40 50 Q42 36 64 36 Q90 34 99 44 Q103 58 92 63 Q70 68 50 64 Q39 60 40 50Z" fill="url(#dbody)"/>
 <path d="M50 40 Q68 34 92 40" stroke="#6a3f20" stroke-width="2.4" fill="none" opacity=".55"/>
 <ellipse cx="70" cy="61" rx="18" ry="3.6" fill="#efe0c8" opacity=".85"/>
 <path d="M84 47 q3 6 0 12 M60 44 q2 5 0 10" stroke="#7a4826" stroke-width="1.2" fill="none" opacity=".6"/>
 <ellipse cx="95" cy="50" rx="6" ry="8" fill="#f3e7d4" opacity=".9"/>
 <g><ellipse cx="99" cy="43" rx="4.2" ry="6.5" fill="#8f5a30"/><ellipse cx="100.5" cy="46" rx="3" ry="4.6" fill="#fbf6ec"/>
  <animateTransform attributeName="transform" type="rotate" values="0 98 40;0 98 40;-40 98 40;-40 98 40;0 98 40;0 98 40" keyTimes="{tailk}" dur="42.0s" repeatCount="indefinite"/></g>
 <g transform="translate(50 0)"><g><animateTransform attributeName="transform" type="scale" values="1 1;-1 1;1 1;1 1" keyTimes="0;{kt(e0)};{kt(e1)};1" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/><g transform="translate(-50 0)"><g>
  <path d="M42 56 L22 22 L31 14 L56 46 Z" fill="#9a6337"/>
  <path d="M38 50 L25 26 L30 22 L44 44Z" fill="#f3e7d4" opacity=".75"/>
  <path d="M20 9 q-3 -9 1 -16 M20.5 1 l-6 -3 M21 -4 l-4 -5 M27 9 q2 -9 8 -14 M30 1 l6 -2 M33 -3 l2 -6" stroke="#e8d6b2" stroke-width="2" stroke-linecap="round" fill="none"/>
  <ellipse cx="16" cy="16" rx="12" ry="7" fill="#9a6337" transform="rotate(-20 16 16)"/>
  <ellipse cx="9" cy="19" rx="5.5" ry="4" fill="#7a4a28" transform="rotate(-20 9 19)"/>
  <ellipse cx="13" cy="21" rx="4" ry="2" fill="#f3e7d4" transform="rotate(-20 13 21)"/>
  <ellipse cx="5.6" cy="19.6" rx="3.1" ry="2.6" fill="#1d120b"/><circle cx="4.8" cy="18.8" r=".8" fill="#fff" opacity=".7"/>
  <circle cx="14.5" cy="12.6" r="2.9" fill="#f3e7d4"/>
  <circle cx="14" cy="12.5" r="3.4" fill="#fbfaf6" opacity="0">{show(e0,e1)}</circle><circle cx="14" cy="12.5" r="1.7" fill="#1d120b"/><circle cx="13.4" cy="11.9" r=".55" fill="#fff"/>
  <g><ellipse cx="27" cy="6" rx="3.4" ry="8" fill="#8a5730" transform="rotate(35 27 6)"/><ellipse cx="27" cy="6.5" rx="1.6" ry="5.4" fill="#e7b9a4" transform="rotate(35 27 6.5)"/>
   <animateTransform attributeName="transform" type="rotate" values="0 25 11;0 25 11;18 25 11;0 25 11;0 25 11" keyTimes="0;.05;.07;.09;1" dur="42.0s" repeatCount="indefinite"/></g>
  <animateTransform attributeName="transform" type="rotate" values="0 46 50;-100 46 50;-95 46 50;-101 46 50;-95 46 50;-101 46 50;-100 46 50;0 46 50;0 46 50" keyTimes="0;0.0119;0.0333;0.0548;0.0762;0.0976;0.1190;0.1333;1" dur="42.0s" repeatCount="indefinite"/>
 </g></g></g></g>
<g opacity="0">{show(e0,e1)}<text x="80" y="-6" font-family="Bitter,Georgia,serif" font-weight="900" font-size="24" fill="#f2c464" stroke="#1d120b" stroke-width=".8">!</text><path d="M70 -4l-5-6M94 -3l6-5M97 6l7 0" stroke="#f6f0e2" stroke-width="2" stroke-linecap="round"/></g></g></svg></div>
'''
# bear: rears up on its hind legs while it roars
R0,R1,R2,R3=8.35,8.7,9.5,9.85
rear=f'values="0 118 96;0 118 96;46 118 96;42 118 96;46 118 96;42 118 96;46 118 96;0 118 96;0 118 96" keyTimes="0;{kt(R0)};{kt(R1)};{kt(8.95)};{kt(9.2)};{kt(9.4)};{kt(R2)};{kt(R3)};1"'
headtilt=f'values="0 50 56;0 50 56;-30 50 56;-30 50 56;0 50 56;0 50 56" keyTimes="0;{kt(R0)};{kt(R1)};{kt(R2)};{kt(R3)};1"'
BEAR=f'''<div class="br"><svg viewBox="0 0 150 100"><defs><radialGradient id="bfur" cx=".45" cy=".35" r=".7"><stop offset="0" stop-color="#6a4b35"/><stop offset=".6" stop-color="#4b3527"/><stop offset="1" stop-color="#36261b"/></radialGradient></defs>
 <path d="M112 78v18M124 76v20" stroke="#3f2c20" stroke-width="11" stroke-linecap="round">{anim_d(brear)}</path>
 <g><animateTransform attributeName="transform" type="rotate" {rear} dur="42.0s" repeatCount="indefinite"/>
 <g>{hide(R0,R3)}<path d="M62 78v18M74 80v16" stroke="#4a3426" stroke-width="10" stroke-linecap="round">{anim_d(bfront)}</path></g>
 <path d="M58 68 Q56 44 82 40 Q96 28 114 38 Q138 44 137 64 Q136 86 112 86 L74 86 Q58 84 58 68Z" fill="url(#bfur)"/>
 <path d="M80 42 Q96 31 112 39" stroke="#7a5a42" stroke-width="3" fill="none" opacity=".6" stroke-linecap="round"/>
 <path d="M70 84 Q96 90 124 82" stroke="#2c1e15" stroke-width="3" fill="none" opacity=".6"/>
 <path d="M90 50q3 4 0 8M104 48q3 4 0 8M118 52q3 4 0 8M96 66q3 4 0 8M112 66q3 4 0 8" stroke="#3a281d" stroke-width="1.4" fill="none" stroke-linecap="round"/>
 <circle cx="136" cy="58" r="4.5" fill="#4b3527"/>
 <g opacity="0">{show(R0,R3)}<path d="M70 62 L44 58 M74 70 L48 74" stroke="#4a3426" stroke-width="10" stroke-linecap="round"/><g fill="#f3ece0"><path d="M40 55l-5-2 4 4zM40 58l-6 0 5 2zM40 61l-5 2 5-1z"/><path d="M44 71l-5-2 4 4zM44 74l-6 0 5 2zM44 77l-5 2 5-1z"/></g><ellipse cx="46" cy="58" rx="4" ry="5" fill="#2c1e15"/><ellipse cx="50" cy="74" rx="4" ry="5" fill="#2c1e15"/></g>
 <g><animateTransform attributeName="transform" type="rotate" {headtilt} dur="42.0s" repeatCount="indefinite"/>
  <path d="M72 52q-12 -2 -20 6l4 16q10 -2 18 -8z" fill="#4b3527"/>
  <circle cx="50" cy="56" r="16" fill="url(#bfur)"/>
  <circle cx="43" cy="42" r="5.5" fill="#4b3527"/><circle cx="58" cy="41" r="5.5" fill="#4b3527"/>
  <circle cx="43" cy="42" r="2.6" fill="#8a6a52"/><circle cx="58" cy="41" r="2.6" fill="#8a6a52"/>
  <ellipse cx="37" cy="61" rx="10" ry="7" fill="#a98460"/>
  <ellipse cx="30" cy="58.5" rx="3.6" ry="2.8" fill="#111"/><circle cx="29" cy="57.6" r=".9" fill="#fff" opacity=".6"/>
  <path d="M30 61.5 v3" stroke="#3b2a1e" stroke-width="1.2"/>
  <circle cx="46" cy="51" r="2" fill="#f2e6cc"/><circle cx="45.6" cy="51" r="1.2" fill="#111"/>
  <path d="M42 47.5l7-1.5" stroke="#2c1e15" stroke-width="1.6" stroke-linecap="round" opacity="0">{show(R0,R3)}</path>
  <g>{hide(R0,R3)}<path d="M33 66q4 2 8 0" stroke="#3b2a1e" stroke-width="1.4" fill="none"/></g>
  <g opacity="0">{show(R0,R3)}<path d="M23 64 Q34 60 46 65 L44 80 Q34 84 25 78Z" fill="#3a0f0f"/><ellipse cx="34" cy="77" rx="6" ry="3" fill="#c0504a"/>
   <path d="M25 64.6l2 5 2-4.6zM29.5 63.6l1.6 3.4 1.6-3.4zM34 63.4l1.6 3.4 1.6-3.4zM39 64.2l2 5.4 2-5z" fill="#fbfaf6"/>
   <path d="M26.5 79l2-5 2 5.4zM31 80.4l1.6-3.4 1.6 3.4zM35.5 80.6l1.6-3.4 1.6 3.4zM40 79.6l2-5.4 2 5z" fill="#fbfaf6"/></g>
 </g></g>
 <g opacity="0">{show(R0,R3)}<path d="M66 6l-8-6M60 18h-10M66 30l-8 5" stroke="#f6f0e2" stroke-width="2.6" stroke-linecap="round"/><text x="54" y="-14" font-family="Bitter,Georgia,serif" font-weight="900" font-size="22" fill="#f6f0e2" stroke="#1d120b" stroke-width="1" transform="rotate(-8 54 -14)">ROAR!</text></g>
</svg></div>
'''
a,_=div_span('dr'); b=s.find('<div class="tk">')
s=s[:a]+DEER+' '+BEAR+' '+s[b:]
s=s.replace('<!-- chase-v10 -->','<!-- chase-v11 -->',1)
open(dst,'w').write(s)
print('ok',len(s))
