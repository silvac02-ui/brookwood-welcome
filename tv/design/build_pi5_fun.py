"""Add the fun extras to the Pi 5 living-room screen (run after tv_pi5_max.py):
more balloons + confetti for birthdays, fireworks for New Year's and the 4th of July,
a snowman throwing snowballs when it snows, a kid with an umbrella jumping puddles when it rains."""
import re
p = "/home/claude/tvdemo/pi5-max.html"
s = open(p).read()

# ---------- cartoon characters (stand on the ground below the panels) ----------
SNOWMAN = '''<div class="snowman" aria-hidden="true"><svg viewBox="0 0 170 190" width="170" height="190">
 <ellipse cx="80" cy="182" rx="78" ry="10" fill="#eef4f8"/>
 <circle cx="80" cy="142" r="40" fill="#fbfdff" stroke="#c9d9e6" stroke-width="3"/>
 <circle cx="80" cy="92" r="29" fill="#fbfdff" stroke="#c9d9e6" stroke-width="3"/>
 <circle cx="80" cy="128" r="3.5" fill="#26313a"/><circle cx="80" cy="146" r="3.5" fill="#26313a"/><circle cx="80" cy="96" r="3" fill="#26313a"/>
 <path d="M58 70q22 12 44 0l2 10q-24 12-48 0z" fill="#d63a2f"/><path d="M90 76l10 24-9 2-6-24z" fill="#b82f26"/>
 <path d="M54 92L18 70M30 77l-10-1M30 77l-4-10" stroke="#6b4a2e" stroke-width="4" stroke-linecap="round" fill="none"/>
 <g class="sm-arm"><path d="M106 90L138 70M128 76l8 1M128 76l2-9" stroke="#6b4a2e" stroke-width="4" stroke-linecap="round" fill="none"/><circle class="sm-hold" cx="140" cy="68" r="7" fill="#fff" stroke="#c9d9e6" stroke-width="2"/></g>
 <circle cx="80" cy="50" r="22" fill="#fbfdff" stroke="#c9d9e6" stroke-width="3"/>
 <circle cx="72" cy="45" r="3" fill="#26313a"/><circle cx="88" cy="45" r="3" fill="#26313a"/>
 <path d="M80 51l20 5-20 3z" fill="#f08a2c"/>
 <path d="M70 60q10 7 20 0" stroke="#26313a" stroke-width="2.6" fill="none" stroke-linecap="round"/>
 <rect x="62" y="20" width="36" height="9" rx="2" fill="#26313a"/><rect x="68" y="-4" width="24" height="26" rx="3" fill="#26313a"/><rect x="68" y="14" width="24" height="5" fill="#d63a2f"/>
</svg><i class="sb"><i></i></i><i class="splat"><i></i><i></i><i></i><i></i><i></i></i></div>'''

KID = '''<div class="rainkid" aria-hidden="true">
 <i class="pud" style="left:0"></i><i class="pud" style="left:130px"></i><i class="pud" style="left:260px"></i><i class="pud" style="left:390px"></i><i class="pud" style="left:520px"></i>
 <div class="walker"><div class="hopper"><svg viewBox="0 0 130 170" width="130" height="170">
  <path d="M10 52Q65-8 120 52q-9-7-18 0-9-7-18 0-9-7-19 0-9-7-18 0-9-7-18 0-9-7-19 0z" fill="#d63a2f"/>
  <path d="M28 46Q42 16 65 8M65 8q14 10 19 40M65 8v44" stroke="#a82820" stroke-width="2" fill="none"/>
  <path d="M65 52v56q0 9-8 9" stroke="#3a3a3a" stroke-width="4" fill="none" stroke-linecap="round"/>
  <path d="M42 100q-6 34-4 44h44q2-10-4-44z" fill="#f2c233"/>
  <path d="M60 104q-2 18 0 40" stroke="#d9a71f" stroke-width="2"/>
  <circle cx="60" cy="86" r="19" fill="#f2c233"/><circle cx="60" cy="88" r="13" fill="#f3c9a3"/>
  <circle cx="55" cy="87" r="2" fill="#2b2b2b"/><circle cx="65" cy="87" r="2" fill="#2b2b2b"/>
  <path d="M55 94q5 4 10 0" stroke="#2b2b2b" stroke-width="2" fill="none" stroke-linecap="round"/>
  <path d="M76 112l-11 4" stroke="#f2c233" stroke-width="8" stroke-linecap="round"/>
  <path d="M48 144v14M72 144v14" stroke="#2f4f8f" stroke-width="7" stroke-linecap="round"/>
  <path d="M40 156h16v8H38zM66 156h16l2 8H66z" fill="#d63a2f"/>
 </svg></div><i class="splash"><i></i><i></i><i></i><i></i><i></i><i></i></i></div></div>'''

s = s.replace('<div class="flash"></div>',
              '<div class="flash"></div>' + SNOWMAN + KID + '<div id="confetti"></div>', 1)
# fireworks canvas: in the sky, behind the mountains
s = s.replace('<div class="rays"></div>', '<div class="rays"></div><canvas id="fw" width="1920" height="1080"></canvas>', 1)

CSS = r'''<style>
/* ===== fun extras ===== */
#fw{position:absolute;left:0;top:0;width:1920px;height:1080px;display:none;pointer-events:none}
.o-ny #fw,.o-july4 #fw{display:block}
/* snowman (snow only) */
.snowman{position:absolute;left:560px;bottom:4px;width:170px;height:190px;display:none;z-index:5;transform:scale(.85);transform-origin:0 100%}
.w-snow .snowman{display:block}
.sm-arm{transform-origin:106px 90px;animation:throw 3.2s ease-in-out infinite}
@keyframes throw{0%,20%{transform:rotate(0)}45%{transform:rotate(55deg)}52%{transform:rotate(-38deg)}70%,100%{transform:rotate(0)}}
.sm-hold{animation:hold 3.2s linear infinite}
@keyframes hold{0%,8%{opacity:0}12%,51%{opacity:1}52%,100%{opacity:0}}
.sb{position:absolute;left:140px;top:44px;animation:sbx 3.2s linear infinite}
.sb i{display:block;width:16px;height:16px;border-radius:50%;background:#fff;box-shadow:0 0 0 2px #c9d9e6;animation:sby 3.2s infinite}
@keyframes sbx{0%,51%{transform:translateX(0);opacity:0}52%{opacity:1}80%{transform:translateX(330px);opacity:1}81%,100%{transform:translateX(330px);opacity:0}}
@keyframes sby{0%,52%{transform:translateY(0);animation-timing-function:ease-out}66%{transform:translateY(-110px);animation-timing-function:ease-in}80%,100%{transform:translateY(120px)}}
.splat{position:absolute;left:478px;top:172px}
.splat i{position:absolute;width:9px;height:9px;border-radius:50%;background:#fff;opacity:0;animation:splat 3.2s ease-out infinite}
.splat i:nth-child(1){--x:-26px;--y:-18px}.splat i:nth-child(2){--x:22px;--y:-22px}.splat i:nth-child(3){--x:-12px;--y:-30px}
.splat i:nth-child(4){--x:30px;--y:-6px}.splat i:nth-child(5){--x:-32px;--y:-4px}
@keyframes splat{0%,79%{opacity:0;transform:none}81%{opacity:1}95%{opacity:0;transform:translate(var(--x),var(--y))}100%{opacity:0}}
/* rain kid jumping puddles (rain only) */
.rainkid{position:absolute;left:560px;bottom:2px;width:650px;height:190px;display:none;z-index:5;transform:scale(.85);transform-origin:0 100%}
.w-rain .rainkid{display:block}
.pud{position:absolute;bottom:0;margin-left:20px;width:96px;height:16px;border-radius:50%;background:rgba(120,160,190,.75);box-shadow:inset 0 2px 0 rgba(220,240,255,.6)}
.walker{position:absolute;left:3px;bottom:6px;width:130px;height:180px;animation:walk 10s linear infinite}
@keyframes walk{0%{transform:translateX(0) scaleX(1)}49.99%{transform:translateX(520px) scaleX(1)}50%{transform:translateX(520px) scaleX(-1)}100%{transform:translateX(0) scaleX(-1)}}
.hopper{position:absolute;left:0;bottom:0;animation:hop 1.25s infinite}
@keyframes hop{0%{transform:translateY(0) rotate(0);animation-timing-function:ease-out}50%{transform:translateY(-58px) rotate(-4deg);animation-timing-function:ease-in}100%{transform:translateY(0)}}
.splash{position:absolute;left:62px;bottom:0}
.splash i{position:absolute;width:8px;height:8px;border-radius:50%;background:#bfe0f2;opacity:0;animation:spl 1.25s ease-out infinite}
.splash i:nth-child(1){--x:-46px;--y:-34px}.splash i:nth-child(2){--x:-26px;--y:-52px}.splash i:nth-child(3){--x:-8px;--y:-40px}
.splash i:nth-child(4){--x:12px;--y:-54px}.splash i:nth-child(5){--x:30px;--y:-36px}.splash i:nth-child(6){--x:48px;--y:-22px}
@keyframes spl{0%{opacity:1;transform:none}40%{opacity:.9}70%,100%{opacity:0;transform:translate(var(--x),var(--y))}}
/* balloons: more of them, different sizes, plus a bunch tied to the welcome panel */
.bal{width:calc(74px*var(--z,1));height:calc(92px*var(--z,1))}
.bal::before{left:calc(24px*var(--z,1));top:calc(14px*var(--z,1))}
.bal::after{left:calc(36px*var(--z,1));top:calc(92px*var(--z,1))}
.bunch{position:absolute;left:930px;top:-30px;width:180px;height:200px}
.bunch .tb{position:absolute;width:64px;height:80px;border-radius:50% 50% 48% 48%;animation:bob2 4s ease-in-out infinite;transform-origin:50% 260%}
.bunch .tb::before{content:'';position:absolute;left:18px;top:12px;width:13px;height:21px;border-radius:50%;background:rgba(255,255,255,.45);transform:rotate(25deg)}
.bunch svg{position:absolute;left:0;top:0}
@keyframes bob2{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
/* confetti showers (birthdays and New Year's) */
#confetti{position:absolute;inset:0;pointer-events:none;overflow:hidden}
#confetti i{position:absolute;top:-30px;width:12px;height:18px;animation:conf linear infinite}
@keyframes conf{0%{transform:translate(0,0) rotate(0) rotateY(0)}100%{transform:translate(var(--dx),1160px) rotate(720deg) rotateY(1080deg)}}
/* July 4 bunting */
.bunt{position:absolute;left:0;top:0;width:1920px;height:130px}
</style>
'''
s = s.replace('</main>', CSS + '</main>', 1)

# occasion picker
s = s.replace('<span>Weather:</span>',
              '<span>Occasion:</span><button data-o="guest" aria-pressed="true">Today\'s guests</button><button data-o="birthday">Birthday</button>'
              '<button data-o="xmas">Christmas</button><button data-o="ny">New Year\'s</button><button data-o="july4">4th of July</button>'
              '<span>Weather:</span>', 1)

JS = r'''
/* ===== fun extras ===== */
var occOverride=null;
const OCC_TEXT={birthday:['Happy Birthday,','have the best birthday!'],xmas:['Merry Christmas,','happy holidays from all of us'],
 ny:['Happy New Year,','cheers to 2027!'],july4:['Happy 4th of July,','enjoy the fireworks!']};
const occHtml2=o=>{
 if(o==='birthday'){const C=['#d63a2f','#f2c464','#8fb8d8','#6c9a78','#e58f5f','#c86bb0','#f6f0e2'];let h='';
  for(let i=0;i<16;i++){const z=rnd(.7,1.3).toFixed(2);h+='<i class="bal" style="--z:'+z+';left:'+(i%5<2?rnd(640,790):rnd(1640,1850)|0).toFixed(0)+'px;background:'+C[i%7]+';animation-duration:'+rnd(20,34).toFixed(1)+'s;animation-delay:-'+rnd(0,34).toFixed(1)+'s"></i>'}
  const B=[['#d63a2f',30,40],['#f2c464',86,18],['#8fb8d8',60,60],['#c86bb0',112,58]];
  h+='<div class="bunch"><svg width="180" height="200">'+B.map(b=>'<path d="M'+(b[1]+32)+' '+(b[2]+80)+'Q'+(b[1]+20)+' 140 60 200" stroke="#f6f0e2" stroke-width="2" fill="none" opacity=".8"/>').join('')+'</svg>'
   +B.map((b,i)=>'<i class="tb" style="left:'+b[1]+'px;top:'+b[2]+'px;background:'+b[0]+';animation-delay:-'+(i*1.1)+'s"></i>').join('')+'</div>';
  return h}
 if(o==='july4'){const C=['#d63a2f','#f6f0e2','#2f5fa8'];let w='M0 14',f='';
  for(let k=0;k<10;k++){const x0=k*192;w+=' Q'+(x0+96)+' 70 '+(x0+192)+' 14'}
  for(let k=0;k<10;k++)for(let j=1;j<=5;j++){const t=j/6,x=k*192+192*t,y=14+2*(1-t)*t*56;
   f+='<polygon points="'+(x-14)+','+(y)+' '+(x+14)+','+(y)+' '+x+','+(y+30)+'" fill="'+C[(j-1)%3]+'"/>'}
  return '<svg class="bunt" width="1920" height="130"><path d="'+w+'" fill="none" stroke="#1d2b22" stroke-width="3"/>'+f+'</svg>'}
 return occHtml(o)};
const confetti=on=>{const el=document.getElementById('confetti');if(!on){el.innerHTML='';return}
 const C=['#d63a2f','#f2c464','#8fb8d8','#6c9a78','#c86bb0','#f6f0e2'];let h='';
 for(let i=0;i<70;i++)h+='<i style="left:'+(rnd(0,1920)|0)+'px;--dx:'+(rnd(-160,160)|0)+'px;background:'+C[i%6]+';animation-duration:'+rnd(7,13).toFixed(1)+'s;animation-delay:-'+rnd(0,13).toFixed(1)+'s;border-radius:'+(i%3?'2px':'50%')+'"></i>';
 el.innerHTML=h};
/* fireworks on a canvas: launch, burst, fall with gravity, fade with trails */
const fw=document.getElementById('fw'),fx=fw.getContext('2d');let parts=[],rockets=[],fwOn=false,fwPal=[],nextLaunch=0;
const PAL={ny:['#ffd76a','#fff4c2','#f6f0e2','#ffb347','#e8e8ff'],july4:['#ff4a3d','#ffffff','#4d8dff','#ff4a3d','#4d8dff']};
const burst=(x,y)=>{const c1=fwPal[Math.random()*fwPal.length|0],c2=fwPal[Math.random()*fwPal.length|0],n=80+(Math.random()*50|0),ring=Math.random()<.3,willow=Math.random()<.25;
 for(let i=0;i<n;i++){const a=Math.PI*2*i/n,sp=ring?5.2:rnd(1.2,6.4);
  parts.push({x,y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,life:1,dec:willow?rnd(.006,.009):rnd(.011,.019),g:willow?.05:.075,c:i%2?c1:c2,tw:Math.random()<.3})}};
const tick=t=>{if(!fwOn)return;
 fx.globalCompositeOperation='destination-out';fx.fillStyle='rgba(0,0,0,.2)';fx.fillRect(0,0,1920,1080);fx.globalCompositeOperation='lighter';
 if(t>nextLaunch){rockets.push({x:rnd(250,1800),y:1080,vx:rnd(-1.2,1.2),vy:rnd(-17,-13),c:'#fff2cc'});nextLaunch=t+rnd(450,1300);
  if(Math.random()<.25)rockets.push({x:rnd(250,1800),y:1080,vx:rnd(-1,1),vy:rnd(-16,-13),c:'#fff2cc'})}
 rockets=rockets.filter(r=>{r.x+=r.vx;r.y+=r.vy;r.vy+=.2;fx.fillStyle=r.c;fx.beginPath();fx.arc(r.x,r.y,2.6,0,7);fx.fill();
  if(r.vy>-2.2){burst(r.x,r.y);return false}return true});
 parts=parts.filter(q=>{q.vx*=.985;q.vy=q.vy*.985+q.g;q.x+=q.vx;q.y+=q.vy;q.life-=q.dec;if(q.life<=0)return false;
  if(!q.tw||Math.random()<.6){fx.globalAlpha=Math.min(1,q.life*1.4);fx.fillStyle=q.c;fx.beginPath();fx.arc(q.x,q.y,1.2+2*q.life,0,7);fx.fill()}return true});
 fx.globalAlpha=1;requestAnimationFrame(tick)};
const fireworks=o=>{const on=o==='ny'||o==='july4';fwPal=PAL[o]||[];if(on&&!fwOn){fwOn=true;requestAnimationFrame(tick)}
 if(!on){fwOn=false;fx.clearRect(0,0,1920,1080);parts=[];rockets=[]}};
const applyOcc=()=>{const g=GUESTS[cab],o=occOverride||g.occ;
 tv.dataset.occ=o;['birthday','xmas','ny','july4'].forEach(k=>tv.classList.toggle('o-'+k,o===k));
 const h=document.getElementById('hello'),d=document.getElementById('gdates'),tx=OCC_TEXT[o];
 h.textContent=tx[0];d.textContent=g.dates.split(' · ')[0]+' · '+tx[1];
 document.getElementById('occ').innerHTML=occHtml2(o);confetti(o==='birthday'||o==='ny');fireworks(o);
 document.querySelectorAll('.picker [data-o]').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.o==='guest'&&!occOverride)||b.dataset.o===occOverride))};
document.querySelectorAll('.picker [data-o]').forEach(b=>b.onclick=()=>{occOverride=b.dataset.o==='guest'?null:b.dataset.o;
 if(occOverride==='ny'||occOverride==='july4'){night=true}applyOcc();setWx()});
'''
# hook: run applyOcc after every cabin change and keep o- classes when weather changes
s = s.replace("document.querySelectorAll('.picker [data-c]').forEach(b=>b.onclick=()=>setCab(b.dataset.c));\nsetCab('windy');",
              JS + "document.querySelectorAll('.picker [data-c]').forEach(b=>b.onclick=()=>{setCab(b.dataset.c);applyOcc();setWx()});\nsetCab('windy');applyOcc();setWx();")
assert 'applyOcc();setWx();' in s
s = s.replace("' w-'+wx+(night?' t-night':'')", "' w-'+wx+(night?' t-night':'')+(tv.dataset.occ?' o-'+tv.dataset.occ:'')", 1)
assert "' o-'+tv.dataset.occ" in s

s = s.replace("Pick a cabin to see today's guests, and try each kind of weather and nighttime.",
              "Pick a cabin to see today's guests, try each occasion, and each kind of weather and nighttime.")
s = s.replace("and birthday balloons or holiday lights for the occasion.</p>",
              "and for the occasion: balloons and confetti for birthdays, holiday lights for Christmas, fireworks for New Year's and the 4th of July. "
              "When it snows a snowman throws snowballs, and when it rains a kid with an umbrella jumps from puddle to puddle.</p>")
open(p, "w").write(s)
print("ok")
