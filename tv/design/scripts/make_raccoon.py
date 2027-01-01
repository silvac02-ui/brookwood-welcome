# chase-v12: squirrels replaced by a "raccoon raid" (21-33 s of the 42 s loop).
import re, sys, math
T=42.0; N=841; DT=0.05
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()

# ---- remove the squirrel family ----
a=s.find('<div class="sqb1"'); b=s.find('<div class="fx"')
assert 0<a<b
s=s[:a]+'@@RACCOON@@'+s[b:]
for k in ['sqM','sqB1','sqB2','acN1','acN2']:
    i=s.find('@keyframes '+k+'{'); j=s.find('}}',i)+2; s=s[:i]+s[j:]
for r in re.findall(r'\.chase \.(?:sq|ac)[^{]*\{[^}]*\}',s): s=s.replace(r,'',1)

def kt(t): return f'{t/T:.4f}'
def lerp(pts,t):          # pts: [(t,v)], linear, clamp
    if t<=pts[0][0]: return pts[0][1]
    for (t0,v0),(t1,v1) in zip(pts,pts[1:]):
        if t0<=t<=t1: return v0+(v1-v0)*((t-t0)/(t1-t0) if t1>t0 else 0)
    return pts[-1][1]
def kf(name,fn):
    out=[]
    for i in range(N):
        t=i*DT; x,y,o,sx=fn(t)
        out.append(f'{t/T*100:.3f}%{{transform:translate({x:.1f}px,{y:.1f}px) scaleX({sx});opacity:{o:.2f}}}')
    return '@keyframes '+name+'{'+''.join(out)+'}'
GRID=';'.join('1' if i==N-1 else f'{i*DT/T:.4f}' for i in range(N))
def disc(attr,typ,vals): return f'<animateTransform attributeName="transform" type="{typ}" values="{";".join(vals)}" keyTimes="{GRID}" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/>'
def show(t0,t1): return f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;{kt(t0)};{kt(t1)};1" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/>'

# ---- story timing ----
X=[(0,1215),(21.9,1215),(24.4,872),(25.5,872),(26.9,1235),(29.3,1235),(29.4,1235),(30.3,1000),(31.0,1000),(32.0,1235),(42,1235)]
OP=[(0,0),(21.4,0),(21.9,1),(26.5,1),(26.9,0),(29.4,0),(29.7,1),(31.6,1),(32.0,0),(42,0)]
def state(t):
    if 21.9<=t<24.4: return 'tip'
    if 25.5<=t<26.9 or 29.4<=t<30.3 or 31.0<=t<32.0: return 'run'
    return 'still'
def facing(t): return -1 if (25.5<=t<29.3 or 31.0<=t<33) else 1   # faces left; flipped while running back to the tree
# phase integral for legs
ph=[];p=0.0
for i in range(N):
    t=i*DT; st=state(t); p+= {'tip':2*math.pi*1.6,'run':2*math.pi*4.2,'still':0}[st]*DT; ph.append(p)
def rc_pos(t):
    i=min(N-1,int(round(t/DT))); st=state(t)
    bob= -abs(math.sin(ph[i]))*(4 if st=='tip' else 3 if st=='run' else 0)
    return lerp(X,t),bob,lerp(OP,t),facing(t)

def legvals(off,amp_tip=24,amp_run=38):
    v=[]
    for i in range(N):
        t=i*DT; st=state(t)
        a={'tip':amp_tip,'run':amp_run,'still':0}[st]*math.sin(ph[i]+off)
        v.append(f'{a:.0f} 0 0')
    return v
def leg(hx,hy,off,col,paw):
    return (f'<g transform="translate({hx} {hy})"><g>{disc("transform","rotate",legvals(off))}'
            f'<path d="M0 0 L-1 20" stroke="{col}" stroke-width="7.5" stroke-linecap="round"/>'
            f'<ellipse cx="-2" cy="22" rx="4.6" ry="2.8" fill="{paw}"/></g></g>')
# tail sway & head look-around
tailv=[f'{(8*math.sin(i*DT*2*math.pi*0.9) + (10*math.sin(ph[i]) if state(i*DT)!="still" else 0)):.0f} 92 46' for i in range(N)]
def headlook(t):
    return '-1 1' if (24.6<=t<24.95 or 25.15<=t<25.4) else '1 1'
headv=[headlook(i*DT) for i in range(N)]

RC=f'''<div class="rc"><svg viewBox="0 0 130 84"><defs>
<linearGradient id="rcb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e6b68"/><stop offset=".55" stop-color="#8f8b86"/><stop offset="1" stop-color="#c8c2b8"/></linearGradient>
<radialGradient id="rch" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#a39e97"/><stop offset="1" stop-color="#77736f"/></radialGradient></defs>
<g>
 <g>{disc("transform","rotate",tailv)}
  <ellipse cx="99" cy="43" rx="9" ry="7.5" fill="#55525a"/><ellipse cx="105" cy="37" rx="8.6" ry="7.2" fill="#cfc9be"/>
  <ellipse cx="111" cy="31" rx="8.2" ry="7" fill="#45424a"/><ellipse cx="116.5" cy="25.5" rx="7.6" ry="6.6" fill="#cfc9be"/>
  <ellipse cx="121.5" cy="20.5" rx="7" ry="6.2" fill="#3a383f"/><ellipse cx="125" cy="16.5" rx="5" ry="4.6" fill="#2a282e"/>
  <path d="M96 38q4-3 7 0M108 26q3-3 6 0" stroke="#e6e1d8" stroke-width="1" fill="none" opacity=".6"/>
 </g>
 {leg(88,54,math.pi,'#4e4c52','#232226')}{leg(44,54,0,'#4e4c52','#232226')}
 <path d="M32 50 Q34 30 60 29 Q86 27 96 42 Q100 58 84 62 L46 62 Q32 61 32 50Z" fill="url(#rcb)"/>
 <path d="M44 34 Q62 28 86 34" stroke="#5a5753" stroke-width="2.2" fill="none" opacity=".55" stroke-linecap="round"/>
 <path d="M52 38q2 4 0 8M64 36q2 4 0 8M76 37q2 4 0 8M86 42q2 4 0 8" stroke="#6a6662" stroke-width="1.1" fill="none" stroke-linecap="round" opacity=".7"/>
 <ellipse cx="64" cy="59" rx="20" ry="3.4" fill="#ddd7cc" opacity=".8"/>
 {leg(80,56,0,'#5b5960','#1f1e22')}{leg(38,56,math.pi,'#5b5960','#1f1e22')}
 <g transform="translate(26 0)"><g>{disc("transform","scale",headv)}<g transform="translate(-26 0)">
  <path d="M15 22 L19 8 L27 19Z" fill="#6f6b67"/><path d="M17 20 L19.5 11 L24.5 19Z" fill="#2e2c30"/><path d="M15 22 L19 8 L27 19" stroke="#f2eee6" stroke-width="1.6" fill="none" stroke-linejoin="round"/>
  <path d="M29 19 L35 7 L40 21Z" fill="#6f6b67"/><path d="M31 19 L35 10 L38 20Z" fill="#2e2c30"/><path d="M29 19 L35 7 L40 21" stroke="#f2eee6" stroke-width="1.6" fill="none" stroke-linejoin="round"/>
  <path d="M44 36 Q44 20 28 18 Q12 18 9 32 Q4 38 1.5 44 Q1 48 6 49 Q20 54 34 50 Q44 46 44 36Z" fill="url(#rch)"/>
  <path d="M12 29 Q22 22 34 26 Q40 28 42 32 Q36 30 30 32" fill="#f4f0e8"/>
  <path d="M6 37 Q16 30 26 33 Q33 35 38 38 Q32 42 24 40 Q16 38 10 41Z" fill="#1e1c20"/>
  <path d="M3 45 Q12 41 24 44 Q30 46 32 49 Q18 54 6 49Z" fill="#f4f0e8"/>
  <circle cx="16" cy="36.6" r="3" fill="#fbfaf6"/><circle cx="15.2" cy="36.6" r="1.8" fill="#111"/><circle cx="14.6" cy="35.9" r=".7" fill="#fff"/>
  <circle cx="27" cy="36.2" r="2.6" fill="#fbfaf6"/><circle cx="26.3" cy="36.2" r="1.5" fill="#111"/><circle cx="25.8" cy="35.6" r=".6" fill="#fff"/>
  <path d="M12 32.5 l7-2.5M24 31.5 l6 1.5" stroke="#2a282c" stroke-width="1.3" stroke-linecap="round"/>
  <ellipse cx="2.4" cy="45.4" rx="2.8" ry="2.2" fill="#111"/><circle cx="1.6" cy="44.6" r=".7" fill="#fff" opacity=".7"/>
  <path d="M5 49 q5 3 10 0" stroke="#3a383c" stroke-width="1.2" fill="none"/>
  <path d="M8 46 l-9-1M8 47.5 l-8 2.5M10 45 l-7-3" stroke="#e8e4dc" stroke-width=".6" stroke-linecap="round"/>
  <g opacity="0">{show(30.4,32.2)}<ellipse cx="14" cy="47" rx="6" ry="4.6" fill="#a39e97"/><ellipse cx="14" cy="47" rx="4.4" ry="3.2" fill="#f4f0e8"/></g>
 </g></g></g>
 <g opacity="0">{show(25.4,26.9)}<g transform="translate(-6 40) rotate(-8)"><path d="M0 4 L18 4 L20 26 L-2 26Z" fill="#d8b98a"/><path d="M0 4 L3 0 L15 0 L18 4Z" fill="#c4a272"/><rect x="2" y="12" width="14" height="7" rx="1.2" fill="#c43a2c"/><text x="9" y="17.6" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" font-size="4.6" fill="#fff">S'MORES</text><rect x="4" y="-4" width="6" height="5" rx="1.6" fill="#fbfaf6"/><rect x="10" y="-3" width="6" height="4" rx="1" fill="#5a3320"/></g></g>
</g>
<g opacity="0">{show(24.5,25.35)}<text x="34" y="-2" font-family="Bitter,Georgia,serif" font-weight="900" font-size="15" fill="#f6f0e2" stroke="#1d120b" stroke-width=".8" transform="rotate(-6 34 -2)">hehe!</text></g>
<g opacity="0">{show(30.4,31.0)}<text x="20" y="-2" font-family="Bitter,Georgia,serif" font-weight="900" font-size="15" fill="#f6f0e2" stroke="#1d120b" stroke-width=".8" transform="rotate(-6 20 -2)">nom!</text></g>
</svg></div>
'''
# campfire with the bag of s'mores beside it
SC_OP=[(0,0),(21.0,0),(21.6,1),(32.6,1),(33.2,0),(42,0)]
FIRE='''<div class="rf"><svg viewBox="0 0 70 50"><ellipse cx="35" cy="40" rx="30" ry="9" fill="#f2a43a" opacity=".18"><animate attributeName="opacity" values=".14;.24;.16;.22;.14" dur="1.3s" repeatCount="indefinite"/></ellipse>
<g fill="#8b8b86"><ellipse cx="12" cy="44" rx="6" ry="4"/><ellipse cx="24" cy="46" rx="6" ry="3.6"/><ellipse cx="46" cy="46" rx="6" ry="3.6"/><ellipse cx="58" cy="44" rx="6" ry="4"/></g>
<path d="M14 42 L56 34" stroke="#6b4426" stroke-width="6" stroke-linecap="round"/><path d="M16 34 L54 43" stroke="#7a4e2c" stroke-width="6" stroke-linecap="round"/>
<path d="M35 6 Q46 20 43 30 Q40 38 35 38 Q28 38 26 30 Q24 20 35 6Z" fill="#f07a24"><animate attributeName="d" values="M35 6 Q46 20 43 30 Q40 38 35 38 Q28 38 26 30 Q24 20 35 6Z;M33 4 Q45 18 44 30 Q41 38 35 38 Q27 38 26 30 Q26 18 33 4Z;M37 7 Q47 21 43 30 Q40 38 35 38 Q28 38 26 30 Q23 21 37 7Z;M35 6 Q46 20 43 30 Q40 38 35 38 Q28 38 26 30 Q24 20 35 6Z" dur=".7s" repeatCount="indefinite"/></path>
<path d="M35 16 Q41 25 40 31 Q38 37 35 37 Q31 37 30 31 Q29 25 35 16Z" fill="#fbd04a"><animate attributeName="d" values="M35 16 Q41 25 40 31 Q38 37 35 37 Q31 37 30 31 Q29 25 35 16Z;M34 14 Q41 24 40 31 Q38 37 35 37 Q31 37 30 31 Q30 23 34 14Z;M35 16 Q41 25 40 31 Q38 37 35 37 Q31 37 30 31 Q29 25 35 16Z" dur=".5s" repeatCount="indefinite"/></path>
</svg></div>
<div class="rbag"><svg viewBox="0 0 24 30"><path d="M2 6 L20 6 L22 30 L0 30Z" fill="#d8b98a"/><path d="M2 6 L5 2 L17 2 L20 6Z" fill="#c4a272"/><rect x="3" y="14" width="16" height="8" rx="1.4" fill="#c43a2c"/><text x="11" y="20" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" font-size="5" fill="#fff">S'MORES</text><rect x="5" y="-2" width="6" height="5" rx="1.6" fill="#fbfaf6"/><rect x="11" y="-1" width="7" height="4" rx="1" fill="#5a3320"/><path d="M6 9 l10 0" stroke="#b08c5c" stroke-width=".8"/></svg></div>
'''
MM='<div class="{c}"><svg viewBox="0 0 14 11"><rect x="1" y="1" width="12" height="9" rx="3.6" fill="#fbfaf6" stroke="#d9d2c4" stroke-width=".8"/><ellipse cx="5" cy="3.6" rx="3" ry="1.2" fill="#fff"/></svg></div>'
GROUND=1046
def mm_fn(td,xd,tgone):
    def f(t):
        if t<td or t>=33.2 or (tgone and t>=tgone): return xd,GROUND,0,1
        dt=t-td
        # fall from the bag, then two small bounces, sliding a little to the left
        if dt<0.25: y=GROUND-14+14*(dt/0.25)**2
        elif dt<0.55: u=(dt-0.25)/0.3; y=GROUND-10*4*u*(1-u)
        elif dt<0.75: u=(dt-0.55)/0.2; y=GROUND-4*4*u*(1-u)
        else: y=GROUND
        x=xd+min(dt,0.75)*24
        o=1 if t<32.6 else max(0,1-(t-32.6)/0.6)
        return x,y,o,1
    return f
MMS=[('mm1',25.8,lerp(X,25.8)+90,None),('mm2',26.1,lerp(X,26.1)+90,30.4),('mm3',26.4,lerp(X,26.4)+90,None)]
# raccoon comes back for mm2: make its stop point match where mm2 landed
mm2x=MMS[1][2]-0.75*24
X[7]=(30.3,mm2x-8); X[8]=(31.0,mm2x-8)
def sc_fn(t): return 0,0,lerp(SC_OP,t),1
def bag_fn(t): return 0,0,(lerp(SC_OP,t) if t<25.4 else 0),1

def hide(t0,t1): return f'<animate attributeName="opacity" values="1;0;1;1" keyTimes="0;{kt(t0)};{kt(t1)};1" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/>'
def vis(wins,default_on=False):
    """opacity on during the (t0,t1) windows (or off during them if default_on)"""
    ks=['0'];vs=['1' if default_on else '0']
    for t0,t1 in sorted(wins):
        ks+= [kt(t0),kt(t1)]; vs+= (['0','1'] if default_on else ['1','0'])
    ks.append('1'); vs.append(vs[-1])
    return f'<animate attributeName="opacity" values="{";".join(vs)}" keyTimes="{";".join(ks)}" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/>'
def hops(jumps):
    """jumps: [(t,height,dur)] -> discrete translate list on the 0.05 s grid"""
    v=[]
    for i in range(N):
        t=i*DT; y=0
        for t0,h,d in jumps:
            if t0<=t<t0+d: u=(t-t0)/d; y=-h*4*u*(1-u)
        v.append(f'0 {y:.1f}')
    return disc('transform','translate',v)
def fig(mir,hand,tip,P):
    W,H=60,80
    hx,hy=hand; tx,ty=tip
    HEY,AWW,LAU,BLINK=P['hey'],P['aww'],P['laugh'],P['blink']
    busy=[HEY,AWW,LAU]
    st='stroke="#f6f0e2" stroke-width="3" stroke-linecap="round" fill="none"'
    body=f'<g {st}><circle cx="30" cy="12" r="8"/><path d="M30 20 V48 M30 48 L22 78 M30 48 L38 78"/></g>'
    # arms: holding the stick; surprise = free arm thrown up (waving); laugh = hand on belly
    free_calm=f'<path d="M30 30 L{hx-2} {hy+3}"/>'
    free_hey=(f'<g><animateTransform attributeName="transform" type="rotate" values="0 30 27;-18 30 27;0 30 27" dur=".35s" repeatCount="indefinite"/>'
              f'<path d="M30 27 L{P["up"][0]} {P["up"][1]}"/><circle cx="{P["up"][0]}" cy="{P["up"][1]}" r="1.6" fill="#f6f0e2" stroke="none"/></g>')
    free_laugh='<path d="M30 30 L38 38 L31 42"/>'
    arms=(f'<g {st}><path d="M30 26 L{hx} {hy}"/>'
          f'<g>{vis([HEY,LAU],True)}{free_calm}</g><g opacity="0">{vis([HEY])}{free_hey}</g><g opacity="0">{vis([LAU])}{free_laugh}</g></g>')
    stick=(f'<g><animateTransform attributeName="transform" type="rotate" values="0 {hx} {hy};-4 {hx} {hy};0 {hx} {hy}" dur="2.4s" repeatCount="indefinite"/>'
           f'<path d="M{hx} {hy} L{tx} {ty}" stroke="#a27a4e" stroke-width="2"/>'
           f'<rect x="{tx-4}" y="{ty-4}" width="8" height="7" rx="2.4" fill="#f1d6a8" stroke="#c98d4a" stroke-width="1"/></g>')
    W_='#f6f0e2'
    face=(
      # happy eyes (with blinks) / wide eyes / sad eyes / laughing eyes
      f'<g>{vis(busy+BLINK,True)}<g fill="{W_}"><circle cx="33" cy="10.5" r="1.3"/><circle cx="27.5" cy="10.5" r="1.3"/></g></g>'
      f'<g opacity="0">{vis(BLINK)}<path d="M26.3 10.6h2.4M31.8 10.6h2.4" stroke="{W_}" stroke-width="1.2"/></g>'
      f'<g opacity="0">{vis([HEY])}<circle cx="27" cy="10.2" r="2.3" fill="#1d120b" stroke="{W_}" stroke-width="1"/><circle cx="33.4" cy="10.2" r="2.3" fill="#1d120b" stroke="{W_}" stroke-width="1"/>'
      f'<circle cx="27.6" cy="10.2" r=".9" fill="{W_}"/><circle cx="34" cy="10.2" r=".9" fill="{W_}"/><path d="M24.6 6.4l3.6-1M31.8 5.4l3.6 1" stroke="{W_}" stroke-width="1.2"/></g>'
      f'<g opacity="0">{vis([AWW])}<g fill="{W_}"><circle cx="27.5" cy="11" r="1.2"/><circle cx="33" cy="11" r="1.2"/></g><path d="M25 8.2l3.6 1.2M35.4 8.2l-3.6 1.2" stroke="{W_}" stroke-width="1.1"/></g>'
      f'<g opacity="0">{vis([LAU])}<path d="M26 11 q1.5-2 3 0M31.5 11 q1.5-2 3 0" stroke="{W_}" stroke-width="1.2" fill="none"/></g>'
      # mouths
      f'<g>{vis(busy,True)}<path d="M27 15 q3 2.4 6 0" stroke="{W_}" stroke-width="1.6" fill="none"/></g>'
      f'<g opacity="0">{vis([HEY])}<ellipse cx="30" cy="16" rx="2.4" ry="3" fill="#1d120b" stroke="{W_}" stroke-width="1.3"/></g>'
      f'<g opacity="0">{vis([AWW])}<path d="M27 17 q3 -2.6 6 0" stroke="{W_}" stroke-width="1.5" fill="none"/></g>'
      f'<g opacity="0">{vis([LAU])}<path d="M26 14.2 q4 5.4 8 0z" fill="{W_}"/></g>'
      # shock lines around the head while surprised
      f'<g opacity="0">{vis([HEY])}<path d="M19 4l-3-3M30 1.5v-3.5M41 4l3-3M19 16l-4 1M41 16l4 1" stroke="#f2c464" stroke-width="1.4" stroke-linecap="round"/></g>'
    )
    inner=f'<g>{hops(P["jumps"])}{body}{arms}{stick}{face}</g>'
    if mir: inner=f'<g transform="translate({W} 0) scale(-1 1)">{inner}</g>'
    return f'<svg viewBox="0 0 {W} {H}">{inner}</svg>'
HEY=(25.6,26.9); AWW=(27.0,29.3); LAUGH=(30.4,31.6)
ADULT=fig(False,(46,34),(100,40),dict(hey=HEY,aww=AWW,laugh=LAUGH,blink=[(22.6,22.75),(24.1,24.25),(32.4,32.55)],
          up=(44,6),jumps=[(25.6,8,.35),(30.5,3,.25),(30.9,3,.25)]))
KID=fig(True,(46,34),(96,31),dict(hey=HEY,aww=AWW,laugh=LAUGH,blink=[(23.2,23.35),(24.7,24.85),(32.9,33.05)],
          up=(18,4),jumps=[(21.6,4,.3),(22.4,4,.3),(25.6,11,.4),(26.1,11,.4),(30.45,5,.3),(30.85,5,.3),(31.25,5,.3)]))
NOTE=(f'<g opacity="0">{vis([(21.8,23.6)])}<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;8 -18;8 -18" keyTimes="0;{kt(21.8)};{kt(23.6)};1" dur="42.0s" repeatCount="indefinite"/>'
      '<path d="M40 30 v-9 l6-2 v9" stroke="#f6f0e2" stroke-width="1.6" fill="none"/><ellipse cx="38.6" cy="30" rx="2.4" ry="1.8" fill="#f6f0e2"/><ellipse cx="44.6" cy="28" rx="2.4" ry="1.8" fill="#f6f0e2"/></g></g>')
TXT=lambda x,y,t0,t1,w: f'<g opacity="0">{show(t0,t1)}<text x="{x}" y="{y}" font-family="Bitter,Georgia,serif" font-weight="900" font-size="15" fill="#f6f0e2" stroke="#1d120b" stroke-width=".8">{w}</text></g>'
PEOPLE_HTML=(f'<div class="pa">{ADULT}</div><div class="pk">{KID}</div>'
  f'<div class="ptx"><svg viewBox="0 0 300 60">{NOTE}{TXT(6,22,25.6,26.9,"Hey!")}{TXT(150,26,25.6,26.9,"Hey!!")}{TXT(146,30,27.2,29.0,"aww...")}{TXT(150,30,30.4,31.6,"haha!")}{TXT(0,22,30.6,31.6,"ha ha!")}</svg></div>')
CSS=('.chase .pa{position:absolute;left:690px;top:983px;width:60px;height:80px;animation:rfM 42.0s linear infinite}'
     '.chase .pk{position:absolute;left:827px;top:997px;width:50px;height:66px;animation:rfM 42.0s linear infinite}'
     '.chase .ptx{position:absolute;left:680px;top:950px;width:300px;height:60px;animation:rfM 42.0s linear infinite}'
     '.chase .rc{position:absolute;left:0;top:996px;width:104px;height:67px;animation:rcM 42.0s linear infinite}'
     '.chase .rf{position:absolute;left:760px;top:1013px;width:70px;height:50px;animation:rfM 42.0s linear infinite}'
     '.chase .rbag{position:absolute;left:880px;top:1032px;width:24px;height:30px;animation:rbM 42.0s linear infinite}'
     '.chase .mm1,.chase .mm2,.chase .mm3{position:absolute;left:0;top:0;width:14px;height:11px}'
     + ''.join(f'.chase .{c}{{animation:{c}M 42.0s linear infinite}}' for c,_,_,_ in MMS))
KFS=kf('rcM',rc_pos)+kf('rfM',sc_fn)+kf('rbM',bag_fn)+''.join(kf(c+'M',mm_fn(td,xd,g)) for c,td,xd,g in MMS)
s=s.replace('</style>',CSS+KFS+'</style>',1)
s=s.replace('@@RACCOON@@',FIRE+PEOPLE_HTML+''.join(MM.format(c=c) for c,_,_,_ in MMS)+RC)
s=s.replace('<!-- chase-v11 -->','<!-- chase-v13 -->',1)
open(dst,'w').write(s); print('ok',len(s))

# ---- shrink: collapse repeated frames (same look, much smaller file for the Pi Zero) ----
s=open(dst).read()
# ---- move the whole raccoon scene later (after the fox has gone) ----
OFF=4.0; d=OFF/T
def rot_kf(m):
    name,body=m.group(1),m.group(2)
    fr=[(float(p),v) for p,v in re.findall(r'([\d.]+)%\{([^}]*)\}',body)]
    wrap=(1-d)*100
    vw=[v for p,v in fr if p<=wrap+1e-6][-1]
    nf=sorted(((p+OFF/T*100)%100,v) for p,v in fr if p<100-1e-6)
    nf=[(0.0,vw)]+[f for f in nf if f[0]>0]+[(100.0,vw)]
    return '@keyframes '+name+'{'+''.join(f'{p:.3f}%{{{v}}}' for p,v in nf)+'}'
s=re.sub(r'@keyframes (rcM|rfM|rbM|mm1M|mm2M|mm3M)\{((?:[\d.]+%\{[^}]*\})+)\}',rot_kf,s)
def rot_smil(tag):
    if 'dur="42.0s"' not in tag: return tag
    kv=re.search(r'keyTimes="([^"]*)"',tag); vv=re.search(r'values="([^"]*)"',tag)
    k=[float(x) for x in kv.group(1).split(';')]; v=vv.group(1).split(';')
    wrapv=[b for a,b in zip(k,v) if a<=1-d+1e-9][-1]
    pairs=sorted(((a+d)%1,b) for a,b in zip(k,v) if a<1-1e-9)
    pairs=[(0,wrapv)]+[q for q in pairs if q[0]>1e-9]+[(1,wrapv)]
    tag=tag.replace(kv.group(0),'keyTimes="'+';'.join('0' if a==0 else '1' if a==1 else f'{a:.4f}' for a,b in pairs)+'"')
    return tag.replace(vv.group(0),'values="'+';'.join(b for a,b in pairs)+'"')
for cls in ['rf','rbag','mm1','mm2','mm3','pa','pk','ptx','rc']:
    a=s.find(f'<div class="{cls}">'); b=s.find('</svg></div>',a)+12
    s=s[:a]+re.sub(r'<animate\w*[^>]*>',lambda m:rot_smil(m.group(0)),s[a:b])+s[b:]

def squash_kf(m):
    name,body=m.group(1),m.group(2)
    fr=re.findall(r'([\d.]+)%\{([^}]*)\}',body)
    keep=[]
    for i,(p,v) in enumerate(fr):
        if 0<i<len(fr)-1 and fr[i-1][1]==v and fr[i+1][1]==v: continue
        keep.append((p,v))
    return '@keyframes '+name+'{'+''.join(f'{p}%{{{v}}}' for p,v in keep)+'}'
s=re.sub(r'@keyframes (\w+)\{((?:[\d.]+%\{[^}]*\})+)\}',squash_kf,s)
def squash_smil(m):
    tag=m.group(0)
    if 'calcMode="discrete"' not in tag: return tag
    kv=re.search(r'keyTimes="([^"]*)"',tag); vv=re.search(r'values="([^"]*)"',tag)
    if not kv or not vv: return tag
    k=kv.group(1).split(';'); v=vv.group(1).split(';')
    if len(k)<40 or len(k)!=len(v): return tag
    nk=[k[0]];nv=[v[0]]
    for a,b in zip(k[1:-1],v[1:-1]):
        if b!=nv[-1]: nk.append(a);nv.append(b)
    nk.append(k[-1]);nv.append(v[-1])
    tag=tag.replace(kv.group(0),'keyTimes="'+';'.join(nk)+'"')
    return tag.replace(vv.group(0),'values="'+';'.join(nv)+'"')
s=re.sub(r'<animate\w*[^>]*>',squash_smil,s)
open(dst,'w').write(s); print('squashed',len(s))
