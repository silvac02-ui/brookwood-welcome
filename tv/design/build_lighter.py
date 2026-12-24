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

# ===== offer and contact changes, Dec 24, 2026 =====
# "Need anything?" QR: texts the local contact (the check-out page's "Come back soon!" QR still texts Christian)
HELP_QR = '<svg class="rq" viewBox="0 0 41 41" shape-rendering="crispEdges" role="img" aria-label="Text message QR code"><rect width="41" height="41" fill="#f6f0e2"/><path d="M2 2h7v1h-7zM12 2h4v1h-4zM17 2h5v1h-5zM23 2h1v1h-1zM25 2h1v1h-1zM30 2h1v1h-1zM32 2h7v1h-7zM2 3h1v1h-1zM8 3h1v1h-1zM11 3h2v1h-2zM15 3h4v1h-4zM20 3h1v1h-1zM23 3h2v1h-2zM26 3h2v1h-2zM29 3h1v1h-1zM32 3h1v1h-1zM38 3h1v1h-1zM2 4h1v1h-1zM4 4h3v1h-3zM8 4h1v1h-1zM10 4h2v1h-2zM13 4h1v1h-1zM16 4h3v1h-3zM21 4h1v1h-1zM23 4h2v1h-2zM26 4h1v1h-1zM29 4h2v1h-2zM32 4h1v1h-1zM34 4h3v1h-3zM38 4h1v1h-1zM2 5h1v1h-1zM4 5h3v1h-3zM8 5h1v1h-1zM10 5h1v1h-1zM12 5h3v1h-3zM16 5h2v1h-2zM19 5h1v1h-1zM21 5h1v1h-1zM25 5h3v1h-3zM30 5h1v1h-1zM32 5h1v1h-1zM34 5h3v1h-3zM38 5h1v1h-1zM2 6h1v1h-1zM4 6h3v1h-3zM8 6h1v1h-1zM10 6h2v1h-2zM14 6h1v1h-1zM16 6h2v1h-2zM20 6h4v1h-4zM25 6h1v1h-1zM28 6h1v1h-1zM32 6h1v1h-1zM34 6h3v1h-3zM38 6h1v1h-1zM2 7h1v1h-1zM8 7h1v1h-1zM10 7h4v1h-4zM20 7h1v1h-1zM22 7h2v1h-2zM28 7h3v1h-3zM32 7h1v1h-1zM38 7h1v1h-1zM2 8h7v1h-7zM10 8h1v1h-1zM12 8h1v1h-1zM14 8h1v1h-1zM16 8h1v1h-1zM18 8h1v1h-1zM20 8h1v1h-1zM22 8h1v1h-1zM24 8h1v1h-1zM26 8h1v1h-1zM28 8h1v1h-1zM30 8h1v1h-1zM32 8h7v1h-7zM10 9h6v1h-6zM18 9h1v1h-1zM20 9h1v1h-1zM23 9h3v1h-3zM30 9h1v1h-1zM2 10h1v1h-1zM4 10h5v1h-5zM11 10h2v1h-2zM15 10h1v1h-1zM18 10h1v1h-1zM20 10h3v1h-3zM24 10h1v1h-1zM26 10h2v1h-2zM29 10h1v1h-1zM32 10h5v1h-5zM3 11h3v1h-3zM7 11h1v1h-1zM13 11h2v1h-2zM16 11h2v1h-2zM19 11h3v1h-3zM23 11h1v1h-1zM25 11h1v1h-1zM27 11h1v1h-1zM30 11h1v1h-1zM33 11h1v1h-1zM35 11h1v1h-1zM37 11h2v1h-2zM3 12h1v1h-1zM5 12h2v1h-2zM8 12h4v1h-4zM13 12h3v1h-3zM17 12h3v1h-3zM24 12h1v1h-1zM26 12h1v1h-1zM29 12h5v1h-5zM36 12h3v1h-3zM3 13h2v1h-2zM6 13h2v1h-2zM9 13h2v1h-2zM12 13h1v1h-1zM14 13h1v1h-1zM17 13h1v1h-1zM20 13h1v1h-1zM23 13h2v1h-2zM26 13h1v1h-1zM29 13h3v1h-3zM37 13h2v1h-2zM4 14h2v1h-2zM8 14h1v1h-1zM10 14h1v1h-1zM13 14h2v1h-2zM17 14h1v1h-1zM19 14h1v1h-1zM21 14h2v1h-2zM24 14h1v1h-1zM27 14h1v1h-1zM29 14h2v1h-2zM32 14h6v1h-6zM2 15h6v1h-6zM9 15h1v1h-1zM12 15h1v1h-1zM15 15h2v1h-2zM18 15h1v1h-1zM20 15h3v1h-3zM24 15h1v1h-1zM28 15h1v1h-1zM31 15h1v1h-1zM35 15h1v1h-1zM2 16h1v1h-1zM4 16h1v1h-1zM8 16h2v1h-2zM14 16h1v1h-1zM17 16h1v1h-1zM20 16h1v1h-1zM22 16h1v1h-1zM24 16h1v1h-1zM26 16h1v1h-1zM29 16h3v1h-3zM33 16h1v1h-1zM36 16h3v1h-3zM2 17h1v1h-1zM4 17h1v1h-1zM6 17h1v1h-1zM9 17h6v1h-6zM17 17h2v1h-2zM20 17h1v1h-1zM23 17h1v1h-1zM26 17h1v1h-1zM29 17h2v1h-2zM38 17h1v1h-1zM3 18h1v1h-1zM7 18h2v1h-2zM12 18h3v1h-3zM17 18h1v1h-1zM20 18h1v1h-1zM24 18h1v1h-1zM26 18h7v1h-7zM34 18h1v1h-1zM38 18h1v1h-1zM3 19h3v1h-3zM7 19h1v1h-1zM9 19h4v1h-4zM15 19h1v1h-1zM17 19h2v1h-2zM20 19h4v1h-4zM25 19h2v1h-2zM28 19h1v1h-1zM30 19h1v1h-1zM33 19h1v1h-1zM35 19h1v1h-1zM38 19h1v1h-1zM2 20h1v1h-1zM5 20h1v1h-1zM8 20h1v1h-1zM11 20h1v1h-1zM15 20h2v1h-2zM19 20h1v1h-1zM27 20h4v1h-4zM32 20h1v1h-1zM37 20h2v1h-2zM2 21h3v1h-3zM7 21h1v1h-1zM12 21h2v1h-2zM15 21h1v1h-1zM18 21h1v1h-1zM22 21h2v1h-2zM26 21h1v1h-1zM28 21h1v1h-1zM30 21h1v1h-1zM32 21h1v1h-1zM37 21h1v1h-1zM2 22h1v1h-1zM4 22h1v1h-1zM6 22h1v1h-1zM8 22h6v1h-6zM16 22h1v1h-1zM18 22h3v1h-3zM24 22h1v1h-1zM26 22h2v1h-2zM30 22h1v1h-1zM32 22h5v1h-5zM38 22h1v1h-1zM5 23h2v1h-2zM9 23h1v1h-1zM12 23h3v1h-3zM18 23h6v1h-6zM25 23h2v1h-2zM28 23h1v1h-1zM31 23h1v1h-1zM6 24h1v1h-1zM8 24h2v1h-2zM12 24h2v1h-2zM15 24h1v1h-1zM17 24h1v1h-1zM19 24h1v1h-1zM23 24h2v1h-2zM28 24h8v1h-8zM38 24h1v1h-1zM3 25h1v1h-1zM6 25h1v1h-1zM9 25h1v1h-1zM11 25h2v1h-2zM15 25h3v1h-3zM19 25h2v1h-2zM22 25h2v1h-2zM26 25h1v1h-1zM28 25h3v1h-3zM32 25h1v1h-1zM34 25h1v1h-1zM37 25h2v1h-2zM3 26h2v1h-2zM6 26h1v1h-1zM8 26h1v1h-1zM11 26h1v1h-1zM13 26h1v1h-1zM17 26h2v1h-2zM22 26h1v1h-1zM26 26h4v1h-4zM32 26h1v1h-1zM34 26h2v1h-2zM37 26h2v1h-2zM2 27h2v1h-2zM6 27h1v1h-1zM14 27h4v1h-4zM20 27h4v1h-4zM25 27h1v1h-1zM27 27h2v1h-2zM30 27h1v1h-1zM35 27h1v1h-1zM37 27h2v1h-2zM2 28h1v1h-1zM6 28h4v1h-4zM11 28h1v1h-1zM13 28h1v1h-1zM15 28h1v1h-1zM17 28h2v1h-2zM20 28h1v1h-1zM22 28h3v1h-3zM26 28h2v1h-2zM29 28h4v1h-4zM34 28h5v1h-5zM2 29h1v1h-1zM6 29h1v1h-1zM10 29h1v1h-1zM12 29h3v1h-3zM17 29h1v1h-1zM20 29h1v1h-1zM23 29h2v1h-2zM26 29h1v1h-1zM33 29h2v1h-2zM37 29h2v1h-2zM2 30h1v1h-1zM4 30h5v1h-5zM10 30h1v1h-1zM12 30h1v1h-1zM14 30h1v1h-1zM16 30h2v1h-2zM19 30h1v1h-1zM21 30h2v1h-2zM26 30h1v1h-1zM28 30h10v1h-10zM10 31h1v1h-1zM12 31h2v1h-2zM16 31h1v1h-1zM20 31h4v1h-4zM25 31h2v1h-2zM30 31h1v1h-1zM34 31h1v1h-1zM36 31h1v1h-1zM2 32h7v1h-7zM11 32h1v1h-1zM13 32h1v1h-1zM17 32h1v1h-1zM20 32h1v1h-1zM22 32h2v1h-2zM27 32h1v1h-1zM30 32h1v1h-1zM32 32h1v1h-1zM34 32h1v1h-1zM36 32h3v1h-3zM2 33h1v1h-1zM8 33h1v1h-1zM10 33h1v1h-1zM12 33h3v1h-3zM16 33h3v1h-3zM21 33h1v1h-1zM23 33h1v1h-1zM26 33h1v1h-1zM28 33h3v1h-3zM34 33h2v1h-2zM38 33h1v1h-1zM2 34h1v1h-1zM4 34h3v1h-3zM8 34h1v1h-1zM10 34h1v1h-1zM17 34h1v1h-1zM20 34h1v1h-1zM24 34h11v1h-11zM36 34h1v1h-1zM2 35h1v1h-1zM4 35h3v1h-3zM8 35h1v1h-1zM10 35h3v1h-3zM14 35h2v1h-2zM17 35h2v1h-2zM21 35h7v1h-7zM29 35h1v1h-1zM32 35h1v1h-1zM34 35h3v1h-3zM38 35h1v1h-1zM2 36h1v1h-1zM4 36h3v1h-3zM8 36h1v1h-1zM10 36h2v1h-2zM13 36h1v1h-1zM15 36h2v1h-2zM20 36h1v1h-1zM22 36h2v1h-2zM31 36h1v1h-1zM37 36h2v1h-2zM2 37h1v1h-1zM8 37h1v1h-1zM12 37h1v1h-1zM15 37h1v1h-1zM18 37h1v1h-1zM21 37h3v1h-3zM29 37h2v1h-2zM32 37h1v1h-1zM34 37h1v1h-1zM38 37h1v1h-1zM2 38h7v1h-7zM10 38h1v1h-1zM12 38h1v1h-1zM14 38h3v1h-3zM18 38h2v1h-2zM22 38h1v1h-1zM24 38h1v1h-1zM26 38h3v1h-3zM32 38h1v1h-1zM34 38h5v1h-5z" fill="#1f3d2b"/></svg>'

def updates(s):
    s = re.sub(r'\$20(?!\d)', '$10', s)          # Share & get $10 (was $20)
    end = s.index('<b>Need anything?</b><span>Scan to text us')
    start = s.rindex('<svg', 0, end)
    return s[:start] + HELP_QR + s[end:]

if __name__ == '__main__':
    live = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live')
    for name, fn in (('full.html', lighter), ('light.html', lighter_bedroom)):
        p = os.path.join(live, name)
        s = open(p, encoding='utf-8', newline='').read()
        open(p, 'w', encoding='utf-8', newline='').write(updates(fn(s)))
    print('ok')
