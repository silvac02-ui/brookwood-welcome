"""Turn the two approved TV designs into the LIVE pages the Pis show full screen.
  tv/live/full.html   Pi 5 living rooms   (from pi5-max.html)
  tv/live/light.html  Pi Zero bedrooms    (from zero-fun.html)
Open as  .../tv/live/full.html?cabin=brookwood   or  ?cabin=windy
Before the page's own scripts run, a loader reads the cabin's guests.json and the live Blue Ridge weather
(synchronously, so everything starts with real data) into window.LIVE. The page reloads itself at 10:01 AM,
at sunrise and sunset, and every 2 hours, so guests, check-out mode, holidays, weather and night stay current."""
import re
from build_lighter import lighter, lighter_bedroom, updates, cabin_lists

LOADER = r'''<script>
/* ===== LIVE: real guest + weather before anything else runs ===== */
(function(){
 const P=new URLSearchParams(location.search),CAB=/^b/i.test(P.get('cabin')||'')?'brook':'windy';
 const BASE='https://silvac02-ui.github.io/brookwood-welcome/';
 const SITE={brook:{json:'guests.json',lat:34.864,lon:-84.324,brand:'The View at the Blue \u00b7 Brookwood'},
             windy:{json:'windy-welcome/guests.json',lat:34.9125,lon:-84.3388,brand:'Windy Valley \u00b7 Blue Ridge'}}[CAB];
 const get=u=>{try{const x=new XMLHttpRequest();x.open('GET',u,false);x.send();return x.status===200?JSON.parse(x.responseText):null}catch(e){return null}};
 const d0=s=>{const[y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d,10,0,0)};   // stays switch at 10:00 AM
 const now=new Date(),MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
 const L={cab:CAB,brand:SITE.brand,lat:SITE.lat,lon:SITE.lon};
 const gs=(get(BASE+SITE.json+'?t='+Date.now())||[]).sort((a,b)=>a.arrive<b.arrive?-1:1);
 const g=gs.find(x=>d0(x.depart)>now);
 if(g){const a=d0(g.arrive),b=d0(g.depart);
  L.name=g.name;L.depart=g.depart;
  L.dates=(a.getMonth()===b.getMonth()?MON[a.getMonth()]+' '+a.getDate()+' \u2013 '+b.getDate():MON[a.getMonth()]+' '+a.getDate()+' \u2013 '+MON[b.getMonth()]+' '+b.getDate())+', '+b.getFullYear();
  L.guestOcc=(g.occasion||'').toLowerCase();
  L.lateOk=!gs.some(x=>x.arrive===g.depart);          // nobody checks in on their check-out day
  L.earlyOk=!gs.some(x=>x.depart===g.arrive);         // nobody checked out on their arrival day
 }
 const w=get('https://api.open-meteo.com/v1/forecast?latitude='+SITE.lat+'&longitude='+SITE.lon+
  '&current=temperature_2m,weather_code,is_day,snowfall&daily=temperature_2m_min,sunrise,sunset&temperature_unit=fahrenheit&timezone=America%2FNew_York&forecast_days=2');
 if(w&&w.current){const c=w.current.weather_code,sn=w.current.snowfall||0;
  L.wx=(c>=71&&c<=77)||c===85||c===86||sn>0?'snow':c<=1?'clear':c<=48?'cloudy':'rain';
  L.night=!w.current.is_day;
  const DESC={0:'Clear',1:'Mostly clear',2:'Partly cloudy',3:'Cloudy',45:'Foggy',48:'Foggy',51:'Drizzle',53:'Drizzle',55:'Drizzle',61:'Light rain',63:'Rain',65:'Heavy rain',
   66:'Freezing rain',67:'Freezing rain',71:'Light snow',73:'Snow',75:'Heavy snow',77:'Snow',80:'Showers',81:'Showers',82:'Heavy showers',85:'Snow showers',86:'Snow showers',95:'Thunderstorms',96:'Thunderstorms',99:'Thunderstorms'};
  L.wxText=[Math.round(w.current.temperature_2m)+'\u00b0',(DESC[c]||'')+' \u00b7 low '+Math.round(w.daily.temperature_2m_min[0])+'\u00b0'];
  L.sun=[].concat(w.daily.sunrise,w.daily.sunset).map(s=>new Date(s)).filter(t=>t>now);
 }
 window.LIVE=L;
 /* reload: 10:01 AM (guest switch), sunrise/sunset (day/night), and at least every 2 hours */
 const t10=new Date(now);t10.setHours(10,1,0,0);if(t10<=now)t10.setDate(t10.getDate()+1);
 const next=[t10,new Date(+now+2*3600e3)].concat((L.sun||[]).map(t=>new Date(+t+60e3)));
 setTimeout(()=>location.reload(),Math.min.apply(null,next.map(t=>t-now)));
 document.documentElement.classList.add('live');
 /* the TV remote's keys arrive as keyboard keys: keep the screen focused */
 const focus=()=>{const f=document.getElementById('frame');if(f&&document.activeElement!==f)f.focus({preventScroll:true})};
 addEventListener('load',focus);setInterval(focus,3000);
})();
</script>
<style>
/* full screen on the TV: only the 1920x1080 screen, no demo header, buttons or notes */
html.live,html.live body{margin:0;background:#000;overflow:hidden;cursor:none}
html.live .top,html.live .picker,html.live .note{display:none!important}
html.live .stage{max-width:none;padding:0;margin:0}
html.live .frame{position:fixed;inset:0;width:100vw;height:100vh;aspect-ratio:auto;border-radius:0;box-shadow:none}
</style>
'''

def common(s):
    s = s.replace('<head>', '<head>\n' + LOADER, 1) if '<head>' in s else LOADER + s
    # live weather for the top of the weather card
    s = s.replace("let wx='cloudy',night=false;",
                  "let wx=(window.LIVE&&LIVE.wx)||'cloudy',night=!!(window.LIVE&&LIVE.night);", 1)
    assert "LIVE.wx)||'cloudy'" in s
    s = s.replace("const W={", "const W0={", 1)
    i = s.find("const W0={"); j = s.find("};", i) + 2
    s = s[:j] + "\nconst W=W0;if(window.LIVE&&LIVE.wxText&&W[LIVE.wx])W[LIVE.wx]=[LIVE.wxText[0],LIVE.wxText[1],W[LIVE.wx][2]];" + s[j:]
    # 3-day forecast for this cabin's spot
    s = s.replace("const WX_URL='https://api.open-meteo.com/v1/forecast?latitude=34.9125&longitude=-84.3388",
                  "const WX_URL='https://api.open-meteo.com/v1/forecast?latitude='+(window.LIVE?LIVE.lat:34.9125)+'&longitude='+(window.LIVE?LIVE.lon:-84.3388)+'", 1)
    assert "LIVE.lat:34.9125" in s
    # check-out mode from the real check-out date
    s = s.replace("const CO_DEMO=/[?&]checkout=1/.test(location.search);",
                  "const CO_DEMO=/[?&]checkout=1/.test(location.search)||!!(window.LIVE&&LIVE.depart);", 1)
    s = s.replace("const coDepart=(()=>{const d=new Date();",
                  "const coDepart=window.LIVE&&LIVE.depart?(()=>{const[y,m,d]=LIVE.depart.split('-').map(Number);return new Date(y,m-1,d,10,0,0)})():(()=>{const d=new Date();", 1)
    assert "LIVE.depart.split" in s
    # early check-in / late checkout offers only when the cabin is free
    s = re.sub(r"const SAME_DAY_CHECKOUT=false, SAME_DAY_CHECKIN=true;[^\n]*",
               "const SAME_DAY_CHECKOUT=window.LIVE?LIVE.earlyOk===false:false, SAME_DAY_CHECKIN=window.LIVE?LIVE.lateOk===false:true;", s, count=1)
    return s

OCC_JS = r'''
/* the occasion: the guest's own (birthday, anniversary) first, then the holiday, else a plain welcome */
const liveOcc=()=>{const L=window.LIVE||{},o=L.guestOcc||'';const h=window.holidayFor?holidayFor(new Date()):null;
 if(/birth/.test(o))return 'birthday';if(/anniv/.test(o))return 'anniversary';return h||(/holiday|christmas|xmas/.test(o)&&new Date().getMonth()===11?'xmas':'none')};
'''

def full(s):
    s = common(s)
    # guest + occasion straight from LIVE; the page starts on the right cabin
    s = s.replace("setCab('windy');applyOcc();setWx();",
                  OCC_JS + "if(window.LIVE){const L=LIVE,o=liveOcc();OCC_TEXT.none=['Welcome,','make yourselves at home'];"
                  "OCC_TEXT.anniversary=['Happy Anniversary,','here\u2019s to many more'];"
                  "GUESTS[L.cab]=Object.assign({},GUESTS[L.cab],{brand:L.brand,name:(L.name||'friends')+'!',dates:(L.dates||'')+' \u00b7 make yourselves at home',occ:o==='anniversary'?'valentine':o});"
                  "if(o==='anniversary')OCC_TEXT.valentine=OCC_TEXT.anniversary;occOverride=null;setCab(L.cab)}else{setCab('windy')}applyOcc();setWx();", 1)
    assert 'liveOcc()' in s
    return updates(lighter(s))      # 1 GB Pi 5: keep the graphics light

def light(s):
    s = common(s)
    s = s.replace("let occ='none';", "let occ='none';" + OCC_JS, 1)
    # after the page has set itself up, put in the real guest and occasion
    s = s.replace('</body>', r'''<script>
if(window.LIVE){const L=LIVE;const q=x=>document.querySelector(x);
 if(q('.brand'))q('.brand').textContent=L.brand;if(q('.name'))q('.name').textContent=(L.name||'friends')+'!';
 const sel=q('#occsel');let o=liveOcc();if(o==='anniversary')o='valentine';
 if(sel){sel.value=o;sel.dispatchEvent(new Event('change'))}
 const d=q('#gdates');if(d&&L.dates)d.textContent=L.dates+' \u00b7 '+(d.textContent.split(' \u00b7 ')[1]||'make yourselves at home');
 document.querySelector('.tv').classList.add(L.cab==='brook'?'c-brook':'c-windy')}
</script>
</body>''', 1)
    return updates(lighter_bedroom(s))

if __name__ == '__main__':
    import os
    out = '/home/claude/brookwood-welcome/tv/live'
    os.makedirs(out, exist_ok=True)
    f = full(open('/home/claude/tvdemo/pi5-max.html').read())
    open(f'{out}/full.html', 'w').write(f)
    open(f'{out}/light.html', 'w').write(cabin_lists(light(open('/home/claude/tvdemo/zero-fun.html').read()), f))
    print('ok')
