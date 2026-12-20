"""Painted-scene mode for the Pi 5 living-room screen (run after tv_pi5_max.py and tv_pi5_fun.py).
A painted Blue Ridge cabin (made in Higgsfield) fills the TV and is brought to life in the browser:
slow camera drift, falling snow at three depths, twinkling porch and tree lights, flickering lanterns,
glowing windows, chimney smoke and a moon glow. While nobody uses the remote the screen shows just the
scene, the welcome and the weather; any remote button brings the menu back, and it returns to the
scene after 90 seconds without a button press."""
import base64, json, re
p = "/home/claude/tvdemo/pi5-max.html"
s = open(p).read()
img = base64.b64encode(open("/home/claude/scene/cabin.webp", "rb").read()).decode()
bulbs = json.load(open("/home/claude/scene/bulbs2.json"))
# extra points along the railing light strings (not all bulbs were picked up)
def along(x0, y0, x1, y1, sag, n):
    out = []
    for k in range(n):
        t = (k + .5) / n
        out.append((int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t + 4 * sag * t * (1 - t)), None))
    return out
rail = along(972, 660, 1118, 668, 8, 7) + along(1245, 670, 1410, 662, 8, 8) + along(1420, 660, 1500, 664, 5, 4)
pts = bulbs + rail
COL = ['#ff5a4a', '#ffd35a', '#59d27a', '#6aa8ff', '#ff9a3c']
def col(h, k):
    if h is None: return COL[k % 5]
    hh = h * 2
    return '#ff5a4a' if hh < 20 or hh > 330 else '#ffb347' if hh < 45 else '#ffd35a' if hh < 70 else '#59d27a' if hh < 170 else '#6aa8ff' if hh < 260 else '#e07ad8'
b_html = ''.join(f'<i class="bl" style="left:{x}px;top:{y}px;--c:{col(h,k)};animation-duration:{1.6+(k*37%23)/10:.1f}s;animation-delay:-{(k*53%31)/10:.1f}s"></i>'
                 for k, (x, y, h) in enumerate(pts))
wins = [(1273, 416, 130), (1615, 422, 110), (1155, 622, 150), (1280, 612, 120), (1410, 622, 150), (1570, 622, 120)]
w_html = ''.join(f'<i class="wg" style="left:{x}px;top:{y}px;--r:{r}px;animation-delay:-{k*1.3:.1f}s"></i>' for k, (x, y, r) in enumerate(wins))
lans = [(354, 793), (462, 737), (719, 756)]
l_html = ''.join(f'<i class="lg" style="left:{x}px;top:{y}px;animation-delay:-{k*.7:.1f}s"></i>' for k, (x, y) in enumerate(lans))
smoke = ''.join(f'<i style="animation-delay:-{k*2.2:.1f}s"></i>' for k in range(6))

SCENE = (f'<div id="scene" aria-hidden="true"><div class="kb"><img alt="" src="data:image/webp;base64,{img}">'
         f'<i class="moonglow"></i>{w_html}{l_html}<div class="smoke">{smoke}</div>{b_html}</div>'
         f'<canvas id="snowc" width="1920" height="1080"></canvas></div>')
s = s.replace('<div class="creek">', SCENE + '<div class="creek">', 1)
s = s.replace('<div class="hint">', '<div class="wake"><span class="key">OK</span> Press any button for Wi-Fi, food &amp; things to do</div><div class="hint">', 1)

CSS = r'''<style>
/* ===== painted scene (Pi 5) ===== */
#scene{position:absolute;inset:0;z-index:0;display:none;overflow:hidden;background:#0d1a2c}
.bg-paint #scene{display:block}
.bg-paint #fw{z-index:1}
.bg-paint .creek,.bg-paint #leaves{display:none}
#scene .kb{position:absolute;inset:0;transform-origin:66% 58%;animation:kb 80s ease-in-out infinite alternate}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.08) translate(-10px,6px)}}
#scene img{position:absolute;inset:0;width:1920px;height:1080px}
#scene .kb>i,#scene .smoke{position:absolute;pointer-events:none}
.bl{width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;mix-blend-mode:screen;
  background:radial-gradient(circle,#fff 0 12%,var(--c) 26%,transparent 70%);animation:blk ease-in-out infinite}
@keyframes blk{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.15;transform:scale(.6)}}
.wg{width:var(--r);height:var(--r);margin:calc(var(--r)/-2) 0 0 calc(var(--r)/-2);border-radius:50%;mix-blend-mode:screen;
  background:radial-gradient(circle,rgba(255,190,90,.55),rgba(255,150,60,.18) 45%,transparent 70%);animation:wgl 5s ease-in-out infinite}
@keyframes wgl{0%,100%{opacity:.55}30%{opacity:.85}55%{opacity:.6}75%{opacity:.95}}
.lg{width:120px;height:120px;margin:-60px 0 0 -60px;border-radius:50%;mix-blend-mode:screen;
  background:radial-gradient(circle,rgba(255,220,140,.75),rgba(255,170,70,.25) 40%,transparent 70%);animation:flk 2.3s steps(1) infinite}
@keyframes flk{0%{opacity:.9}11%{opacity:.7}19%{opacity:1}33%{opacity:.8}47%{opacity:.95}61%{opacity:.72}74%{opacity:1}88%{opacity:.82}}
.moonglow{left:459px;top:213px;width:360px;height:360px;margin:-180px 0 0 -180px;border-radius:50%;mix-blend-mode:screen;
  background:radial-gradient(circle,rgba(220,230,255,.35),transparent 65%);animation:wgl 9s ease-in-out infinite}
.smoke{left:1152px;top:236px;width:0;height:0}
.smoke i{position:absolute;left:-30px;top:-30px;width:60px;height:60px;border-radius:50%;background:rgba(215,222,235,.45);filter:blur(12px);
  animation:smk 13s linear infinite}
@keyframes smk{0%{transform:translate(0,0) scale(.5);opacity:0}10%{opacity:.8}100%{transform:translate(170px,-260px) scale(2.6);opacity:0}}
#snowc{position:absolute;inset:0;width:1920px;height:1080px}
/* while nobody is using the remote: just the scene, the welcome and the weather */
.menu,.view,.hint,.wake{transition:opacity .8s,transform .8s}
.wake{position:absolute;left:90px;bottom:60px;font-size:24px;font-weight:600;color:var(--cr);display:flex;gap:14px;align-items:center;
  padding:14px 22px;border-radius:999px;background:rgba(18,40,28,.55);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
  opacity:0;transform:translateY(20px);pointer-events:none}
.idle .menu,.idle .view,.idle .hint{opacity:0;transform:translateY(30px);pointer-events:none}
.idle .wake{opacity:1;transform:none;animation:breathe 4s ease-in-out infinite 1s}
@keyframes breathe{50%{opacity:.7}}
.idle .snowman,.idle .rainkid{left:90px}
.bg-paint .bal{bottom:-230px;animation-name:floatT}
@keyframes floatT{0%{transform:translate(0,0)}50%{transform:translate(40px,-650px)}100%{transform:translate(-10px,-1340px)}}
</style>
'''
s = s.replace('</main>', CSS + '</main>', 1)
s = s.replace('<span>Occasion:</span>',
              '<span>Background:</span><button data-bg="paint" aria-pressed="true">Painted cabin</button><button data-bg="drawn">Drawn mountains</button>'
              '<span>Occasion:</span>', 1)

JS = r'''
/* ===== painted scene: snow at three depths on a canvas ===== */
var bg='paint',idle=true,idleTimer=0;
const sc=document.getElementById('snowc'),sx=sc.getContext('2d');let flakes=[],snowOn=false,wind=0,wt=0;
for(let i=0;i<320;i++){const d=i<200?0:i<290?1:2;flakes.push({x:Math.random()*1920,y:Math.random()*1080,d,
 r:[1.4,2.6,5.5][d]*rnd(.7,1.3),v:[.6,1.3,2.6][d]*rnd(.8,1.2),ph:Math.random()*6.28})}
const snowTick=()=>{if(!snowOn)return;wt+=.004;wind=Math.sin(wt)*.6+Math.sin(wt*2.7)*.25;sx.clearRect(0,0,1920,1080);
 for(const f of flakes){f.y+=f.v;f.ph+=.015;f.x+=wind*(f.d+1)*.6+Math.sin(f.ph)*.35*(f.d+1);
  if(f.y>1090){f.y=-10;f.x=Math.random()*1920}if(f.x>1930)f.x=-10;if(f.x<-10)f.x=1930;
  if(f.d<2){sx.fillStyle=f.d?'rgba(255,255,255,.85)':'rgba(235,242,255,.6)';sx.beginPath();sx.arc(f.x,f.y,f.r,0,7);sx.fill()}
  else{const g=sx.createRadialGradient(f.x,f.y,0,f.x,f.y,f.r*1.6);g.addColorStop(0,'rgba(255,255,255,.75)');g.addColorStop(1,'rgba(255,255,255,0)');
   sx.fillStyle=g;sx.beginPath();sx.arc(f.x,f.y,f.r*1.6,0,7);sx.fill()}}
 requestAnimationFrame(snowTick)};
const setBg=b=>{bg=b;const on=b==='paint';tv.classList.toggle('bg-paint',on);
 if(on&&!snowOn){snowOn=true;requestAnimationFrame(snowTick)}if(!on){snowOn=false;setIdle(false)}else setIdle(true);
 document.querySelectorAll('.picker [data-bg]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.bg===b))};
const setIdle=v=>{idle=v&&bg==='paint';tv.classList.toggle('idle',idle);clearTimeout(idleTimer);
 if(!idle&&bg==='paint')idleTimer=setTimeout(()=>setIdle(true),90000)};
document.querySelectorAll('.picker [data-bg]').forEach(x=>x.onclick=()=>setBg(x.dataset.bg));
frame.addEventListener('keydown',e=>{if(bg!=='paint')return;if(idle){setIdle(false);e.preventDefault();e.stopImmediatePropagation()}else setIdle(false)},true);
tv.addEventListener('click',()=>{if(idle)setIdle(false);else if(bg==='paint')setIdle(false)});
'''
# keep bg-paint / idle classes when the weather code rewrites the class list
s = s.replace("+(tv.dataset.occ?' o-'+tv.dataset.occ:'')", "+(tv.dataset.occ?' o-'+tv.dataset.occ:'')+(typeof bg!=='undefined'&&bg==='paint'?' bg-paint':'')+(typeof idle!=='undefined'&&idle?' idle':'')", 1)
assert "' bg-paint'" in s
s = s.replace("setCab('windy');applyOcc();setWx();", JS + "setCab('windy');applyOcc();setBg('paint');setWx();", 1)
assert "setBg('paint')" in s
s = s.replace("Pick a cabin to see today's guests, try each occasion, and each kind of weather and nighttime.",
              "The painted cabin shows on its own until someone presses a remote button: click the TV (or press a key) to bring up the menu; "
              "after 90 seconds without a button it goes back to the scene. Pick a cabin, a background, an occasion, the weather and nighttime.")
open(p, "w").write(s)
print("ok", len(s))
