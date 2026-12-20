"""Add the 'This week in Blue Ridge' menu item + page to the base TV design (zero-max.html).
The page reads tv/events.json from the site (refreshed weekly) and falls back to the copy baked in here."""
import json, re
exec(open("/home/claude/scripts/tv_food_outside.py").read().split("food=[")[0])  # qrsvg()
base = "/home/claude/tvdemo/zero-max.before-week.html"
s = open(base).read()
ev = json.load(open("/home/claude/brookwood-welcome/tv/events.json"))
I = lambda d: (f'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
               f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>')
CAL = '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M12 13.2l.9 1.8 2 .3-1.4 1.4.3 2-1.8-1-1.8 1 .3-2-1.4-1.4 2-.3z"/>'
btn = f'<button data-p="w">{I(CAL)}This week</button>'
s = s.replace('<button data-p="3">', btn + '\n    <button data-p="3">', 1)
pane = ('<div class="pane week"><h2>This week in Blue Ridge</h2><div class="wk"><div id="week"></div>'
        f'<div class="wkq">{qrsvg(ev["calendar_url"])}<span>Full events calendar</span></div></div></div>\n    ')
anchor = '<div class="pane">\n      <h2 class="vh">Book ahead</h2>'
assert anchor in s
s = s.replace(anchor, pane + anchor, 1)
CSS = r'''<style>
/* ===== This week in Blue Ridge ===== */
.menu button{padding:6px 22px;font-size:27px}
.menu{gap:3px}
.wk{display:flex;gap:34px;align-items:flex-start}
#week{flex:1;min-width:0;display:grid;grid-template-columns:1fr 1fr;gap:6px 28px}
.ev{display:flex;gap:14px;align-items:center;padding:7px 0;border-bottom:1px solid rgba(246,240,226,.16);min-width:0}
.ev>div:last-child{min-width:0}
.ev .ic{flex:none;width:48px;height:48px;border-radius:14px;display:grid;place-items:center;background:rgba(242,196,100,.16);color:var(--gold)}
.ev .ic svg{width:28px;height:28px}
.ev b{display:block;font:700 22px/1.2 Inter,sans-serif;color:var(--cr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ev span{display:block;font:500 16px/1.3 Inter,sans-serif;color:rgba(246,240,226,.78);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ev .dt{display:inline-block;font:800 13px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#1f3d2b;background:var(--gold);
  border-radius:999px;padding:2px 10px;margin-bottom:4px}
.wkq{flex:none;width:150px;text-align:center;font:600 17px/1.3 Inter,sans-serif;color:rgba(246,240,226,.8)}
.wkq svg{width:150px;height:150px;background:#f6f0e2;border-radius:14px;padding:9px;box-sizing:border-box;display:block;margin-bottom:8px}
</style>
'''
s = s.replace('</main>', CSS + '</main>', 1)
ICONS = {
 'train': '<rect x="5" y="3" width="14" height="13" rx="3"/><path d="M5 10h14M9 20l-2 2M15 20l2 2M8 16l-1 4h10l-1-4"/><circle cx="9" cy="13" r=".6"/><circle cx="15" cy="13" r=".6"/>',
 'theater': '<path d="M4 4h16v6a8 8 0 0 1-16 0z"/><path d="M8 9h.01M16 9h.01M9 13q3 2 6 0"/>',
 'gift': '<rect x="3" y="9" width="18" height="12" rx="1"/><path d="M3 13h18M12 9v12M12 9c-1.5-4-6-4-5 0M12 9c1.5-4 6-4 5 0"/>',
 'lights': '<path d="M2 5q10 6 20 0"/><path d="M6 7.5v2M12 9v2M18 7.5v2"/><circle cx="6" cy="12" r="2"/><circle cx="12" cy="13.5" r="2"/><circle cx="18" cy="12" r="2"/>',
 'skate': '<path d="M6 3v10h11a3 3 0 0 1 3 3v1H4V3z"/><path d="M3 21h18M7 17v4M17 17v4"/>',
 'music': '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
 'party': '<path d="M4 20l5-14 9 9z"/><path d="M14 4l1-2M18 7l2-1M17 3l3 3M10 10l4 4"/>',
 'plunge': '<path d="M2 18c2-1.5 4-1.5 6 0s4 1.5 6 0 4-1.5 6 0M2 14c2-1.5 4-1.5 6 0s4 1.5 6 0 4-1.5 6 0"/><circle cx="12" cy="5" r="2"/><path d="M12 7v4M9 9l3-1 3 1"/>',
}
JS = r'''
/* ===== This week in Blue Ridge: events for the next 7 days ===== */
const EV_ICON=__ICONS__;
let EVENTS=__EVENTS__;
const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],DOW=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
const d0=x=>{const [y,m,d]=x.split('-').map(Number);return new Date(y,m-1,d)};
const fmt=d=>DOW[d.getDay()]+', '+MON[d.getMonth()]+' '+d.getDate();
const renderWeek=()=>{const t=new Date();t.setHours(0,0,0,0);const wEnd=new Date(t);wEnd.setDate(t.getDate()+7);
 const list=EVENTS.items.filter(e=>d0(e.end)>=t&&d0(e.start)<wEnd).map(e=>{let s=d0(e.start)<t?new Date(t):d0(e.start);
  if(e.days){for(let k=0;k<8&&!e.days.includes(s.getDay());k++)s.setDate(s.getDate()+1)}
  const end=d0(e.end),one=+d0(e.start)===+end;
  let label=+s===+t?(one||+end===+t?'Today':'Now · till '+MON[end.getMonth()]+' '+end.getDate()):fmt(s);
  if(e.days)label=+s===+t?'Today':fmt(s);
  if(!one&&!e.days&&+s>+t)label=fmt(s)+' – '+MON[end.getMonth()]+' '+end.getDate();
  if(!one&&!e.days&&+s===+t&&+end-+t>30*864e5)label='Every day';
  return {e,s,label}}).sort((a,b)=>a.s-b.s||(+d0(a.e.end))-(+d0(b.e.end))).slice(0,6);
 document.getElementById('week').innerHTML=list.length?list.map(({e,label})=>'<div class="ev"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'+(EV_ICON[e.icon]||EV_ICON.party)+'</svg></div><div><i class="dt">'+label+'</i><b>'+e.title+'</b><span>'+e.when+' · '+e.where+'</span></div></div>').join(''):'<div class="ev"><div><b>A quiet week in the mountains</b><span>Scan the code for the full calendar</span></div></div>'};
renderWeek();
fetch('https://silvac02-ui.github.io/brookwood-welcome/tv/events.json?t='+Date.now()).then(r=>r.ok?r.json():null).then(j=>{if(j&&j.items){EVENTS=j;renderWeek()}}).catch(()=>{});
setInterval(renderWeek,3600e3);
'''.replace('__ICONS__', json.dumps(ICONS)).replace('__EVENTS__', json.dumps(ev))
s = s.replace("/* Early check-in / late checkout only shows", JS + "/* Early check-in / late checkout only shows", 1)

# ---------- 3-day forecast under today's weather (matches the e-paper signs) ----------
s = s.replace('<small id="wxw">Blue Ridge, today</small></div>\n  </section>',
              '<small id="wxw">Blue Ridge, today</small></div>\n    <div id="wx3" aria-label="Next 3 days"></div>\n  </section>', 1)
assert 'id="wx3"' in s
WXCSS = r"""<style>
/* ===== next 3 days, under today's weather ===== */
.wx{flex-wrap:wrap;row-gap:10px}
.wx>svg{flex:none}.wx>div:not(#wx3){flex:1;min-width:0}
#wx3{flex-basis:100%;border-top:1px solid rgba(246,240,226,.22);padding-top:8px}
#wx3 .d{display:grid;grid-template-columns:70px 52px 1fr auto;align-items:center;gap:10px;font:600 23px Inter,sans-serif;padding:3px 0}
#wx3 .d svg{width:52px;height:42px}
#wx3 .d .lo{opacity:.65;font-weight:500}
#wx3 .d .pp{font-size:19px;color:#9cc3dc;font-weight:700;min-width:58px;text-align:right}
#wx3 .d .pp.sn{color:#e8f1fa}
</style>
"""
s = s.replace('</main>', WXCSS + '</main>', 1)
WXJS = r"""
/* ===== next 3 days (Open-Meteo, same source as the e-paper signs; sample days if it can't be reached) ===== */
const WX_URL='https://api.open-meteo.com/v1/forecast?latitude=34.9125&longitude=-84.3388&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,snowfall_sum&temperature_unit=fahrenheit&timezone=America%2FNew_York&forecast_days=4';
const wkind=(c,sn)=>(c>=71&&c<=77)||c===85||c===86||sn>0?'snow':c<=1?'clear':c<=48?'cloudy':'rain';
const DD=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
let NEXT3=(()=>{const t=new Date(),S=[['cloudy',47,29,10],['clear',51,30,0],['rain',49,38,60]];
 return S.map((x,i)=>{const d=new Date(t);d.setDate(t.getDate()+i+1);return {day:DD[d.getDay()],k:x[0],hi:x[1],lo:x[2],p:x[3]}})})();
const renderNext3=()=>{document.getElementById('wx3').innerHTML=NEXT3.map(d=>'<div class="d"><span>'+d.day+'</span><svg viewBox="0 0 110 90">'+W[d.k][2]+'</svg><span>'+d.hi+'° <span class="lo">/ '+d.lo+'°</span></span><span class="pp'+(d.k==='snow'?' sn':'')+'">'+(d.k==='snow'?'❄ ':'💧 ')+d.p+'%</span></div>').join('')};
renderNext3();
fetch(WX_URL).then(r=>r.ok?r.json():null).then(j=>{const d=j&&j.daily;if(!d||!d.time||d.time.length<4)return;
 NEXT3=[1,2,3].map(i=>{const [y,m,dd]=d.time[i].split('-').map(Number);return {day:DD[new Date(y,m-1,dd).getDay()],k:wkind(d.weather_code[i],(d.snowfall_sum||[])[i]||0),
  hi:Math.round(d.temperature_2m_max[i]),lo:Math.round(d.temperature_2m_min[i]),p:(d.precipitation_probability_max||[])[i]||0}});renderNext3()}).catch(()=>{});
"""
s = s.replace("/* Early check-in / late checkout only shows", WXJS + "/* Early check-in / late checkout only shows", 1)

# ---------- "Text us" QR on the Wi-Fi page: opens a text to the host, the number is never shown on the TV ----------
TXT = "SMSTO:+14077024088:Hi! We're staying at the cabin and could use a hand with: "
old = '<div class="it">10:00 AM<span>Check-out · cleaners arrive right at 10</span></div></div></div>'
assert old in s
s = s.replace(old, old[:-len('</div>')] + '<div class="txq">' + qrsvg(TXT) + '<b>Need anything?</b><span>Scan to text us</span></div></div>', 1)
s = s.replace('</main>', """<style>
.txq{margin-left:auto;width:190px;text-align:center;align-self:center}
.txq svg{width:190px;height:190px;background:#f6f0e2;border-radius:18px;padding:12px;box-sizing:border-box;display:block;margin-bottom:10px}
.txq b{display:block;font:800 26px Bitter,serif;color:var(--gold)}
.txq span{display:block;font:500 19px Inter,sans-serif;opacity:.85}
.wifi{width:100%}
</style>
</main>""", 1)

open("/home/claude/tvdemo/zero-max.html", "w").write(s)
print("ok")
