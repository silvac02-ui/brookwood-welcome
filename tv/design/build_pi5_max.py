"""Build the Raspberry Pi 5 'max graphics' living-room TV welcome screen from the approved
Pi Zero design (tvdemo/zero-max.html): same content and layout, richer visuals, both cabins."""
import re
exec(open("/home/claude/scripts/tv_food_outside.py").read().split("food=[")[0])  # qrsvg()

src = open("/home/claude/tvdemo/zero-max.html").read()
s = src

def dup(pattern, brook_html, label):
    """Mark the Windy item data-cabin=windy and add a Brookwood item after it."""
    global s
    m = re.search(pattern, s, re.S)
    assert m, label
    item = m.group(0)
    windy = item.replace('class="', 'data-cabin="windy" class="', 1)
    s = s[:m.start()] + windy + brook_html + s[m.end():]

I = lambda d, size=44: (f'<svg class="ti" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="#f2c464" '
                        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>')
MTN = '<path d="M3 20l6-11 4 7 2-3 6 7z"/><path d="M9 9l1.5 2.5"/>'
oi = lambda icon, n, d: f'<div data-cabin="brook" class="oi">{I(icon)}<div><b>{n}</b><span>{d}</span></div></div>'

# Brookwood: its own sign's trails and things to do
dup(r'<div class="oi">(?:(?!<div class="oi">).)*?<b>Mineral Springs Trail</b>.*?</div></div>',
    oi(MTN, 'Fightingtown Creek Park', 'Flat creekside walk, great with kids'), 'mineral')
dup(r'<div class="oi">(?:(?!<div class="oi">).)*?<b>Curtis Switch</b>.*?</div></div>',
    oi(MTN, 'Long Creek Falls', 'Waterfall on the Appalachian Trail'), 'curtis')
dup(r'<div class="oi">(?:(?!<div class="oi">).)*?<b>Expedition: Bigfoot!</b>.*?</div></div>',
    oi('<circle cx="5.5" cy="17" r="3"/><circle cx="18.5" cy="17" r="3"/><path d="M5.5 17l4-8h6l3 8M9.5 9L12 17h6.5"/><path d="M2 21h20"/>',
       'Blue Ridge Rail Bikes', 'Pedal electric rail bikes from the depot'), 'bigfoot')

# Brookwood: Kenny's Pizza in McCaysville instead of Papa John's
m = re.search(r'<div class="fi">(?:(?!<div class="fi">).)*?<b>Papa John\'s</b>.*?</svg></div>', s, re.S)
pizza_icon = re.search(r'<svg class="ti".*?</svg>', m.group(0), re.S).group(0)
kenny = (f'<div data-cabin="brook" class="fi">{pizza_icon}<div class="ft"><b>Kenny\'s Pizza &amp; Subs</b>'
         f'<span>Local pizza · McCaysville</span></div>'
         f'{qrsvg("https://maps.google.com/?q=Kennys+Pizza+and+Subs+64+Toccoa+Ave+McCaysville+GA")}</div>')
dup(r'<div class="fi">(?:(?!<div class="fi">).)*?<b>Papa John\'s</b>.*?</svg></div>', kenny, 'papa')

# Brookwood house notes: basketball + creek + games instead of pickleball/putting
m = re.search(r'<div class="it"><span class="trio">.*?Pickleball, hoops &amp; putting<span>All available</span></div></div>', s, re.S)
hoop = re.findall(r'<svg class="hi".*?</svg>', m.group(0), re.S)[1]
creek = ('<svg class="hi" width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#f2c464" stroke-width="1.8" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 9c2.5-2 5-2 7.5 0s5 2 7.5 0 3.5-1.5 5 0"/>'
         '<path d="M2 14c2.5-2 5-2 7.5 0s5 2 7.5 0 3.5-1.5 5 0"/><path d="M2 19c2.5-2 5-2 7.5 0s5 2 7.5 0 3.5-1.5 5 0"/></svg>')
pad = ('<svg class="hi" width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#f2c464" stroke-width="1.8" '
       'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="7" width="20" height="11" rx="5.5"/>'
       '<path d="M7 10.5v4M5 12.5h4"/><circle cx="16" cy="11.5" r="1"/><circle cx="18" cy="13.5" r="1"/></svg>')
brook_it = (f'<div data-cabin="brook" class="it"><span class="trio">{hoop}{creek}{pad}</span>'
            f'<div>Hoops, creek &amp; games<span>All yours to enjoy</span></div></div>')
dup(r'<div class="it"><span class="trio">.*?Pickleball, hoops &amp; putting<span>All available</span></div></div>', brook_it, 'trio')

# header: cabin + today's guest (filled in by script)
s = s.replace('<div class="brand">Windy Valley · Blue Ridge</div>', '<div class="brand" id="brand">Windy Valley · Blue Ridge</div>')
s = s.replace('<div class="hello">Welcome,</div>', '<div class="hello" id="hello">Welcome,</div>')
s = s.replace('<div class="name">Michael!</div>', '<div class="name" id="gname">Michael!</div>')
s = s.replace('<div class="dates">Dec 12 – 15, 2026 · make yourselves at home</div>',
              '<div class="dates" id="gdates">Dec 12 – 15, 2026 · make yourselves at home</div>')
assert 'id="gname"' in s and 'id="gdates"' in s

# titles and notes
s = s.replace('<title>Windy Valley TV welcome, Pi Zero 2 W max</title>', '<title>Living-room TV welcome, Raspberry Pi 5 max</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">',
           '<meta name="claude:search" content="The richest version of the cabin TV welcome screen, for the living-room TVs on a Raspberry Pi 5. '
           'Sun rays and glowing sunset, three gliding mountain ridges with drifting mist, frosted-glass panels, glowing fireflies, shooting stars, '
           'lightning in storms, a sparkling creek for one cabin and wind-blown leaves for the other, plus birthday balloons or holiday lights for the guests staying now.">', s)
s = s.replace('<h1>Windy Valley TV welcome, Pi Zero 2 W max</h1>', '<h1>Living-room TV welcome, Raspberry Pi 5 max</h1>')
s = s.replace('Use the buttons to try each kind of weather and nighttime.',
              "Pick a cabin to see today's guests, and try each kind of weather and nighttime.")
s = re.sub(r'<p class="note">.*?</p>',
           '<p class="note">Today\'s real guests: Amber\'s group at Windy Valley (Brandt\'s birthday, Dec 17–23) and Leigh at Brookwood (Dec 17–22). '
           'On the TVs the name, occasion and dates come from the same guest list as the e-paper signs, the weather from the live Blue Ridge forecast, '
           'and night starts at the real sunset. Raspberry Pi 5 extras over the Pi Zero version: frosted-glass panels, sun rays and a glowing sun, '
           'three mountain ridges with drifting mist, glowing fireflies and moon, shooting stars, lightning in storms, soft out-of-focus snowflakes, '
           'a shimmer across the name, a sparkling creek at Brookwood and blowing leaves at Windy Valley, and birthday balloons or holiday lights for the occasion.</p>', s, flags=re.S)

# picker: cabin buttons first
s = s.replace('<div class="picker" role="group" aria-label="Demo controls"><span>Weather:</span>',
              '<div class="picker" role="group" aria-label="Demo controls"><span>Cabin:</span><button data-c="windy" aria-pressed="true">Windy Valley</button>'
              '<button data-c="brook">Brookwood</button><span>Weather:</span>')

# scene: far ridge + mist + rays + halos (before the two existing mountain layers)
far = re.search(r'<svg class="layer l1".*?</svg>', open('/home/claude/tvdemo/pi5.html').read(), re.S).group(0)
far = re.sub(r'fill="#[0-9a-fA-F]+"', 'fill="#6f8f86"', far, count=1)
scene_extra = (
    '<div class="rays"></div>'
    + far +
    '<div class="mist m1"></div>'
)
s = s.replace('<svg class="layer l2"', scene_extra + '<svg class="layer l2"', 1)
s = s.replace('<svg class="layer l3"', '<div class="mist m2"></div><svg class="layer l3"', 1)
# foreground: creek (Brookwood), leaves (Windy), balloons/lights (occasion), lightning flash
s = s.replace('<div id="flies"></div>',
              '<div class="creek"><svg viewBox="0 0 1920 120" preserveAspectRatio="none" aria-hidden="true">'
              '<path d="M0 40C240 22 480 52 760 36s560-20 820 0 300 10 340 0V120H0z" fill="#2b5d6e"/>'
              '<path d="M0 40C240 22 480 52 760 36s560-20 820 0 300 10 340 0" fill="none" stroke="#8fc3cf" stroke-width="3" opacity=".7"/></svg>'
              '<div class="shine"></div><div id="glints"></div></div>'
              '<div id="leaves"></div><div id="flies"></div><div id="occ"></div><div class="flash"></div>', 1)
# shooting stars live inside the stars layer so they only show at night
s = s.replace('<div class="stars" id="stars"></div>', '<div class="stars"><div id="stars"></div><i class="shoot"></i><i class="shoot s2"></i></div>', 1)

CSS = r'''<style>
/* ===== Raspberry Pi 5 max: extra visuals on top of the approved design ===== */
.glass{background:rgba(18,40,28,.56);backdrop-filter:blur(22px) saturate(1.45);-webkit-backdrop-filter:blur(22px) saturate(1.45);
  box-shadow:0 24px 70px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.22)}
.sun{box-shadow:0 0 70px 26px rgba(246,195,92,.5),0 0 220px 90px rgba(246,150,80,.28)}
.moon{box-shadow:0 0 60px 18px rgba(241,234,214,.35),0 0 180px 60px rgba(160,180,230,.18)}
.rays{position:absolute;left:1215px;top:420px;width:2600px;height:2600px;margin:-1300px 0 0 -1300px;border-radius:50%;
  background:repeating-conic-gradient(rgba(255,236,190,.22) 0 4deg,rgba(255,236,190,0) 4deg 13deg);
  -webkit-mask:radial-gradient(circle,#000 0,#000 18%,transparent 60%);mask:radial-gradient(circle,#000 0,#000 18%,transparent 60%);
  mix-blend-mode:screen;animation:spin 140s linear infinite,raysfade 90s ease-in-out infinite alternate}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes raysfade{0%,35%{opacity:.9}65%,100%{opacity:0}}
.l1{height:430px;animation:pan 160s linear infinite;opacity:.85}
.mist{position:absolute;left:-300px;right:-300px;height:170px;pointer-events:none;
  background:radial-gradient(ellipse at center,rgba(246,240,226,.42),rgba(246,240,226,0) 68%);filter:blur(16px)}
.m1{bottom:250px;animation:mist 34s ease-in-out infinite alternate}
.m2{bottom:150px;height:130px;opacity:.7;animation:mist 26s ease-in-out infinite alternate-reverse}
@keyframes mist{to{transform:translateX(260px)}}
.fly{box-shadow:0 0 14px 6px rgba(255,220,120,.6)}
.stars i{box-shadow:0 0 4px 1px rgba(255,255,255,.6)}
.stars .shoot{position:absolute;left:300px;top:120px;width:260px;height:3px;border-radius:3px;box-shadow:none;
  background:linear-gradient(90deg,rgba(255,255,255,0),#fff);opacity:0;transform:rotate(18deg);animation:shoot 13s ease-in infinite}
.stars .shoot.s2{left:900px;top:60px;animation-delay:6.5s;animation-duration:17s}
@keyframes shoot{0%,92%{opacity:0;translate:0 0}94%{opacity:1}100%{opacity:0;translate:520px 170px}}
/* storms and snow */
.flash{position:absolute;inset:0;background:#e8f0ff;opacity:0;display:none;pointer-events:none}
.w-rain .flash{display:block;animation:flash 11s infinite}
@keyframes flash{0%,90%,100%{opacity:0}91%{opacity:.55}92%{opacity:.05}93.5%{opacity:.4}95%{opacity:0}}
.snow i:nth-child(5n){filter:blur(2.5px);transform-origin:center;scale:2.2}
.w-rain .rays,.w-snow .rays,.w-cloudy .rays{opacity:.35!important}
.w-rain .rays,.w-snow .rays,.t-night .rays{display:none}
.w-rain .mist,.w-snow .mist{opacity:1;background:radial-gradient(ellipse at center,rgba(220,226,232,.55),rgba(220,226,232,0) 68%)}
/* the guest's name: soft glow and a shimmer that sweeps across it */
.name{background:linear-gradient(100deg,var(--cr) 42%,#fff3c4 50%,var(--cr) 58%) 0 0/300% 100%;-webkit-background-clip:text;background-clip:text;
  padding-bottom:.14em;margin-bottom:-.14em;color:transparent;filter:drop-shadow(0 6px 26px rgba(0,0,0,.4));animation:rise 1.2s ease-out .7s forwards,shine 9s linear 2.5s infinite}
@keyframes shine{0%{background-position:100% 0}35%,100%{background-position:0 0}}
/* menu and pages */
#menu button.sel{box-shadow:0 0 34px rgba(242,196,100,.5)}
.pane{filter:blur(10px);transition:opacity .5s,transform .5s,filter .5s}
.pane.on{filter:none}
/* Brookwood: the creek in front of the trees, with moving light on the water */
.creek{position:absolute;left:0;right:0;bottom:0;height:120px;display:none;pointer-events:none}
.creek svg{position:absolute;inset:0;width:100%;height:100%}
.creek .shine{position:absolute;left:0;right:0;top:46px;bottom:0;mix-blend-mode:screen;opacity:.8;
  background:radial-gradient(ellipse 46px 3px at 50% 50%,rgba(215,242,252,.75),rgba(215,242,252,0)) 0 0/190px 18px,
  radial-gradient(ellipse 30px 2px at 50% 50%,rgba(215,242,252,.6),rgba(215,242,252,0)) 95px 9px/170px 18px;animation:flow 9s linear infinite}
@keyframes flow{to{background-position:380px 0,435px 9px}}
.creek i{position:absolute;width:6px;height:6px;border-radius:50%;background:#fff;box-shadow:0 0 10px 3px rgba(220,245,255,.8);animation:glint 3s ease-in-out infinite}
@keyframes glint{0%,100%{opacity:0;transform:scale(.4)}50%{opacity:1;transform:scale(1)}}
.t-night .creek svg path:first-child{fill:#1a3442}.t-night .creek .shine{opacity:.3}
/* Windy Valley: leaves blowing through the valley */
#leaves{position:absolute;inset:0;overflow:hidden;pointer-events:none}
#leaves i{position:absolute;left:-60px;width:22px;height:14px;border-radius:0 100% 0 100%;animation:blow linear infinite}
@keyframes blow{0%{transform:translate(0,0) rotate(0)}25%{transform:translate(520px,-60px) rotate(200deg)}50%{transform:translate(1040px,30px) rotate(380deg)}
  75%{transform:translate(1560px,-40px) rotate(560deg)}100%{transform:translate(2080px,20px) rotate(740deg)}}
.w-snow #leaves,.w-rain #leaves{display:none}
.c-brook .creek{display:block}.c-brook #leaves{display:none}
.c-brook [data-cabin=windy],.c-windy [data-cabin=brook]{display:none!important}
/* occasion: birthday balloons float up; holiday lights twinkle along the top */
#occ{position:absolute;inset:0;pointer-events:none}
.bal{position:absolute;bottom:430px;width:74px;height:92px;border-radius:50% 50% 48% 48%;animation:float linear infinite}
.bal::before{content:'';position:absolute;left:24px;top:14px;width:16px;height:26px;border-radius:50%;background:rgba(255,255,255,.45);transform:rotate(25deg)}
.bal::after{content:'';position:absolute;left:36px;top:92px;width:2px;height:120px;background:rgba(246,240,226,.7)}
@keyframes float{0%{transform:translate(0,0) rotate(-4deg)}50%{transform:translate(40px,-420px) rotate(4deg)}100%{transform:translate(-10px,-860px) rotate(-3deg)}}
.lights{position:absolute;left:0;top:0;width:1920px;height:120px}
.bulb{position:absolute;width:20px;height:28px;border-radius:50% 50% 45% 45%;animation:twinkle 2.4s ease-in-out infinite}
@keyframes twinkle{0%,100%{opacity:1;filter:brightness(1.2)}50%{opacity:.45;filter:brightness(.7)}}
@media (prefers-reduced-motion:reduce){.rays,.mist,#leaves,#occ .bal{display:none}}
</style>
'''
s = s.replace('<style>\n.glass{', CSS + '<style>\n.glass{', 1)
# make sure later base .glass rule doesn't win: put our block after it instead
s = s.replace(CSS + '<style>\n.glass{', '<style>\n.glass{', 1)
s = s.replace('</main>', CSS + '</main>', 1)

JS = r'''
/* ===== Raspberry Pi 5 max ===== */
const GUESTS={
 windy:{brand:'Windy Valley · Blue Ridge',hello:'Happy Birthday,',name:'Brandt!',dates:'Dec 17 – 23, 2026 · have the best birthday!',occ:'birthday'},
 brook:{brand:'The View at the Blue · Brookwood',hello:'Merry Christmas,',name:'Leigh!',dates:'Dec 17 – 22, 2026 · happy holidays from all of us',occ:'xmas'}};
var cab='windy';
const rnd=(a,b)=>a+Math.random()*(b-a);
let lv='',LC=['#d9653f','#f2c464','#b5482c','#e8a33d','#8a9a3c'];
for(let i=0;i<16;i++)lv+='<i style="top:'+(rnd(380,900)|0)+'px;background:'+LC[i%5]+';animation-duration:'+rnd(14,24).toFixed(1)+'s;animation-delay:-'+rnd(0,24).toFixed(1)+'s"></i>';
document.getElementById('leaves').innerHTML=lv;
let gl='';for(let i=0;i<18;i++)gl+='<i style="left:'+(rnd(20,1900)|0)+'px;top:'+(rnd(55,110)|0)+'px;animation-delay:-'+rnd(0,3).toFixed(1)+'s;animation-duration:'+rnd(2,4).toFixed(1)+'s"></i>';
document.getElementById('glints').innerHTML=gl;
const occHtml=o=>{
 if(o==='birthday'){const C=['#d63a2f','#f2c464','#8fb8d8','#6c9a78','#e58f5f','#c86bb0'];let h='';
  for(let i=0;i<9;i++)h+='<i class="bal" style="left:'+(rnd(1030,1800)|0)+'px;background:'+C[i%6]+';animation-duration:'+rnd(24,34).toFixed(1)+'s;animation-delay:-'+rnd(0,34).toFixed(1)+'s"></i>';return h}
 if(o==='xmas'){const C=['#e2483c','#f2c464','#4fa86a','#6fa8e8'];let w='M0 18',b='';
  for(let k=0;k<12;k++){const x0=k*160;w+=' Q'+(x0+80)+' 78 '+(x0+160)+' 18'}
  for(let k=0;k<12;k++)for(let j=1;j<=4;j++){const t=j/5,x=k*160+160*t,y=18+2*(1-t)*t*60,c=C[(k*4+j)%4];
   b+='<i class="bulb" style="left:'+(x-10|0)+'px;top:'+(y+2|0)+'px;background:'+c+';box-shadow:0 0 18px 6px '+c+'99;animation-delay:-'+rnd(0,2.4).toFixed(2)+'s"></i>'}
  return '<div class="lights"><svg width="1920" height="120" style="position:absolute;left:0;top:0"><path d="'+w+'" fill="none" stroke="#1d2b22" stroke-width="3"/></svg>'+b+'</div>'}
 return ''};
const setCab=c=>{cab=c;const g=GUESTS[c];
 document.getElementById('brand').textContent=g.brand;
 const h=document.getElementById('hello'),n=document.getElementById('gname'),d=document.getElementById('gdates');
 h.textContent=g.hello;n.textContent=g.name;d.textContent=g.dates;
 [h,n,d].forEach(e=>{e.style.animation='none';e.offsetWidth;e.style.animation=''});
 document.getElementById('occ').innerHTML=occHtml(g.occ);
 document.querySelectorAll('.picker [data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===c));setWx()};
document.querySelectorAll('.picker [data-c]').forEach(b=>b.onclick=()=>setCab(b.dataset.c));
setCab('windy');
'''
s = s.replace("tv.className='tv w-'+wx+(night?' t-night':'')", "tv.className='tv c-'+(typeof cab==='undefined'?'windy':cab)+' w-'+wx+(night?' t-night':'')")
assert "c-'+(typeof cab" in s
s = s.replace("/* Early check-in / late checkout only shows", JS + "/* Early check-in / late checkout only shows", 1)
# today's real stays: Amber's group leaves Dec 23 and Dan arrives Dec 23 (no late checkout); nobody left Dec 17 (early ok)
s = s.replace('const SAME_DAY_CHECKOUT=false, SAME_DAY_CHECKIN=true;', 'const SAME_DAY_CHECKOUT=false, SAME_DAY_CHECKIN=true;  // Windy, Amber: no one left Dec 17, Dan arrives Dec 23')
open("/home/claude/tvdemo/pi5-max.html", "w").write(s)
print("ok", len(s))
