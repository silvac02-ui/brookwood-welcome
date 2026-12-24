"""Lighter graphics for the TV pages: Pi 5 (1 GB) living rooms and Pi Zero 2 W (512 MB) bedrooms, after Chromium ran out of memory (Dec 24, 2026).
Runs LAST. build_live.py calls these; or run this file to update tv/live/full.html and light.html in place.
Safe to run twice."""
import os, re

MARK = 'lighter graphics (Pi 5, 1 GB)'
CSS = '''<style>
/* ===== lighter graphics (Pi 5, 1 GB): same look, far less to draw. Must stay the last style block ===== */
.glass{background:rgba(18,40,28,.84);backdrop-filter:none;-webkit-backdrop-filter:none;box-shadow:none}
.wake{background:rgba(18,40,28,.88);backdrop-filter:none;-webkit-backdrop-filter:none}
/* the sky holds still: day or night comes from the real sunset */
.rays,.stars .shoot,.creek i{display:none}
.dusk,.night,.stars,.moon{animation:none;opacity:0}
.sun,.stars i{animation:none}
.sun{box-shadow:0 0 50px 16px rgba(246,195,92,.4)}
.stars i{box-shadow:none}
.layer,.clouds,.mist,.cloudi,.sh-arrow{animation:none;will-change:auto}
.mist{filter:none}
.creek .shine{animation:none;mix-blend-mode:normal;opacity:.55}
.fly{box-shadow:none}.fly:nth-child(n+6){display:none}
#leaves i:nth-child(n+6){display:none}
/* welcome text: plain solid color, on screen at once */
.hello,.name,.dates{animation:none;opacity:1}
.name{background:none;color:var(--cr);filter:none}
/* menu pages */
#menu button.sel{box-shadow:none}
.pane{filter:none;visibility:hidden;transition:none}.pane.on{visibility:visible}
/* string lights: steady, with every 8th bulb fading slowly */
.bulb{animation:none}
.bulb:nth-of-type(8n){animation:softbulb 6s ease-in-out infinite}
@keyframes softbulb{50%{opacity:.4}}
/* rain, snow, parties */
.rain i:nth-child(n+31),.snow i:nth-child(n+26){display:none}
.snow i:nth-child(5n){filter:none}
.bal:nth-of-type(n+8),#confetti i:nth-child(n+26){display:none}
@keyframes conf{0%{transform:translate(0,0) rotate(0)}100%{transform:translate(var(--dx),1160px) rotate(720deg)}}
.glowp{filter:none}
/* painted snowy cabin */
#scene .kb,.moonglow,.wg,.lg{animation:none}
.bl,.wg,.lg,.moonglow{mix-blend-mode:normal}
.bl{animation:none}
.smoke i{filter:none;background:radial-gradient(circle,rgba(215,222,235,.4),rgba(215,222,235,0) 70%)}
.idle .wake{animation:none}
</style>
'''
JS = [
    # half-size canvases: a quarter of the memory
    ('<canvas id="fw" width="1920" height="1080">', '<canvas id="fw" width="960" height="540">'),
    ("fx=fw.getContext('2d');", "fx=fw.getContext('2d');fx.scale(.5,.5);"),
    ("sx=sc.getContext('2d');", "sx=sc.getContext('2d');sx.scale(.5,.5);"),
    # fewer firework sparks and snowflakes
    ('n=80+(Math.random()*50|0)', 'n=36+(Math.random()*20|0)'),
    ('for(let i=0;i<320;i++){const d=i<200?0:i<290?1:2;', 'for(let i=0;i<120;i++){const d=i<80?0:i<112?1:2;'),
]

def lighter(s):
    if MARK in s:
        return s
    for a, b in JS:
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    s, n = re.subn(r'(<canvas id="snowc" )width="1920" height="1080"', r'\1width="960" height="540"', s)
    assert n == 1, 'snow canvas'
    assert s.count('</main>') == 1
    return s.replace('</main>', CSS + '</main>')

# ===== bedrooms: Pi Zero 2 W (512 MB) =====
MARK_Z = 'lighter graphics (Pi Zero 2 W, 512 MB)'
CSS_Z = '''<style>
/* ===== lighter graphics (Pi Zero 2 W, 512 MB). Must stay the last style block ===== */
.glass{background:rgba(24,48,35,.86)}
/* the sky holds still: day or night comes from the real sunset */
.dusk,.night,.stars,.moon{animation:none;opacity:0}
.dusk{display:none}
.sun,.stars i,.layer,.clouds,.cloudi,.sh-arrow{animation:none;will-change:auto}
.fly{display:none}
.hello,.name,.dates{animation:none;opacity:1}
.pane{visibility:hidden;transition:none}.pane.on{visibility:visible}
.menu button{transition:none}
.bulb{animation:none}
.bulb:nth-of-type(12n){animation:twk 6s ease-in-out infinite}
.rain i:nth-child(n+19),.snow i:nth-child(n+17){display:none}
.bal:nth-of-type(n+5),#confetti i:nth-child(n+11),.fb:nth-child(n+3),.rise:nth-child(n+7),.fall:nth-child(n+7){display:none}
.bunch .tb,.egg,.flag .st{animation:none}
.flw{animation:grow 2.4s ease-out both}
.glowp{filter:none}
/* Brookwood hides the Windy-only lines; the check-out line stays inside its panel */
.c-brook [data-cabin=windy]{display:none!important}
.coh2{font-size:46px}
</style>
'''

def lighter_bedroom(s):
    if MARK_Z in s:
        return s
    def once(a, b):
        nonlocal s
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    # liveOcc lives inside the page's own block; the guest script after it needs it (without this: no holiday, sample dates)
    once("getMonth()===11?'xmas':'none')};\n", "getMonth()===11?'xmas':'none')};\nwindow.liveOcc=liveOcc;\n")
    # New Year's / July 4 / Halloween force night only in the demo; the real TV follows the real sunset
    once("if(o==='ny'||o==='july4'||o==='halloween'){night=true;setWx()}", "if(!window.LIVE&&(o==='ny'||o==='july4'||o==='halloween')){night=true;setWx()}")
    once("let o=liveOcc();if(o==='anniversary')o='valentine';", "let o=window.liveOcc();const anniv=o==='anniversary';if(anniv)o='valentine';")
    once(" const d=q('#gdates');if(d&&L.dates)", " if(anniv){q('#hello').textContent='Happy Anniversary,';q('#gdates').textContent='x \\u00b7 here\\u2019s to many more'}\n const d=q('#gdates');if(d&&L.dates)")
    assert s.count('</main>') == 1
    return s.replace('</main>', CSS_Z + '</main>')

if __name__ == '__main__':
    live = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live')
    for name, fn in (('full.html', lighter), ('light.html', lighter_bedroom)):
        p = os.path.join(live, name)
        s = open(p, encoding='utf-8', newline='').read()
        open(p, 'w', encoding='utf-8', newline='').write(fn(s))
    print('ok')
