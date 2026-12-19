"""Light versions of the Pi 5 fun extras for the Pi Zero 2 W design (zero-max.html -> zero-fun.html).
Zero rules: only transform/opacity animations, no blur, no glow shadows, no canvas, few moving pieces.
The full versions (canvas fireworks, glow, more balloons, 3D confetti) are only on the Pi 5 living-room design."""
import re
fun = open("/home/claude/scripts/tv_pi5_fun.py").read()
ns = {}
exec(fun.split("s = s.replace('<div class=\"flash\"></div>'")[0].replace('p = "/home/claude/tvdemo/pi5-max.html"\ns = open(p).read()', ''), ns)
SNOWMAN, KID = ns["SNOWMAN"], ns["KID"]
# take the snowman / rain-kid CSS straight from the Pi 5 extras (transforms and opacity only)
pi5css = re.search(r"/\* snowman \(snow only\) \*/(.*?)/\* balloons:", fun, re.S).group(1)

s = open("/home/claude/tvdemo/zero-max.html").read()
s = s.replace('<div class="hello">Welcome,</div>', '<div class="hello" id="hello">Welcome,</div>')
s = s.replace('<div class="dates">Dec 12 – 15, 2026 · make yourselves at home</div>',
              '<div class="dates" id="gdates">Dec 12 – 15, 2026 · make yourselves at home</div>')
s = s.replace('<div id="flies"></div>', '<div id="fwz"></div><div id="flies"></div><div id="occ"></div>' + SNOWMAN + KID + '<div id="confetti"></div>', 1)
s = s.replace('<span>Weather:</span>',
              '<span>Occasion:</span><button data-o="none" aria-pressed="true">Welcome</button><button data-o="birthday">Birthday</button>'
              '<button data-o="xmas">Christmas</button><button data-o="ny">New Year\'s</button><button data-o="july4">4th of July</button>'
              '<span>Weather:</span>', 1)

CSS = r'''<style>
/* ===== occasions + weather characters, Pi Zero 2 W light versions =====
   Only transform/opacity animations: no blur, no glow, no canvas. The Raspberry Pi 5 living-room design
   (pi5-living-room-max.html) has the full versions: canvas fireworks, glowing lights, more balloons, 3D confetti. */
''' + pi5css + r'''
#occ,#fwz,#confetti{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.bal{position:absolute;bottom:430px;width:74px;height:92px;border-radius:50% 50% 48% 48%;animation:float linear infinite}
.bal::before{content:'';position:absolute;left:24px;top:14px;width:16px;height:26px;border-radius:50%;background:rgba(255,255,255,.45);transform:rotate(25deg)}
.bal::after{content:'';position:absolute;left:36px;top:92px;width:2px;height:110px;background:rgba(246,240,226,.7)}
@keyframes float{0%{transform:translate(0,0)}50%{transform:translate(36px,-420px)}100%{transform:translate(-8px,-860px)}}
.bunch{position:absolute;left:930px;top:-30px;width:180px;height:200px}
.bunch .tb{position:absolute;width:64px;height:80px;border-radius:50% 50% 48% 48%;animation:bob2 4s ease-in-out infinite;transform-origin:50% 260%}
.bunch svg{position:absolute;left:0;top:0}
@keyframes bob2{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
.lights,.bunt{position:absolute;left:0;top:0;width:1920px;height:130px}
.bulb{position:absolute;width:20px;height:28px;border-radius:50% 50% 45% 45%;animation:twk 2.4s ease-in-out infinite}
@keyframes twk{50%{opacity:.4}}
#confetti i{position:absolute;top:-30px;width:12px;height:18px;animation:conf linear infinite}
@keyframes conf{to{transform:translate(var(--dx),1160px) rotate(540deg)}}
/* CSS fireworks: each burst is 18 dots flying out from a point and fading */
.fb{position:absolute;width:0;height:0}
.fb i{position:absolute;left:-5px;top:-5px;width:11px;height:11px;border-radius:50%;opacity:0;animation:fbo 3.6s ease-out infinite;animation-delay:inherit}
@keyframes fbo{0%{transform:rotate(var(--a)) translateX(0);opacity:0}4%{opacity:1}55%{transform:rotate(var(--a)) translateX(var(--r)) translateY(26px);opacity:0}100%{opacity:0}}
</style>
'''
s = s.replace('</main>', CSS + '</main>', 1)

JS = r'''
/* ===== occasions (Pi Zero light versions) ===== */
let occ='none';
const rnd=(a,b)=>a+Math.random()*(b-a);
const OCC_TEXT={none:['Welcome,','make yourselves at home'],birthday:['Happy Birthday,','have the best birthday!'],xmas:['Merry Christmas,','happy holidays from all of us'],
 ny:['Happy New Year,','cheers to 2027!'],july4:['Happy 4th of July,','enjoy the fireworks!']};
const occHtml=o=>{
 if(o==='birthday'){const C=['#d63a2f','#f2c464','#8fb8d8','#6c9a78','#e58f5f','#c86bb0'];let h='';
  for(let i=0;i<8;i++)h+='<i class="bal" style="left:'+(rnd(1030,1800)|0)+'px;background:'+C[i%6]+';animation-duration:'+rnd(22,32).toFixed(1)+'s;animation-delay:-'+rnd(0,32).toFixed(1)+'s"></i>';
  const B=[['#d63a2f',30,40],['#f2c464',86,18],['#8fb8d8',60,60]];
  h+='<div class="bunch"><svg width="180" height="200">'+B.map(b=>'<path d="M'+(b[1]+32)+' '+(b[2]+80)+'Q'+(b[1]+20)+' 140 60 200" stroke="#f6f0e2" stroke-width="2" fill="none" opacity=".8"/>').join('')+'</svg>'
   +B.map((b,i)=>'<i class="tb" style="left:'+b[1]+'px;top:'+b[2]+'px;background:'+b[0]+';animation-delay:-'+(i*1.3)+'s"></i>').join('')+'</div>';return h}
 if(o==='xmas'){const C=['#e2483c','#f2c464','#4fa86a','#6fa8e8'];let w='M0 18',b='';
  for(let k=0;k<12;k++){const x0=k*160;w+=' Q'+(x0+80)+' 78 '+(x0+160)+' 18'}
  for(let k=0;k<12;k++)for(let j=1;j<=4;j++){const t=j/5,x=k*160+160*t,y=18+2*(1-t)*t*60;
   b+='<i class="bulb" style="left:'+(x-10|0)+'px;top:'+(y+2|0)+'px;background:'+C[(k*4+j)%4]+';animation-delay:-'+rnd(0,2.4).toFixed(2)+'s"></i>'}
  return '<div class="lights"><svg width="1920" height="120" style="position:absolute;left:0;top:0"><path d="'+w+'" fill="none" stroke="#1d2b22" stroke-width="3"/></svg>'+b+'</div>'}
 if(o==='july4'){const C=['#d63a2f','#f6f0e2','#2f5fa8'];let w='M0 14',f='';
  for(let k=0;k<10;k++){const x0=k*192;w+=' Q'+(x0+96)+' 70 '+(x0+192)+' 14'}
  for(let k=0;k<10;k++)for(let j=1;j<=5;j++){const t=j/6,x=k*192+192*t,y=14+2*(1-t)*t*56;
   f+='<polygon points="'+(x-14)+','+y+' '+(x+14)+','+y+' '+x+','+(y+30)+'" fill="'+C[(j-1)%3]+'"/>'}
  return '<svg class="bunt" width="1920" height="130"><path d="'+w+'" fill="none" stroke="#1d2b22" stroke-width="3"/>'+f+'</svg>'}
 return ''};
const fireworksZ=o=>{const P={ny:['#ffd76a','#fff4c2','#f6f0e2'],july4:['#ff4a3d','#ffffff','#4d8dff']}[o];
 if(!P)return '';const spots=[[1120,190],[1300,400],[1660,430],[1260,90],[1860,250]];
 return spots.map((p,k)=>{let d='';const c=P[k%P.length],r=(130+rnd(0,60))|0;
  for(let i=0;i<18;i++)d+='<i style="--a:'+(i*20)+'deg;--r:'+r+'px;background:'+(i%2?c:P[(k+1)%P.length])+'"></i>';
  return '<div class="fb" style="left:'+p[0]+'px;top:'+p[1]+'px;animation-delay:'+(k*0.72)+'s">'+d+'</div>'}).join('')};
const confettiZ=on=>{if(!on)return '';const C=['#d63a2f','#f2c464','#8fb8d8','#6c9a78','#c86bb0','#f6f0e2'];let h='';
 for(let i=0;i<28;i++)h+='<i style="left:'+(rnd(0,1920)|0)+'px;--dx:'+(rnd(-140,140)|0)+'px;background:'+C[i%6]+';animation-duration:'+rnd(8,13).toFixed(1)+'s;animation-delay:-'+rnd(0,13).toFixed(1)+'s"></i>';return h};
const setOcc=o=>{occ=o;const t=OCC_TEXT[o];document.getElementById('hello').textContent=t[0];
 document.getElementById('gdates').textContent='Dec 12 – 15, 2026 · '+t[1];
 document.getElementById('occ').innerHTML=occHtml(o);document.getElementById('fwz').innerHTML=fireworksZ(o);
 document.getElementById('confetti').innerHTML=confettiZ(o==='birthday'||o==='ny');
 document.querySelectorAll('.picker [data-o]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.o===o))};
document.querySelectorAll('.picker [data-o]').forEach(b=>b.onclick=()=>{setOcc(b.dataset.o);if(b.dataset.o==='ny'||b.dataset.o==='july4'){night=true;setWx()}});
'''
s = s.replace("/* Early check-in / late checkout only shows", JS + "/* Early check-in / late checkout only shows", 1)
s = s.replace("Use the buttons to try each kind of weather and nighttime.",
              "Use the buttons to try each occasion, each kind of weather and nighttime.")
s = re.sub(r'(<p class="note">.*?)</p>', lambda m: m.group(1) +
           ' Occasions and weather characters (light versions for the Pi Zero): a few balloons and a balloon bunch with confetti for birthdays, '
           'twinkling lights for Christmas, simple firework bursts for New Year\'s and the 4th of July, a snowman throwing snowballs in snow and '
           'a kid with an umbrella jumping puddles in rain. The Raspberry Pi 5 living-room TVs use the fuller version of these, with real '
           'rocket fireworks, glowing lights and more balloons.</p>', s, count=1, flags=re.S)
open("/home/claude/tvdemo/zero-fun.html", "w").write(s)
print("ok")
