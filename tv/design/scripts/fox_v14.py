# chase-v14: more detailed fox that swipes at the turkey (and misses) during its GRRR.
import re, sys
T=42.0
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def kt(t): return f'{t/T:.4f}'
a=s.find('<div class="fx">'); b=s.find('</svg></div>',a)+12
fx=s[a:b]
S0,S1=19.45,20.35                          # swipe window (inside GRRR 19.0-20.5)
def vis(wins,on=False):
    ks=['0'];vs=['1' if on else '0']
    for t0,t1 in wins: ks+=[kt(t0),kt(t1)]; vs+=(['0','1'] if on else ['1','0'])
    ks.append('1'); vs.append(vs[-1])
    return f'<animate attributeName="opacity" values="{";".join(vs)}" keyTimes="{";".join(ks)}" dur="42.0s" calcMode="discrete" repeatCount="indefinite"/>'
# split the leading front leg (x 58) off both leg paths so it can be raised for the swipe
def split(m):
    tag=m.group(0)
    vals=re.search(r'values="([^"]*)"',tag).group(1).split(';')
    segs=[re.findall(r'M[^M]+',v) for v in vals]
    rest=';'.join(''.join(x[1:]) for x in segs); lead=';'.join(x[0] for x in segs)
    d0=re.search(r'<path d="([^"]*)"',tag).group(1); p0=re.findall(r'M[^M]+',d0)
    t_rest=tag.replace(f'd="{d0}"',f'd="{"".join(p0[1:])}"',1).replace(re.search(r'values="[^"]*"',tag).group(0),f'values="{rest}"',1)
    t_lead=tag.replace(f'd="{d0}"',f'd="{p0[0]}"',1).replace(re.search(r'values="[^"]*"',tag).group(0),f'values="{lead}"',1)
    return t_rest+'<g>'+vis([(S0,S1)],True)+t_lead+'</g>'
fx=re.sub(r'<path d="M58 60v26M66 60v26M96 60v26M104 60v26"[^>]*><animate attributeName="d"[^>]*/></path>',split,fx)
assert fx.count('<g><animate attributeName="opacity"')>=2
# richer fur
fx=fx.replace('<svg viewBox="0 0 150 90">','<svg viewBox="0 0 150 90"><defs><radialGradient id="fxf" cx=".45" cy=".35" r=".75"><stop offset="0" stop-color="#ee8a3e"/><stop offset=".65" stop-color="#d9692b"/><stop offset="1" stop-color="#b9521e"/></radialGradient></defs>',1)
fx=fx.replace('<ellipse cx="82" cy="52" rx="33" ry="13.5" fill="#d9692b"/>','<ellipse cx="82" cy="52" rx="33" ry="13.5" fill="url(#fxf)"/>',1)
fx=fx.replace('<ellipse cx="48" cy="44" rx="14.5" ry="10.5" fill="#d9692b"/>','<ellipse cx="48" cy="44" rx="14.5" ry="10.5" fill="url(#fxf)"/>',1)
tailfur='<path d="M116 50q8-6 14-12M122 52q8-5 14-10M112 54q10-3 18-6" stroke="#b8501d" stroke-width="1.1" fill="none" opacity=".8"/>'
bodyfur=('<path d="M70 46q2 3 0 6M80 45q2 3 0 6M90 46q2 3 0 6M76 53q2 3 0 5M88 53q2 3 0 5" stroke="#b5501c" stroke-width="1.1" fill="none" stroke-linecap="round"/>'
         '<path d="M50 52 l3 5 2-4 3 6 2-5 3 5 2-4" stroke="#fbf6ec" stroke-width="1.6" fill="#f3ece0" stroke-linejoin="round"/>')
fx=fx.replace('<ellipse cx="74" cy="59" rx="20" ry="5" fill="#f3ece0"/>','<ellipse cx="74" cy="59" rx="20" ry="5" fill="#f3ece0"/>'+bodyfur,1)
fx=fx.replace('<path d="M118 44 Q136 30 148 38 Q138 40 124 50Z" fill="#b8501d"/>','<path d="M118 44 Q136 30 148 38 Q138 40 124 50Z" fill="#b8501d"/>'+tailfur,1)
earfur='<path d="M44 33l1-5M46 33l.6-4M53 35l1.6-5M55 35.5l1-4" stroke="#fbf6ec" stroke-width=".8" stroke-linecap="round"/>'
fx=fx.replace('fill="#1f140c"/><ellipse cx="48"','fill="#1f140c"/>'+earfur+'<ellipse cx="48"',1)
face=('<circle cx="38.6" cy="40.4" r=".55" fill="#fff"/>'
      '<path d="M22 51l-9 -2M22 52.4l-9 2M23 53.6l-7 4" stroke="#fbf6ec" stroke-width=".6" stroke-linecap="round"/>'
      '<path d="M58 44 l4 2 -3 1 4 3" stroke="#fbf6ec" stroke-width="1" fill="none" stroke-linejoin="round"/>')
fx=fx.replace('<path d="M35.5 38.4l8.5-1.8"',face+'<path d="M35.5 38.4l8.5-1.8"',1)
# the swiping paw (front leg raised) with claws, plus swish marks
rot=(f'values="0 58 60;0 58 60;-25 58 60;85 58 60;78 58 60;-10 58 60;-22 58 60;88 58 60;0 58 60;0 58 60" '
     f'keyTimes="0;{kt(S0)};{kt(19.6)};{kt(19.72)};{kt(19.85)};{kt(20.0)};{kt(20.08)};{kt(20.18)};{kt(S1)};1"')
paw=(f'<g opacity="0">{vis([(S0,S1)])}<g><animateTransform attributeName="transform" type="rotate" {rot} dur="42.0s" repeatCount="indefinite"/>'
     '<path d="M58 60 L57 88" stroke="#c25a22" stroke-width="5.2" stroke-linecap="round"/><path d="M57 81 L57 90" stroke="#1f140c" stroke-width="5.6" stroke-linecap="round"/>'
     '<path d="M54 91l-1.6 4.4M57 92l0 4.8M60 91l1.6 4.4" stroke="#fbfaf6" stroke-width="1.3" stroke-linecap="round"/></g></g>'
     f'<g opacity="0">{vis([(19.7,19.92),(20.16,20.36)])}<path d="M24 40 q-14 16 -2 34M17 45 q-11 13 -2 27M10 50 q-7 9 -1 19" stroke="#f6f0e2" stroke-width="1.8" fill="none" stroke-linecap="round" opacity=".9"/></g>')
fx=fx.replace('</svg></div>',paw+'</svg></div>',1)
# fox lunges forward a little while it swipes
lunge=(f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;-12 0;-12 0;0 0;0 0" '
       f'keyTimes="0;{kt(S0)};{kt(19.65)};{kt(20.2)};{kt(S1)};1" dur="42.0s" repeatCount="indefinite"/>')
i=fx.find('</defs>')+7; fx=fx[:i]+'<g>'+lunge+fx[i:].replace('</svg></div>','</g></svg></div>',1)
s=s[:a]+fx+s[b:]
# turkey flinches back and hops each time the paw swings
a2=s.find('<div class="tk">'); i2=s.find('>',s.find('<svg',a2))+1; b2=s.find('</svg></div>',a2)
hop=(f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;-7 -9;-8 0;-8 0;-15 -9;-16 0;0 0;0 0" '
     f'keyTimes="0;{kt(19.68)};{kt(19.8)};{kt(19.92)};{kt(20.14)};{kt(20.26)};{kt(20.38)};{kt(20.5)};1" dur="42.0s" repeatCount="indefinite"/>')
s=s[:i2]+'<g>'+hop+s[i2:b2]+'</g>'+s[b2:]
s=s.replace('<!-- chase-v13 -->','<!-- chase-v14 -->',1)
open(dst,'w').write(s); print('ok',len(s))
