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
/* Dec 25, 2026: the Zeros now run Cog (WPE WebKit), which has room for the moving details again (41 C, 142 MB free):
   lights twinkle, Santa's sleigh flies, clouds drift, stars twinkle. Still off: the sky's day/night fade and the parallax
   layers; fewer raindrops / snowflakes / balloons / confetti than the living room. */
.glass{background:rgba(24,48,35,.86)}
.dusk,.night{animation:none}
.dusk{display:none}
.layer,.sh-arrow{animation:none;will-change:auto}
.hello,.name,.dates{animation:none;opacity:1}
.pane{visibility:hidden;transition:none}.pane.on{visibility:visible}
.menu button{transition:none}
.rain i:nth-child(n+19),.snow i:nth-child(n+17){display:none}
.bal:nth-of-type(n+5),#confetti i:nth-child(n+11),.fb:nth-child(n+3),.rise:nth-child(n+7),.fall:nth-child(n+7){display:none}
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
# "Need anything?" QR: texts Jessica, the cabin manager; one code per cabin so the text says which cabin
# (the check-out page's "Come back soon!" QR still texts Christian)
HELP_QR = '<svg class="rq" data-cabin="windy" viewBox="0 0 45 45" shape-rendering="crispEdges" role="img" aria-label="Text message QR code"><rect width="45" height="45" fill="#f6f0e2"/><path d="M2 2h7v1h-7zM11 2h1v1h-1zM13 2h3v1h-3zM18 2h8v1h-8zM27 2h2v1h-2zM30 2h1v1h-1zM32 2h3v1h-3zM36 2h7v1h-7zM2 3h1v1h-1zM8 3h1v1h-1zM11 3h4v1h-4zM16 3h1v1h-1zM18 3h2v1h-2zM23 3h1v1h-1zM27 3h4v1h-4zM32 3h1v1h-1zM34 3h1v1h-1zM36 3h1v1h-1zM42 3h1v1h-1zM2 4h1v1h-1zM4 4h3v1h-3zM8 4h1v1h-1zM10 4h2v1h-2zM16 4h1v1h-1zM18 4h3v1h-3zM23 4h2v1h-2zM27 4h1v1h-1zM30 4h1v1h-1zM32 4h1v1h-1zM36 4h1v1h-1zM38 4h3v1h-3zM42 4h1v1h-1zM2 5h1v1h-1zM4 5h3v1h-3zM8 5h1v1h-1zM10 5h2v1h-2zM23 5h1v1h-1zM26 5h1v1h-1zM28 5h1v1h-1zM30 5h1v1h-1zM32 5h1v1h-1zM36 5h1v1h-1zM38 5h3v1h-3zM42 5h1v1h-1zM2 6h1v1h-1zM4 6h3v1h-3zM8 6h1v1h-1zM10 6h2v1h-2zM14 6h2v1h-2zM17 6h1v1h-1zM20 6h3v1h-3zM24 6h2v1h-2zM30 6h1v1h-1zM32 6h3v1h-3zM36 6h1v1h-1zM38 6h3v1h-3zM42 6h1v1h-1zM2 7h1v1h-1zM8 7h1v1h-1zM10 7h1v1h-1zM12 7h2v1h-2zM15 7h4v1h-4zM22 7h1v1h-1zM26 7h1v1h-1zM28 7h4v1h-4zM36 7h1v1h-1zM42 7h1v1h-1zM2 8h7v1h-7zM10 8h1v1h-1zM12 8h1v1h-1zM14 8h1v1h-1zM16 8h1v1h-1zM18 8h1v1h-1zM20 8h1v1h-1zM22 8h1v1h-1zM24 8h1v1h-1zM26 8h1v1h-1zM28 8h1v1h-1zM30 8h1v1h-1zM32 8h1v1h-1zM34 8h1v1h-1zM36 8h7v1h-7zM10 9h1v1h-1zM12 9h2v1h-2zM15 9h2v1h-2zM23 9h1v1h-1zM26 9h1v1h-1zM28 9h2v1h-2zM33 9h1v1h-1zM2 10h1v1h-1zM4 10h5v1h-5zM12 10h1v1h-1zM16 10h2v1h-2zM19 10h1v1h-1zM21 10h1v1h-1zM23 10h2v1h-2zM27 10h1v1h-1zM29 10h4v1h-4zM34 10h1v1h-1zM36 10h5v1h-5zM2 11h1v1h-1zM4 11h4v1h-4zM13 11h1v1h-1zM19 11h1v1h-1zM21 11h3v1h-3zM25 11h4v1h-4zM33 11h1v1h-1zM35 11h4v1h-4zM41 11h2v1h-2zM2 12h1v1h-1zM4 12h1v1h-1zM8 12h1v1h-1zM12 12h2v1h-2zM15 12h2v1h-2zM18 12h2v1h-2zM23 12h1v1h-1zM29 12h2v1h-2zM34 12h1v1h-1zM38 12h4v1h-4zM4 13h2v1h-2zM7 13h1v1h-1zM10 13h1v1h-1zM13 13h1v1h-1zM16 13h1v1h-1zM18 13h1v1h-1zM20 13h2v1h-2zM23 13h3v1h-3zM28 13h3v1h-3zM35 13h1v1h-1zM37 13h1v1h-1zM39 13h1v1h-1zM41 13h1v1h-1zM2 14h4v1h-4zM7 14h2v1h-2zM11 14h2v1h-2zM14 14h3v1h-3zM19 14h1v1h-1zM21 14h2v1h-2zM24 14h1v1h-1zM26 14h7v1h-7zM37 14h2v1h-2zM4 15h4v1h-4zM9 15h1v1h-1zM15 15h1v1h-1zM17 15h4v1h-4zM23 15h2v1h-2zM29 15h1v1h-1zM31 15h2v1h-2zM35 15h4v1h-4zM2 16h3v1h-3zM7 16h4v1h-4zM13 16h1v1h-1zM16 16h1v1h-1zM20 16h1v1h-1zM22 16h1v1h-1zM25 16h2v1h-2zM28 16h4v1h-4zM36 16h1v1h-1zM38 16h3v1h-3zM2 17h1v1h-1zM5 17h1v1h-1zM17 17h1v1h-1zM20 17h1v1h-1zM23 17h3v1h-3zM28 17h2v1h-2zM32 17h1v1h-1zM36 17h1v1h-1zM38 17h2v1h-2zM41 17h1v1h-1zM2 18h2v1h-2zM5 18h6v1h-6zM12 18h2v1h-2zM16 18h1v1h-1zM19 18h1v1h-1zM24 18h2v1h-2zM27 18h3v1h-3zM31 18h1v1h-1zM35 18h1v1h-1zM38 18h1v1h-1zM40 18h2v1h-2zM3 19h4v1h-4zM10 19h1v1h-1zM12 19h2v1h-2zM15 19h1v1h-1zM17 19h2v1h-2zM20 19h2v1h-2zM25 19h1v1h-1zM30 19h5v1h-5zM36 19h4v1h-4zM41 19h2v1h-2zM2 20h1v1h-1zM7 20h3v1h-3zM11 20h4v1h-4zM16 20h1v1h-1zM20 20h1v1h-1zM22 20h1v1h-1zM24 20h1v1h-1zM26 20h1v1h-1zM29 20h3v1h-3zM38 20h1v1h-1zM40 20h1v1h-1zM3 21h2v1h-2zM6 21h1v1h-1zM9 21h2v1h-2zM16 21h1v1h-1zM26 21h1v1h-1zM28 21h1v1h-1zM31 21h2v1h-2zM36 21h4v1h-4zM2 22h2v1h-2zM5 22h5v1h-5zM11 22h1v1h-1zM14 22h1v1h-1zM16 22h3v1h-3zM20 22h1v1h-1zM23 22h2v1h-2zM26 22h1v1h-1zM29 22h1v1h-1zM34 22h1v1h-1zM37 22h1v1h-1zM40 22h3v1h-3zM3 23h2v1h-2zM7 23h1v1h-1zM10 23h2v1h-2zM13 23h1v1h-1zM17 23h1v1h-1zM21 23h2v1h-2zM25 23h2v1h-2zM28 23h1v1h-1zM30 23h1v1h-1zM32 23h7v1h-7zM3 24h3v1h-3zM7 24h2v1h-2zM13 24h2v1h-2zM17 24h4v1h-4zM22 24h2v1h-2zM27 24h3v1h-3zM32 24h1v1h-1zM34 24h1v1h-1zM37 24h2v1h-2zM2 25h1v1h-1zM4 25h1v1h-1zM6 25h2v1h-2zM9 25h2v1h-2zM13 25h1v1h-1zM17 25h1v1h-1zM21 25h3v1h-3zM25 25h1v1h-1zM28 25h3v1h-3zM32 25h3v1h-3zM39 25h1v1h-1zM41 25h1v1h-1zM3 26h1v1h-1zM6 26h1v1h-1zM8 26h1v1h-1zM14 26h2v1h-2zM17 26h1v1h-1zM19 26h1v1h-1zM24 26h1v1h-1zM27 26h1v1h-1zM29 26h4v1h-4zM34 26h1v1h-1zM39 26h4v1h-4zM2 27h4v1h-4zM9 27h1v1h-1zM13 27h1v1h-1zM18 27h1v1h-1zM22 27h2v1h-2zM25 27h4v1h-4zM33 27h1v1h-1zM36 27h7v1h-7zM3 28h1v1h-1zM5 28h1v1h-1zM8 28h1v1h-1zM10 28h3v1h-3zM15 28h1v1h-1zM18 28h1v1h-1zM23 28h2v1h-2zM26 28h1v1h-1zM29 28h1v1h-1zM32 28h1v1h-1zM34 28h3v1h-3zM38 28h2v1h-2zM3 29h1v1h-1zM5 29h2v1h-2zM9 29h3v1h-3zM13 29h4v1h-4zM18 29h1v1h-1zM20 29h1v1h-1zM23 29h1v1h-1zM26 29h1v1h-1zM28 29h3v1h-3zM32 29h2v1h-2zM35 29h1v1h-1zM37 29h1v1h-1zM39 29h1v1h-1zM41 29h2v1h-2zM2 30h2v1h-2zM7 30h2v1h-2zM13 30h2v1h-2zM16 30h1v1h-1zM18 30h2v1h-2zM25 30h1v1h-1zM27 30h3v1h-3zM31 30h1v1h-1zM33 30h1v1h-1zM35 30h1v1h-1zM39 30h1v1h-1zM42 30h1v1h-1zM2 31h2v1h-2zM5 31h1v1h-1zM7 31h1v1h-1zM10 31h5v1h-5zM18 31h1v1h-1zM22 31h2v1h-2zM26 31h2v1h-2zM29 31h2v1h-2zM33 31h1v1h-1zM36 31h1v1h-1zM38 31h1v1h-1zM41 31h2v1h-2zM2 32h1v1h-1zM4 32h1v1h-1zM7 32h2v1h-2zM10 32h2v1h-2zM14 32h2v1h-2zM18 32h1v1h-1zM20 32h2v1h-2zM23 32h2v1h-2zM28 32h1v1h-1zM35 32h5v1h-5zM41 32h1v1h-1zM2 33h1v1h-1zM4 33h2v1h-2zM13 33h2v1h-2zM18 33h1v1h-1zM21 33h4v1h-4zM26 33h1v1h-1zM30 33h1v1h-1zM32 33h2v1h-2zM35 33h2v1h-2zM38 33h1v1h-1zM2 34h1v1h-1zM6 34h1v1h-1zM8 34h1v1h-1zM11 34h3v1h-3zM15 34h1v1h-1zM18 34h2v1h-2zM21 34h1v1h-1zM26 34h3v1h-3zM31 34h8v1h-8zM40 34h3v1h-3zM10 35h7v1h-7zM19 35h5v1h-5zM25 35h3v1h-3zM30 35h1v1h-1zM32 35h1v1h-1zM34 35h1v1h-1zM38 35h1v1h-1zM41 35h2v1h-2zM2 36h7v1h-7zM11 36h1v1h-1zM15 36h1v1h-1zM17 36h1v1h-1zM19 36h1v1h-1zM23 36h1v1h-1zM26 36h4v1h-4zM32 36h3v1h-3zM36 36h1v1h-1zM38 36h2v1h-2zM2 37h1v1h-1zM8 37h1v1h-1zM10 37h1v1h-1zM12 37h3v1h-3zM16 37h1v1h-1zM19 37h2v1h-2zM23 37h2v1h-2zM27 37h1v1h-1zM29 37h1v1h-1zM34 37h1v1h-1zM38 37h2v1h-2zM42 37h1v1h-1zM2 38h1v1h-1zM4 38h3v1h-3zM8 38h1v1h-1zM10 38h3v1h-3zM14 38h3v1h-3zM22 38h2v1h-2zM26 38h1v1h-1zM28 38h3v1h-3zM32 38h1v1h-1zM34 38h5v1h-5zM40 38h2v1h-2zM2 39h1v1h-1zM4 39h3v1h-3zM8 39h1v1h-1zM10 39h1v1h-1zM12 39h1v1h-1zM14 39h1v1h-1zM20 39h1v1h-1zM22 39h1v1h-1zM24 39h2v1h-2zM30 39h1v1h-1zM33 39h1v1h-1zM35 39h1v1h-1zM37 39h3v1h-3zM2 40h1v1h-1zM4 40h3v1h-3zM8 40h1v1h-1zM10 40h2v1h-2zM13 40h7v1h-7zM23 40h1v1h-1zM26 40h2v1h-2zM29 40h3v1h-3zM34 40h7v1h-7zM2 41h1v1h-1zM8 41h1v1h-1zM12 41h1v1h-1zM14 41h1v1h-1zM18 41h1v1h-1zM20 41h1v1h-1zM23 41h3v1h-3zM32 41h1v1h-1zM34 41h1v1h-1zM37 41h1v1h-1zM39 41h1v1h-1zM41 41h1v1h-1zM2 42h7v1h-7zM10 42h5v1h-5zM16 42h5v1h-5zM25 42h1v1h-1zM27 42h1v1h-1zM29 42h4v1h-4zM38 42h1v1h-1zM40 42h1v1h-1z" fill="#1f3d2b"/></svg><svg class="rq" data-cabin="brook" viewBox="0 0 45 45" shape-rendering="crispEdges" role="img" aria-label="Text message QR code"><rect width="45" height="45" fill="#f6f0e2"/><path d="M2 2h7v1h-7zM10 2h1v1h-1zM12 2h3v1h-3zM16 2h5v1h-5zM24 2h1v1h-1zM27 2h2v1h-2zM30 2h1v1h-1zM32 2h1v1h-1zM36 2h7v1h-7zM2 3h1v1h-1zM8 3h1v1h-1zM10 3h1v1h-1zM16 3h1v1h-1zM20 3h5v1h-5zM26 3h3v1h-3zM31 3h1v1h-1zM33 3h2v1h-2zM36 3h1v1h-1zM42 3h1v1h-1zM2 4h1v1h-1zM4 4h3v1h-3zM8 4h1v1h-1zM10 4h1v1h-1zM12 4h1v1h-1zM14 4h2v1h-2zM22 4h1v1h-1zM24 4h1v1h-1zM26 4h4v1h-4zM31 4h3v1h-3zM36 4h1v1h-1zM38 4h3v1h-3zM42 4h1v1h-1zM2 5h1v1h-1zM4 5h3v1h-3zM8 5h1v1h-1zM12 5h1v1h-1zM15 5h2v1h-2zM18 5h1v1h-1zM20 5h3v1h-3zM26 5h1v1h-1zM28 5h1v1h-1zM34 5h1v1h-1zM36 5h1v1h-1zM38 5h3v1h-3zM42 5h1v1h-1zM2 6h1v1h-1zM4 6h3v1h-3zM8 6h1v1h-1zM10 6h2v1h-2zM14 6h1v1h-1zM16 6h4v1h-4zM21 6h1v1h-1zM30 6h4v1h-4zM36 6h1v1h-1zM38 6h3v1h-3zM42 6h1v1h-1zM2 7h1v1h-1zM8 7h1v1h-1zM11 7h5v1h-5zM18 7h2v1h-2zM23 7h4v1h-4zM28 7h1v1h-1zM36 7h1v1h-1zM42 7h1v1h-1zM2 8h7v1h-7zM10 8h1v1h-1zM12 8h1v1h-1zM14 8h1v1h-1zM16 8h1v1h-1zM18 8h1v1h-1zM20 8h1v1h-1zM22 8h1v1h-1zM24 8h1v1h-1zM26 8h1v1h-1zM28 8h1v1h-1zM30 8h1v1h-1zM32 8h1v1h-1zM34 8h1v1h-1zM36 8h7v1h-7zM13 9h3v1h-3zM17 9h1v1h-1zM22 9h1v1h-1zM26 9h2v1h-2zM34 9h1v1h-1zM2 10h1v1h-1zM5 10h8v1h-8zM15 10h2v1h-2zM18 10h2v1h-2zM21 10h1v1h-1zM23 10h1v1h-1zM29 10h1v1h-1zM31 10h5v1h-5zM38 10h1v1h-1zM40 10h3v1h-3zM2 11h2v1h-2zM5 11h3v1h-3zM12 11h4v1h-4zM17 11h3v1h-3zM21 11h1v1h-1zM24 11h4v1h-4zM29 11h2v1h-2zM33 11h2v1h-2zM37 11h2v1h-2zM40 11h2v1h-2zM2 12h2v1h-2zM5 12h1v1h-1zM8 12h2v1h-2zM12 12h1v1h-1zM15 12h3v1h-3zM22 12h2v1h-2zM25 12h1v1h-1zM28 12h4v1h-4zM35 12h1v1h-1zM37 12h3v1h-3zM3 13h1v1h-1zM5 13h2v1h-2zM10 13h1v1h-1zM14 13h3v1h-3zM19 13h1v1h-1zM21 13h1v1h-1zM28 13h1v1h-1zM31 13h1v1h-1zM36 13h4v1h-4zM41 13h2v1h-2zM2 14h1v1h-1zM4 14h2v1h-2zM7 14h5v1h-5zM14 14h1v1h-1zM17 14h1v1h-1zM22 14h1v1h-1zM25 14h1v1h-1zM29 14h2v1h-2zM32 14h2v1h-2zM35 14h2v1h-2zM38 14h4v1h-4zM2 15h3v1h-3zM6 15h2v1h-2zM11 15h1v1h-1zM18 15h1v1h-1zM20 15h2v1h-2zM24 15h1v1h-1zM26 15h3v1h-3zM30 15h1v1h-1zM32 15h3v1h-3zM37 15h4v1h-4zM42 15h1v1h-1zM2 16h1v1h-1zM5 16h2v1h-2zM8 16h1v1h-1zM11 16h6v1h-6zM18 16h1v1h-1zM23 16h2v1h-2zM27 16h1v1h-1zM30 16h5v1h-5zM38 16h1v1h-1zM40 16h1v1h-1zM42 16h1v1h-1zM4 17h2v1h-2zM7 17h1v1h-1zM9 17h1v1h-1zM11 17h1v1h-1zM13 17h2v1h-2zM16 17h1v1h-1zM20 17h2v1h-2zM26 17h1v1h-1zM28 17h2v1h-2zM34 17h2v1h-2zM38 17h4v1h-4zM2 18h3v1h-3zM8 18h4v1h-4zM14 18h2v1h-2zM17 18h1v1h-1zM20 18h3v1h-3zM25 18h3v1h-3zM34 18h2v1h-2zM37 18h2v1h-2zM2 19h4v1h-4zM10 19h3v1h-3zM17 19h2v1h-2zM20 19h3v1h-3zM24 19h1v1h-1zM26 19h4v1h-4zM31 19h3v1h-3zM35 19h1v1h-1zM38 19h3v1h-3zM3 20h2v1h-2zM8 20h1v1h-1zM10 20h1v1h-1zM12 20h5v1h-5zM18 20h1v1h-1zM21 20h1v1h-1zM23 20h3v1h-3zM29 20h6v1h-6zM36 20h3v1h-3zM42 20h1v1h-1zM3 21h2v1h-2zM7 21h1v1h-1zM12 21h4v1h-4zM17 21h1v1h-1zM19 21h4v1h-4zM24 21h1v1h-1zM28 21h1v1h-1zM30 21h1v1h-1zM33 21h1v1h-1zM35 21h4v1h-4zM40 21h2v1h-2zM2 22h1v1h-1zM4 22h1v1h-1zM8 22h5v1h-5zM14 22h2v1h-2zM18 22h1v1h-1zM21 22h4v1h-4zM26 22h3v1h-3zM30 22h1v1h-1zM32 22h3v1h-3zM36 22h1v1h-1zM39 22h3v1h-3zM3 23h1v1h-1zM10 23h3v1h-3zM14 23h5v1h-5zM20 23h2v1h-2zM23 23h1v1h-1zM25 23h2v1h-2zM28 23h2v1h-2zM33 23h1v1h-1zM38 23h5v1h-5zM5 24h2v1h-2zM8 24h1v1h-1zM10 24h4v1h-4zM15 24h1v1h-1zM20 24h1v1h-1zM22 24h2v1h-2zM25 24h1v1h-1zM27 24h1v1h-1zM29 24h1v1h-1zM31 24h2v1h-2zM35 24h1v1h-1zM37 24h1v1h-1zM40 24h1v1h-1zM2 25h1v1h-1zM4 25h2v1h-2zM10 25h1v1h-1zM13 25h1v1h-1zM17 25h3v1h-3zM21 25h1v1h-1zM24 25h1v1h-1zM28 25h1v1h-1zM31 25h7v1h-7zM39 25h1v1h-1zM41 25h2v1h-2zM2 26h1v1h-1zM4 26h1v1h-1zM6 26h1v1h-1zM8 26h1v1h-1zM10 26h2v1h-2zM13 26h2v1h-2zM17 26h1v1h-1zM21 26h2v1h-2zM25 26h1v1h-1zM28 26h2v1h-2zM32 26h2v1h-2zM36 26h2v1h-2zM39 26h1v1h-1zM42 26h1v1h-1zM2 27h1v1h-1zM7 27h1v1h-1zM9 27h2v1h-2zM12 27h1v1h-1zM17 27h3v1h-3zM21 27h1v1h-1zM25 27h2v1h-2zM29 27h1v1h-1zM34 27h1v1h-1zM36 27h1v1h-1zM38 27h1v1h-1zM42 27h1v1h-1zM2 28h2v1h-2zM8 28h2v1h-2zM11 28h1v1h-1zM14 28h3v1h-3zM19 28h1v1h-1zM21 28h1v1h-1zM23 28h1v1h-1zM26 28h2v1h-2zM29 28h2v1h-2zM32 28h5v1h-5zM38 28h1v1h-1zM42 28h1v1h-1zM4 29h3v1h-3zM10 29h2v1h-2zM13 29h1v1h-1zM17 29h2v1h-2zM22 29h1v1h-1zM24 29h1v1h-1zM26 29h1v1h-1zM32 29h3v1h-3zM36 29h6v1h-6zM2 30h3v1h-3zM7 30h4v1h-4zM12 30h1v1h-1zM15 30h3v1h-3zM26 30h2v1h-2zM29 30h2v1h-2zM33 30h3v1h-3zM37 30h1v1h-1zM39 30h2v1h-2zM2 31h1v1h-1zM5 31h2v1h-2zM9 31h2v1h-2zM12 31h1v1h-1zM14 31h2v1h-2zM19 31h2v1h-2zM24 31h2v1h-2zM30 31h1v1h-1zM34 31h1v1h-1zM36 31h3v1h-3zM41 31h1v1h-1zM2 32h3v1h-3zM6 32h1v1h-1zM8 32h1v1h-1zM10 32h2v1h-2zM13 32h1v1h-1zM15 32h1v1h-1zM17 32h5v1h-5zM23 32h2v1h-2zM26 32h2v1h-2zM29 32h1v1h-1zM34 32h2v1h-2zM38 32h1v1h-1zM40 32h1v1h-1zM42 32h1v1h-1zM2 33h2v1h-2zM7 33h1v1h-1zM9 33h2v1h-2zM12 33h3v1h-3zM20 33h3v1h-3zM25 33h1v1h-1zM27 33h1v1h-1zM36 33h1v1h-1zM38 33h5v1h-5zM2 34h2v1h-2zM7 34h8v1h-8zM18 34h2v1h-2zM21 34h1v1h-1zM25 34h2v1h-2zM28 34h4v1h-4zM34 34h8v1h-8zM10 35h2v1h-2zM13 35h3v1h-3zM21 35h1v1h-1zM23 35h3v1h-3zM29 35h1v1h-1zM31 35h1v1h-1zM34 35h1v1h-1zM38 35h2v1h-2zM2 36h7v1h-7zM10 36h1v1h-1zM12 36h6v1h-6zM19 36h2v1h-2zM22 36h1v1h-1zM24 36h2v1h-2zM28 36h3v1h-3zM33 36h2v1h-2zM36 36h1v1h-1zM38 36h2v1h-2zM2 37h1v1h-1zM8 37h1v1h-1zM10 37h2v1h-2zM14 37h2v1h-2zM17 37h3v1h-3zM23 37h2v1h-2zM26 37h1v1h-1zM28 37h1v1h-1zM32 37h3v1h-3zM38 37h2v1h-2zM41 37h1v1h-1zM2 38h1v1h-1zM4 38h3v1h-3zM8 38h1v1h-1zM10 38h3v1h-3zM16 38h5v1h-5zM22 38h2v1h-2zM25 38h5v1h-5zM31 38h1v1h-1zM33 38h7v1h-7zM41 38h2v1h-2zM2 39h1v1h-1zM4 39h3v1h-3zM8 39h1v1h-1zM10 39h1v1h-1zM12 39h1v1h-1zM15 39h1v1h-1zM17 39h1v1h-1zM19 39h1v1h-1zM21 39h1v1h-1zM23 39h1v1h-1zM25 39h1v1h-1zM27 39h1v1h-1zM29 39h2v1h-2zM32 39h2v1h-2zM37 39h3v1h-3zM41 39h1v1h-1zM2 40h1v1h-1zM4 40h3v1h-3zM8 40h1v1h-1zM12 40h2v1h-2zM15 40h2v1h-2zM19 40h1v1h-1zM21 40h1v1h-1zM23 40h2v1h-2zM26 40h1v1h-1zM29 40h1v1h-1zM31 40h1v1h-1zM34 40h2v1h-2zM37 40h3v1h-3zM42 40h1v1h-1zM2 41h1v1h-1zM8 41h1v1h-1zM12 41h1v1h-1zM16 41h5v1h-5zM22 41h1v1h-1zM25 41h1v1h-1zM28 41h3v1h-3zM32 41h1v1h-1zM35 41h3v1h-3zM40 41h1v1h-1zM42 41h1v1h-1zM2 42h7v1h-7zM10 42h1v1h-1zM15 42h1v1h-1zM17 42h1v1h-1zM22 42h1v1h-1zM27 42h4v1h-4zM32 42h1v1h-1zM34 42h1v1h-1zM37 42h3v1h-3z" fill="#1f3d2b"/></svg>'
HELP = '<div class="txq">' + HELP_QR + '<b>Need anything?</b><span>Scan to text Jessica, cabin manager</span></div>'

ORN_MARK = 'holiday-dots-v2'
ORN = r"""<style>/* holiday-dots-v2: each holiday's little icon takes the place of a dot in the greeting:
   the dot of the ! after the guest's name, and for Christmas the dots of the i in Christmas and Holidays */
.hd{position:relative;display:inline-block}
.hd>svg{position:absolute;left:50%;pointer-events:none}
.hd-i>svg{top:-.10em;width:.5em;height:.6em;margin-left:-.25em;transform-origin:50% 0;animation:ornsw 3.2s ease-in-out infinite}
.hd-x>b{font:inherit;color:inherit;display:inline-block;line-height:1;clip-path:inset(0 0 .36em 0)}
.hd-x>svg{bottom:.16em;width:.42em;height:.42em;margin-left:-.21em;animation:ornbob 2.6s ease-in-out infinite}
@keyframes ornsw{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(9deg)}}
@keyframes ornbob{0%,100%{transform:translateY(0)}50%{transform:translateY(-.06em)}}</style>
<script>(function(){
 const S=(vb,body)=>'<svg viewBox="'+vb+'" aria-hidden="true">'+body+'</svg>';
 const ICON={
  ornament:S('0 0 20 24','<path d="M10 0v4" stroke="#f2c464" stroke-width="1.6"/><rect x="7" y="3.5" width="6" height="4" rx="1" fill="#f2c464"/><circle cx="10" cy="15" r="8" fill="#d23a35"/><path d="M3.4 12.5c4.4 2.2 8.8 2.2 13.2 0" stroke="#f6f0e2" stroke-width="1.6" fill="none" opacity=".9"/><circle cx="7" cy="11.5" r="1.8" fill="#fff" opacity=".55"/>'),
  star:S('0 0 20 20','<path d="M10 1l2.7 5.8 6.3.7-4.7 4.3 1.3 6.2L10 14.9 4.4 18l1.3-6.2L1 7.5l6.3-.7z" fill="#f2c464"/>'),
  flag:S('0 0 20 20','<rect x="1" y="1" width="1.4" height="18" fill="#b9a27a"/><g transform="translate(2.4 3)"><rect width="16" height="11" fill="#fff"/><path d="M0 0h16v1.6H0zM0 3.2h16v1.6H0zM0 6.4h16v1.6H0zM0 9.6h16v1.4H0z" fill="#c8312b"/><rect width="7" height="6" fill="#2a3f7a"/><g fill="#fff"><circle cx="1.6" cy="1.5" r=".5"/><circle cx="3.5" cy="1.5" r=".5"/><circle cx="5.4" cy="1.5" r=".5"/><circle cx="2.5" cy="3" r=".5"/><circle cx="4.4" cy="3" r=".5"/><circle cx="1.6" cy="4.5" r=".5"/><circle cx="3.5" cy="4.5" r=".5"/><circle cx="5.4" cy="4.5" r=".5"/></g></g>'),
  bunny:S('0 0 20 20','<ellipse cx="6.8" cy="5" rx="2" ry="4.6" fill="#f6f0e2"/><ellipse cx="13.2" cy="5" rx="2" ry="4.6" fill="#f6f0e2"/><ellipse cx="6.8" cy="5.2" rx=".9" ry="3.2" fill="#f2a7b8"/><ellipse cx="13.2" cy="5.2" rx=".9" ry="3.2" fill="#f2a7b8"/><circle cx="10" cy="13.4" r="5.6" fill="#f6f0e2"/><circle cx="8" cy="12.6" r=".8" fill="#2b2b2b"/><circle cx="12" cy="12.6" r=".8" fill="#2b2b2b"/><ellipse cx="10" cy="14.6" rx="1" ry=".7" fill="#f2a7b8"/>'),
  heart:S('0 0 20 20','<path d="M10 18S1.5 12.4 1.5 6.8A4.3 4.3 0 0 1 10 5a4.3 4.3 0 0 1 8.5 1.8C18.5 12.4 10 18 10 18z" fill="#e0475a"/>'),
  shamrock:S('0 0 20 20','<g fill="#3f9b52"><circle cx="10" cy="5.4" r="3.8"/><circle cx="5.4" cy="10.4" r="3.8"/><circle cx="14.6" cy="10.4" r="3.8"/></g><path d="M10 10q.6 5 3 8.6" stroke="#3f9b52" stroke-width="1.6" fill="none"/>'),
  pumpkin:S('0 0 20 20','<path d="M10 5q0-3 2.4-3.6" stroke="#4d7a3a" stroke-width="1.6" fill="none"/><ellipse cx="10" cy="12" rx="8.4" ry="6.6" fill="#e8822a"/><path d="M10 5.6v12.8M6 6.4q-2.6 5.6 0 11.2M14 6.4q2.6 5.6 0 11.2" stroke="#c4651a" stroke-width="1" fill="none"/>'),
  leaf:S('0 0 20 20','<path d="M10 1l2 4 4-1-1 4 4 2-4 2 1 3-4-1-2 4-2-4-4 1 1-3-4-2 4-2-1-4 4 1z" fill="#d9653f"/><path d="M10 6v13" stroke="#8a3d22" stroke-width="1"/>'),
  balloon:S('0 0 20 20','<ellipse cx="10" cy="7.6" rx="5.8" ry="7" fill="#d63a2f"/><path d="M9 14.4h2l-1 1.6z" fill="#d63a2f"/><path d="M10 16q-1.6 2 0 4" stroke="#f6f0e2" stroke-width=".9" fill="none"/><ellipse cx="7.8" cy="5" rx="1.4" ry="2" fill="#fff" opacity=".45"/>'),
  flower:S('0 0 20 20','<g fill="#ef8fb4"><circle cx="10" cy="4.6" r="3.6"/><circle cx="15.2" cy="8.6" r="3.6"/><circle cx="13.2" cy="14.8" r="3.6"/><circle cx="6.8" cy="14.8" r="3.6"/><circle cx="4.8" cy="8.6" r="3.6"/></g><circle cx="10" cy="10.2" r="3" fill="#f2c464"/>'),
  fish:S('0 0 20 20','<path d="M2 10q6-7 13 0-7 7-13 0z" fill="#6fa8d6"/><path d="M14.4 10l4.6-4v8z" fill="#6fa8d6"/><circle cx="5.6" cy="9" r=".9" fill="#1f3d2b"/>'),
  sun:S('0 0 20 20','<circle cx="10" cy="10" r="5" fill="#f2c464"/><g stroke="#f2c464" stroke-width="1.6" stroke-linecap="round"><path d="M10 1v2.4M10 16.6V19M1 10h2.4M16.6 10H19M3.6 3.6l1.7 1.7M14.7 14.7l1.7 1.7M3.6 16.4l1.7-1.7M14.7 5.3l1.7-1.7"/></g>')};
 const FOR={xmas:'ornament',ny:'star',july4:'flag',easter:'bunny',valentine:'heart',anniversary:'heart',stpat:'shamrock',
  halloween:'pumpkin',thanks:'leaf',fallday:'leaf',birthday:'balloon',mothers:'flower',fathers:'fish',juneteenth:'star',
  presidents:'star',labor:'sun',memorial:'flag',veterans:'flag'};
 const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;');
 // the occasion on screen, read from the greeting itself (works the same on both pages, demo picker included)
 const RULES=[[/Christmas/,'xmas'],[/New Year/,'ny'],[/4th of July/,'july4'],[/Easter/,'easter'],[/Valentine/,'valentine'],
  [/Anniversary/,'anniversary'],[/St\. Pat/,'stpat'],[/Halloween/,'halloween'],[/Thanksgiving/,'thanks'],[/Birthday/,'birthday'],
  [/Mother/,'mothers'],[/Father/,'fathers'],[/Juneteenth/,'juneteenth'],[/Presidents/,'presidents'],[/Labor Day/,'labor'],
  [/long weekend/,'fallday'],[/Memorial Day/,'memorial'],[/Veterans Day/,'veterans']];
 const src=el=>el?((el._hdOut===el.textContent&&el._hdSrc)||el.textContent):'';
 const occ=()=>{const t=src(document.querySelector('#hello'))+' | '+src(document.querySelector('#gdates'));
  for(const [re,o] of RULES)if(re.test(t))return o;return ''};
 // the i in one word gets the icon as its dot
 const dotI=(t,word,ic)=>esc(t).replace(word,word.replace('i','<span class="hd hd-i">\u0131'+ic+'</span>'));
 function paint(el,make){
  const o=occ();
  if(el._hdOut===el.textContent&&el._hdOcc===o)return;
  const src=(el._hdOut===el.textContent)?el._hdSrc:el.textContent;
  el._hdSrc=src;el._hdOcc=o;
  const ic=ICON[FOR[o]];const h=ic?make(src,ic,o):null;
  if(h===null){el.textContent=src}else{el.innerHTML=h}
  el._hdOut=el.textContent;
 }
 function run(){
  document.querySelectorAll('.name').forEach(el=>paint(el,(t,ic)=>/!\s*$/.test(t)?esc(t.replace(/!\s*$/,''))+'<span class="hd hd-x"><b>!</b>'+ic+'</span>':null));
  document.querySelectorAll('#hello').forEach(el=>paint(el,(t,ic,o)=>o==='xmas'&&/Christmas/.test(t)?dotI(t,'Christmas',ic):null));
  document.querySelectorAll('#gdates,.dates').forEach(el=>paint(el,(t,ic,o)=>o==='xmas'&&/Holidays/.test(t)?dotI(t,'Holidays',ic):null));
  // the dates line stays on one line: shrink it a little if it would wrap
  document.querySelectorAll('#gdates').forEach(el=>{el.style.whiteSpace='nowrap';el.style.fontSize='';
   const box=el.parentElement;let f=parseFloat(getComputedStyle(el).fontSize),n=0;
   while(box&&el.scrollWidth>box.clientWidth-8&&n++<12){f*=.96;el.style.fontSize=f+'px'}});
 }
 let busy=false;const go=()=>{if(busy)return;busy=true;try{run()}finally{busy=false}};
 go();new MutationObserver(go).observe(document.body,{subtree:true,childList:true,characterData:true});
 document.addEventListener('change',go,true);
})();</script>
"""

# Dec 25, 2026: review request on the check-out screen (sixth spot of "Before you go"), five gently hopping stars.
# Wording asks happy guests for 5 stars and invites anyone with a problem to message first; it does not steer anyone
# away from reviewing (Airbnb / FTC rules).
REVIEW_LI = '<li class="rv"><div><i class="st5" aria-label="5 stars"><em>★</em><em>★</em><em>★</em><em>★</em><em>★</em></i><b>Loved it? Leave us 5 stars</b><span>Anything not perfect? Message us in the app before you go, and we’ll make it right</span></div></li>'
REVIEW_CSS = '<style>.col li.rv{border:1.5px solid rgba(242,196,100,.5);border-radius:14px;padding:6px 16px;background:rgba(242,196,100,.10)}\n.col li.rv .st5{display:block;font-style:normal;color:#f2c464;font-size:26px;letter-spacing:3px;line-height:1;margin:2px 0 3px}\n.col li.rv .st5 em{font-style:normal;display:inline-block;animation:st5 2.4s ease-in-out infinite}\n.col li.rv .st5 em:nth-child(2){animation-delay:.2s}.col li.rv .st5 em:nth-child(3){animation-delay:.4s}\n.col li.rv .st5 em:nth-child(4){animation-delay:.6s}.col li.rv .st5 em:nth-child(5){animation-delay:.8s}\n@keyframes st5{0%,60%,100%{transform:translateY(0) scale(1);opacity:.85}30%{transform:translateY(-5px) scale(1.25);opacity:1;text-shadow:0 0 10px rgba(242,196,100,.9)}}\n.col li.rv b{display:block;color:#f2c464;font-size:26px;line-height:1.15}.col li.rv span{display:block}</style>'
def add_review(s):
    if 'class="rv"' in s:
        return s
    i = s.index('class="pane cop"'); j = s.index('</ol>', i)
    s = s[:j] + REVIEW_LI + s[j:]
    return s.replace('</body>', REVIEW_CSS + '\n</body>', 1)

# Dec 26, 2026: check-out screen right column: text-us QR with "Rebook direct & save / No fees", and a squared
# "Safe travels home!" card (follow line, cabin Instagram + TikTok handles in gold badges, COMEBACK10 = 10% off).
# Generic icons only (no Airbnb/TikTok/Instagram logos: trademarks).
FOLLOW_HTML = '<div class="dbk"><b>Rebook direct<br>&amp; save</b><span>No fees · scan to book</span></div><div class="stcard"><b class="sth">Safe travels home!</b><span class="fol">Follow along for renovations, new amenities &amp; return-guest updates</span><span class="row"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="#1f3d2b" stroke-width="2.2"/><circle cx="12" cy="12" r="4" fill="none" stroke="#1f3d2b" stroke-width="2.2"/><circle cx="17.5" cy="6.5" r="1.2" fill="#1f3d2b"/></svg><strong data-cabin="brook">@theviewatthebluecreek</strong><strong data-cabin="windy">@theviewattheblue</strong></span><span class="row"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M10 9a5 5 0 1 0 4 5V3c.5 2.5 2.5 4.5 5 5" fill="none" stroke="#1f3d2b" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg><strong>@theviewat_theblue</strong></span><span class="cde">Return guests: <strong>COMEBACK10</strong><em>10% off your next stay</em></span></div>'
FOLLOW_CSS = '<style>.cop .txq{width:300px;align-self:stretch;margin-top:-58px;display:flex;flex-direction:column;justify-content:center}\n\n.stcard{border:2px solid #f2c464;border-radius:8px;background:rgba(14,32,22,.55);padding:0 0 10px;text-align:left;overflow:hidden}\n.stcard .sth{display:block;background:#f2c464;color:#1f3d2b!important;font:900 27px Bitter,serif;padding:9px 14px;margin-bottom:8px;text-align:center}\n.stcard .fol{display:block;font:600 16px/1.3 Inter,sans-serif;opacity:.95;padding:0 14px 6px;text-align:center}\n.stcard .row{display:flex;align-items:center;gap:9px;padding:4px 14px;font-size:17px;opacity:1}\n.stcard .row .ic{width:24px;height:24px;flex:none;background:none;padding:0;margin:0}\n.stcard .row strong{font-weight:800;color:#f6f0e2;white-space:nowrap;font-size:17px}\n.stcard .row.gold strong{color:#f2c464}\n.stcard .cde{display:block;margin:8px 14px 0;font:600 16px Inter,sans-serif;padding:6px 8px;border:1.5px dashed #f2c464;border-radius:6px;text-align:center;opacity:1}\n.stcard .cde strong{color:#f2c464;font-weight:900;letter-spacing:1.5px}\n.cop .txq{display:grid!important;grid-template-columns:118px 1fr;column-gap:12px;row-gap:10px;align-content:center}\n.cop .txq>svg{grid-column:1;grid-row:1;width:118px!important;height:118px!important;padding:8px!important;border-radius:12px!important;margin:0!important}\n.cop .txq .dbk{grid-column:2;grid-row:1;align-self:center;text-align:left}\n.cop .txq .dbk b{font:900 25px/1.05 Bitter,serif;color:#f2c464;display:block}\n.cop .txq .dbk span{display:block;font:700 15px Inter,sans-serif;margin-top:5px;color:#f6f0e2;opacity:1}\n.cop .txq .stcard{grid-column:1/3;grid-row:2}\n.stcard .row .ic{width:32px!important;height:32px!important;padding:5px!important;box-sizing:border-box;background:#f2c464!important;border-radius:8px;box-shadow:0 0 0 2px rgba(242,196,100,.35)}\n.stcard .row{gap:11px;padding:5px 14px}\n.stcard .cde em{display:block;font-style:normal;font-weight:800;color:#f6f0e2;font-size:15px;margin-top:1px}\n.stcard .sth{padding:7px 14px;margin-bottom:6px}.stcard .row{padding:4px 14px}.stcard{padding-bottom:8px}\n.cop .txq{margin-top:-74px!important;row-gap:7px!important;grid-template-columns:104px 1fr!important}\n.cop .txq>svg{width:104px!important;height:104px!important}\n.stcard .fol{font-size:15px!important;padding-bottom:4px!important}.stcard .cde{margin-top:6px!important;padding:4px 8px!important}\n.cop .col{gap:4px 26px!important}.cop .col li{padding:5px 0!important}.cop .col li b{font-size:25px}.cop .col li span{font-size:17px}\n.cop .txq{width:285px!important}.cop .col li.rv{padding:5px 14px!important}\n</style>'
def add_followup(s):
    if 'class="stcard"' in s:
        return s
    i = s.index('class="pane cop"'); a = s.index('<b>Come back soon!</b>', i); b = s.index('</div>', a)
    s = s[:a] + FOLLOW_HTML + s[b:]
    return s.replace('</body>', FOLLOW_CSS + '\n</body>', 1)

# Dec 26, 2026: the check-out "Rebook direct & save" QR opens the website (https://theviewattheblue.com), not a text.
# (The Wi-Fi & check-out page keeps the "Need anything? Scan to text Jessica" QR.)
def checkout_site_qr(s):
    i = s.index('class="pane cop"'); t = s.index('<div class="txq">', i) + len('<div class="txq">')
    s = s.replace('No fees \u00b7 scan to text', 'No fees \u00b7 scan to book')
    if s.startswith('<svg viewBox="0 0 33 33"', t):
        return s
    m = re.search(r'<svg viewBox="0 0 33 33"[^>]*aria-label="QR code to theviewattheblue.com">.*?</svg>', s, re.S)
    e = s.index('</svg>', t) + 6
    s = s[:t] + m.group(0).replace('width="100%" height="100%"', '') + s[e:]
    return s.replace('No fees · scan to book', 'No fees · scan to book')

# Dec 26, 2026 "polish-v1" (approved list 1-5 and 7): live clock + date in the greeting card, animated weather icons,
# golden-hour / sunrise glow on the sky with real sunrise + sunset times in the weather card, the real moon phase,
# shooting stars at night (Pi 5 only), smooth page changes (Pi 5 only), a gold shimmer across the guest's name.
POLISH_MARK = 'polish-v1'
POLISH_CSS = r"""<style>/* polish-v1 */
.hero{position:absolute}
.clk{position:absolute;right:40px;top:44px;font:600 20px Inter,sans-serif;color:#f6f0e2;opacity:.9;letter-spacing:.4px;text-align:right;white-space:nowrap;line-height:1.15}
.clk b{display:block;font:800 34px Bitter,serif;color:#f2c464;letter-spacing:0}
#wxi g[stroke="#f6c35c"],#wx3 g[stroke="#f6c35c"]{transform-box:fill-box;transform-origin:center;animation:wxspin 40s linear infinite}
#wxi circle[fill="#f6c35c"],#wx3 circle[fill="#f6c35c"]{animation:wxglow 5s ease-in-out infinite}
#wxi g[stroke="#9cc3dc"],#wx3 g[stroke="#9cc3dc"]{animation:wxrain 1.1s linear infinite}
#wxi g[fill="#fff"],#wx3 g[fill="#fff"]{animation:wxsnow 3.2s ease-in-out infinite}
@keyframes wxspin{to{transform:rotate(360deg)}}
@keyframes wxglow{0%,100%{opacity:.88}50%{opacity:1}}
@keyframes wxrain{0%{transform:translateY(-5px);opacity:0}25%{opacity:1}100%{transform:translateY(7px);opacity:0}}
@keyframes wxsnow{0%,100%{transform:translateY(-2px)}50%{transform:translateY(4px)}}
.wxs{display:block;font-size:17px!important;opacity:.8!important;margin-top:2px;white-space:nowrap}
.goldhr,.bluehr,.pinkhr{position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity 20s linear}
.goldhr{background:linear-gradient(180deg,rgba(120,80,140,.38) 0%,rgba(235,120,80,.42) 38%,rgba(255,150,70,.62) 62%,rgba(255,190,100,.66) 80%,rgba(255,170,90,.5) 100%)}
.goldhr::after{content:'';position:absolute;inset:0;background:radial-gradient(ellipse 70% 55% at 62% 62%,rgba(255,170,80,.45),rgba(255,140,60,0) 70%)}
.pinkhr{background:linear-gradient(180deg,rgba(140,120,200,.32) 0%,rgba(245,150,180,.42) 45%,rgba(255,190,150,.58) 75%,rgba(255,210,150,.5) 100%)}
.pinkhr::after{content:'';position:absolute;inset:0;background:radial-gradient(ellipse 70% 55% at 40% 65%,rgba(255,170,170,.4),rgba(255,170,170,0) 70%)}
.bluehr{background:linear-gradient(180deg,rgba(40,60,130,.40) 0%,rgba(90,90,170,.30) 60%,rgba(220,130,110,.18) 100%)}
.moon{overflow:hidden}
.moon .mshade{position:absolute;inset:-3px;border-radius:50%;background:#18223b;filter:blur(2px)}
.name,#coname{background:linear-gradient(100deg,currentColor 0 40%,#f2c464 45%,#fff4cf 50%,#f2c464 55%,currentColor 60% 100%);
 background-size:320% 100%;background-position:100% 0;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:shim 60s linear infinite}
.name .hd b{background:inherit;background-size:inherit;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:inherit}
@keyframes shim{0%,93%{background-position:100% 0}100%{background-position:0 0}}
</style>"""
POLISH_CSS_PI5 = r"""<style>/* polish-v1, Pi 5 only */
.pane{visibility:hidden;transition:opacity .5s ease,transform .5s ease,visibility 0s linear .5s!important}
.pane.on{visibility:visible;transition:opacity .5s ease,transform .5s ease,visibility 0s!important}
.meteors{position:absolute;inset:0;pointer-events:none;overflow:hidden;display:none}
.t-night .meteors{display:block}
.meteors i{position:absolute;width:180px;height:2px;border-radius:2px;background:linear-gradient(90deg,rgba(255,255,255,0),#fff);
 transform:rotate(-24deg);opacity:0;animation:meteor 1.4s ease-out forwards}
@keyframes meteor{0%{opacity:0;translate:0 0}12%{opacity:1}100%{opacity:0;translate:-520px 230px}}
</style>"""
POLISH_JS = r"""<script>/* polish-v1 */(function(){
 const pad=n=>(n<10?'0':'')+n, DAY=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'], MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
 const t12=d=>{let h=d.getHours()%12||12;return h+':'+pad(d.getMinutes())}, ap=d=>d.getHours()<12?'AM':'PM';
 // 1. clock + date in the greeting card
 const hero=document.querySelector('.hero');
 if(hero&&!hero.querySelector('.clk')){const c=document.createElement('div');c.className='clk';hero.appendChild(c);
  const hit=()=>{const a=c.getBoundingClientRect();return ['#brand','.brand','#hello'].some(q=>{const e=hero.querySelector(q);if(!e)return false;const r=document.createRange();r.selectNodeContents(e);
   return [...r.getClientRects()].some(b=>b.right>a.left-12&&b.left<a.right&&b.bottom>a.top&&b.top<a.bottom)})};
  const tick=()=>{const d=new Date();c.innerHTML='<b>'+t12(d)+' '+ap(d)+'</b>'+DAY[d.getDay()]+', '+MON[d.getMonth()]+' '+d.getDate();
   c.style.top='';if(hit()){c.style.top='auto';c.style.bottom='96px'}if(hit())c.style.display='none'};tick();setInterval(tick,10000)}
 // 3. golden hour / sunrise glow + sunrise and sunset times in the weather card
 const moon=document.querySelector('.moon');
 const sky=moon&&moon.parentElement, anchor=sky&&(sky.querySelector('.rays')||moon);let gold,pink,blue;
 if(sky){[gold,pink,blue]=['goldhr','pinkhr','bluehr'].map(k=>{const e=document.createElement('div');e.className=k;sky.insertBefore(e,anchor);return e})}
 const L=window.LIVE||{}, lat=L.lat||34.9125, lon=L.lon||-84.3388;
 let rise=null,set=null;
 const ramp=(x,a,b)=>Math.max(0,Math.min(1,(x-a)/(b-a)));
 const glow=()=>{if(!rise||!gold)return;const now=Date.now(),ms=(now-set)/60000,mr=(now-rise)/60000;
  gold.style.opacity=(ramp(ms,-55,-5)*(1-ramp(ms,5,25))).toFixed(3);
  blue.style.opacity=(ramp(ms,0,20)*(1-ramp(ms,45,75))).toFixed(3);
  pink.style.opacity=(ramp(mr,-35,-5)*(1-ramp(mr,20,55))).toFixed(3)};
 fetch('https://api.open-meteo.com/v1/forecast?latitude='+lat+'&longitude='+lon+'&daily=sunrise,sunset&timezone=America%2FNew_York&forecast_days=1')
  .then(r=>r.ok?r.json():null).then(j=>{const d=j&&j.daily;if(!d)return;rise=new Date(d.sunrise[0]).getTime();set=new Date(d.sunset[0]).getTime();
   const w=document.getElementById('wxw');if(w&&!document.querySelector('.wxs')){const s=document.createElement('small');s.className='wxs';
    const R=new Date(rise),S=new Date(set);s.textContent='Sunrise '+t12(R)+' \u00b7 Sunset '+t12(S);w.after(s)}
   glow()}).catch(()=>{});
 setInterval(glow,30000);
 // 4. real moon phase (shadow disc slides across the moon)
 if(moon){const p=(((Date.now()-Date.UTC(2000,0,6,18,14))/864e5)/29.530588853)%1;
  const sh=document.createElement('b');sh.className='mshade';const w=1-2*Math.abs(p-.5);
  sh.style.transform='translateX('+((p<.5?-1:1)*w*104).toFixed(1)+'%)';if(p>.47&&p<.53)sh.style.display='none';moon.appendChild(sh)}
 // shooting stars at night (Pi 5 page only: the .shoot layer exists only there)
 const sh=document.querySelector('.meteors');
 if(sh){const fire=()=>{const i=document.createElement('i');i.style.left=(700+Math.random()*1150|0)+'px';i.style.top=(30+Math.random()*230|0)+'px';
   sh.appendChild(i);setTimeout(()=>i.remove(),1600);setTimeout(fire,18000+Math.random()*24000)};setTimeout(fire,6000)}
})();</script>"""

def add_polish(s):
    if POLISH_MARK in s:
        return s
    pi5 = 'lighter graphics (Pi Zero' not in s
    if pi5:
        m = s.index('<div class="moon">')
        s = s[:m] + '<div class="meteors"></div>' + s[m:]
    return s.replace('</body>', POLISH_CSS + (POLISH_CSS_PI5 if pi5 else '') + POLISH_JS + '\n</body>', 1)

# Dec 26, 2026 "amen-v1": small animated stick-figure amenities in the bottom-left corner, one at a time,
# 10 s each, fading into the next. Windy: Pickleball, Hoops, Putting, Hot Tub. Brookwood: Hoops, Putting,
# Game Room, Creek, Hot Tub, Outdoor Movies (pergola). Drawings live in tv/design/amenities.html.
AMEN_MARK = 'amen-v1'
def add_amen(s):
    if AMEN_MARK in s:
        return s
    import os
    a = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'amenities.html')).read()
    m = re.search(r'<div class="tv[^"]*" id="tv">', s)
    return s[:m.end()] + '\n' + a + s[m.end():]

# Dec 27, 2026: Windy How-to "Removing the pickleball net" now has its guide page (pickleball-net.html,
# animated drone photo + steps) and a QR code, instead of "Video coming soon".
NETQR_URL = 'https://silvac02-ui.github.io/brookwood-welcome/pickleball-net.html'
def add_netqr(s):
    if 'Pickleball net how-to QR code' in s:
        return s
    import os
    m = re.search(r'<div class="fi nq" data-cabin="windy">(<svg.*?</svg>)<div class="ft"><b>Removing the pickleball net <i class="soon">.*?</i></b><span>.*?</span></div></div>', s, re.S)
    if not m:
        return s
    qr = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'qr_pickleball_net.svg')).read().strip()
    new = ('<div class="fi" data-cabin="windy">' + m.group(1) + '<div class="ft"><b>Removing the pickleball net</b>'
           '<span>Want to shoot hoops? Unhook the net from the hoop pole and clip it to the yellow post.</span></div>' + qr + '</div>')
    return s[:m.start()] + new + s[m.end():]

# Dec 27, 2026 "sound-v1": soft original ambient music (warm chords, soft piano, forest hush, distant birds)
# on both cabins' welcome screens. Quiet volume, fades in, off 10 PM - 8 AM. Files: tv/live/serene.ogg / .m4a.
SOUND_MARK = 'sound-v1'
SOUND_HTML = r"""<!-- sound-v1 --><audio id="amb" loop preload="auto"><source src="serene.ogg" type="audio/ogg; codecs=opus"><source src="serene.m4a" type="audio/mp4"></audio>
<script>(function(){const a=document.getElementById('amb');if(!a)return;const MAX=.35;a.volume=0;let fade=null;
 const want=()=>{const h=new Date().getHours();return h>=8&&h<22};
 const ramp=(to,ms)=>{clearInterval(fade);const st=a.volume,t0=Date.now();fade=setInterval(()=>{const k=Math.min(1,(Date.now()-t0)/ms);a.volume=st+(to-st)*k;if(k>=1){clearInterval(fade);if(to===0)a.pause()}},100)};
 const check=()=>{if(want()){if(a.paused){const p=a.play();if(p&&p.catch)p.catch(()=>{})}ramp(MAX,5000)}else if(!a.paused)ramp(0,5000)};
 check();setInterval(check,60000)})();</script>
"""
def add_sound(s):
    if SOUND_MARK in s:
        return s
    return s.replace('</body>', SOUND_HTML + '</body>', 1)

# Dec 28, 2026 "birds-v1": three birds flap slowly across the top of the sky, behind the cards (day only). All TVs.
def add_birds(s):
    if 'birds-v1' in s:
        return s
    import os
    b = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'birds.html')).read()
    i = s.index('<div class="moon">')
    return s[:i] + b + s[i:]

# Dec 28, 2026 "deer-v1": small deer at the bottom near the treeline; grazes (Windy) / drinks from the creek
# with ripples (Brookwood) every 14 s. Darker at night. tv/design/deer.html. All TVs.
def add_deer(s):
    # Dec 28 12:50: the deer is now "chase-v2": it grazes, a bear wanders in and chases it off, the deer
    # escapes and walks back (18 s loop). Same file tv/design/deer.html.
    if 'chase-v14' in s:
        return s
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v13.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v12.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v11.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v10.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v9.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v8.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v7.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v6.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v5.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v4.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v3.*?\}\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- chase-v2.*?\)\}\)\(\)</script>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var t=document.getElementById\("tv"\);if\(t\)t.insertAdjacentHTML\("beforeend","<!-- deer-v1.*?\)\}\)\(\)</script>', '', s, flags=re.S)
    import os
    d = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deer.html')).read()
    if 'lighter graphics (Pi Zero' in s:   # bedroom page has no creek at the bottom: graze on grass at both cabins
        d = d.replace('</style>', '.deer .rip{display:none}.c-brook .deer .tuft{display:inline}</style>', 1)
    return s.replace('</body>', '<script>(function(){var t=document.getElementById("tv");if(t)t.insertAdjacentHTML("beforeend",' + __import__('json').dumps(d) + ');var c=t&&t.querySelector(".chase");if(c){c.querySelectorAll("svg").forEach(function(v){if(v.setCurrentTime)v.setCurrentTime(0)});c.querySelectorAll(".dr,.br").forEach(function(e){e.style.animation="none";void e.offsetWidth;e.style.animation=""});var S=c.querySelectorAll("svg"),t0=performance.now();function sy(){var e=(performance.now()-t0)/1000;for(var i=0;i<S.length;i++){var v=S[i];if(v.getCurrentTime&&Math.abs(v.getCurrentTime()-e)>.12)v.setCurrentTime(e)}if(document.getAnimations){var A=document.getAnimations();for(var j=0;j<A.length;j++){var a=A[j],g=a.effect&&a.effect.target;if(g&&c.contains(g)&&Math.abs((a.currentTime||0)-e*1000)>120)a.currentTime=e*1000}}}setInterval(sy,1000)}})()</script></body>', 1)

# Dec 28, 2026 "santa-v2": the Christmas sleigh is now a real Santa (red suit, white beard, hat, gift sack)
# in a red sleigh with gold runners, pulled by two brown reindeer in front. Drawing: tv/design/sleigh.svg.
def fix_santa(s):
    if 'santa-v2' in s:
        return s
    import os, json
    g = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sleigh.svg')).read()
    m = re.search(r"const SLEIGH=svgw\(420,90,.*?'<circle cx=\"306\" cy=\"12\" r=\"5\" fill=\"#d63a2f\"/>'\);", s, re.S)
    if not m:
        return s
    new = "const SLEIGH=/*santa-v2*/svgw(420,100," + json.dumps(g) + ",'0 -10 420 100');"
    return s[:m.start()] + new + s[m.end():]

# Dec 29, 2026: owner removed the creek (water) strip at the bottom of the Brookwood screens. All TVs.
def no_creek(s):
    if 'no-creek-v1' in s:
        return s
    return s.replace('</body>', '<style>/* no-creek-v1 */.c-brook .creek{display:none!important}</style></body>', 1)

# ===== "Breakfast & dessert" menu item (owner, Dec 31, 2026) =====
# New menu button + page right after Eat & drink, same on both cabins. Menu buttons and pages are matched by
# position, so the button and the page must stay in the same place in their lists.
SWEETS_MARK = 'sweets-v1'
SWEETS_CSS = """<style>/* sweets-v1 */
.menu button{padding-top:5px;padding-bottom:5px}.menu{gap:2px}
.co-mode .menu button{padding-top:1px;padding-bottom:1px}.co-mode .menu{gap:0}
.sw2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:48px}
.sw .osub{font-size:22px}.swi{display:flex;gap:26px;align-items:flex-start;padding-top:26px}
.swi .rq{width:216px;height:216px;flex:none;border-radius:14px}
.swt{flex:1;min-width:0}.swt b{display:block;font:800 36px/1.1 Bitter,serif;color:var(--cr);margin:8px 0 10px}
.swt span{display:block;font-size:22px;line-height:1.35;opacity:.9}</style>
"""
SWEETS_BTN = """
    <button data-p="s"><svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 11l5 10 5-10z"/><path d="M6 11a6 6 0 1 1 12 0z"/></svg>Breakfast &amp; dessert</button>"""
SWEETS_PANE = """<div class="pane sw">
      <h2 class="vh">Breakfast &amp; dessert</h2>
      <div class="sw2"><div><div class="osub">Breakfast <em>· scan for directions &amp; hours</em></div><div class="swi"><svg class="rq" viewBox="0 0 41 41" shape-rendering="crispEdges" role="img" aria-label="Map QR code"><rect width="41" height="41" fill="#f6f0e2"/><path d="M2 2h7v1h-7zM10 2h5v1h-5zM16 2h1v1h-1zM19 2h1v1h-1zM21 2h3v1h-3zM29 2h2v1h-2zM32 2h7v1h-7zM2 3h1v1h-1zM8 3h1v1h-1zM13 3h1v1h-1zM16 3h2v1h-2zM20 3h2v1h-2zM23 3h2v1h-2zM32 3h1v1h-1zM38 3h1v1h-1zM2 4h1v1h-1zM4 4h3v1h-3zM8 4h1v1h-1zM11 4h4v1h-4zM16 4h5v1h-5zM23 4h1v1h-1zM28 4h2v1h-2zM32 4h1v1h-1zM34 4h3v1h-3zM38 4h1v1h-1zM2 5h1v1h-1zM4 5h3v1h-3zM8 5h1v1h-1zM10 5h1v1h-1zM13 5h1v1h-1zM16 5h2v1h-2zM20 5h1v1h-1zM26 5h3v1h-3zM30 5h1v1h-1zM32 5h1v1h-1zM34 5h3v1h-3zM38 5h1v1h-1zM2 6h1v1h-1zM4 6h3v1h-3zM8 6h1v1h-1zM10 6h2v1h-2zM13 6h4v1h-4zM19 6h2v1h-2zM24 6h7v1h-7zM32 6h1v1h-1zM34 6h3v1h-3zM38 6h1v1h-1zM2 7h1v1h-1zM8 7h1v1h-1zM10 7h1v1h-1zM12 7h3v1h-3zM17 7h3v1h-3zM21 7h1v1h-1zM23 7h2v1h-2zM27 7h1v1h-1zM30 7h1v1h-1zM32 7h1v1h-1zM38 7h1v1h-1zM2 8h7v1h-7zM10 8h1v1h-1zM12 8h1v1h-1zM14 8h1v1h-1zM16 8h1v1h-1zM18 8h1v1h-1zM20 8h1v1h-1zM22 8h1v1h-1zM24 8h1v1h-1zM26 8h1v1h-1zM28 8h1v1h-1zM30 8h1v1h-1zM32 8h7v1h-7zM10 9h2v1h-2zM13 9h2v1h-2zM16 9h2v1h-2zM23 9h1v1h-1zM26 9h1v1h-1zM28 9h1v1h-1zM2 10h1v1h-1zM6 10h1v1h-1zM8 10h4v1h-4zM17 10h2v1h-2zM21 10h2v1h-2zM24 10h3v1h-3zM29 10h1v1h-1zM31 10h5v1h-5zM38 10h1v1h-1zM2 11h5v1h-5zM9 11h1v1h-1zM14 11h1v1h-1zM19 11h3v1h-3zM25 11h7v1h-7zM34 11h2v1h-2zM37 11h1v1h-1zM3 12h2v1h-2zM7 12h2v1h-2zM10 12h1v1h-1zM12 12h1v1h-1zM14 12h2v1h-2zM17 12h1v1h-1zM20 12h2v1h-2zM23 12h8v1h-8zM32 12h4v1h-4zM4 13h3v1h-3zM10 13h1v1h-1zM13 13h3v1h-3zM17 13h3v1h-3zM21 13h3v1h-3zM25 13h2v1h-2zM28 13h1v1h-1zM30 13h1v1h-1zM33 13h2v1h-2zM36 13h2v1h-2zM2 14h1v1h-1zM7 14h3v1h-3zM14 14h3v1h-3zM19 14h2v1h-2zM22 14h2v1h-2zM26 14h1v1h-1zM31 14h3v1h-3zM36 14h3v1h-3zM2 15h2v1h-2zM5 15h1v1h-1zM7 15h1v1h-1zM9 15h1v1h-1zM11 15h2v1h-2zM14 15h4v1h-4zM20 15h1v1h-1zM24 15h7v1h-7zM34 15h2v1h-2zM3 16h1v1h-1zM5 16h2v1h-2zM8 16h1v1h-1zM10 16h2v1h-2zM15 16h1v1h-1zM17 16h1v1h-1zM19 16h1v1h-1zM23 16h4v1h-4zM28 16h2v1h-2zM33 16h4v1h-4zM2 17h3v1h-3zM7 17h1v1h-1zM10 17h2v1h-2zM14 17h1v1h-1zM16 17h1v1h-1zM18 17h3v1h-3zM22 17h2v1h-2zM25 17h2v1h-2zM28 17h1v1h-1zM33 17h2v1h-2zM36 17h1v1h-1zM38 17h1v1h-1zM4 18h2v1h-2zM7 18h3v1h-3zM13 18h1v1h-1zM15 18h2v1h-2zM20 18h2v1h-2zM25 18h2v1h-2zM28 18h1v1h-1zM31 18h3v1h-3zM35 18h3v1h-3zM3 19h1v1h-1zM5 19h3v1h-3zM9 19h1v1h-1zM12 19h2v1h-2zM18 19h2v1h-2zM21 19h3v1h-3zM25 19h1v1h-1zM28 19h1v1h-1zM30 19h1v1h-1zM34 19h2v1h-2zM37 19h1v1h-1zM2 20h1v1h-1zM4 20h2v1h-2zM7 20h3v1h-3zM12 20h1v1h-1zM18 20h1v1h-1zM22 20h2v1h-2zM25 20h2v1h-2zM28 20h2v1h-2zM31 20h1v1h-1zM35 20h1v1h-1zM2 21h2v1h-2zM5 21h3v1h-3zM9 21h1v1h-1zM11 21h2v1h-2zM14 21h1v1h-1zM19 21h2v1h-2zM23 21h1v1h-1zM26 21h1v1h-1zM30 21h1v1h-1zM33 21h2v1h-2zM36 21h2v1h-2zM4 22h1v1h-1zM6 22h5v1h-5zM13 22h1v1h-1zM15 22h1v1h-1zM17 22h2v1h-2zM21 22h1v1h-1zM24 22h1v1h-1zM26 22h1v1h-1zM29 22h1v1h-1zM31 22h3v1h-3zM36 22h1v1h-1zM2 23h3v1h-3zM6 23h1v1h-1zM11 23h5v1h-5zM17 23h4v1h-4zM25 23h1v1h-1zM28 23h4v1h-4zM33 23h2v1h-2zM2 24h7v1h-7zM10 24h1v1h-1zM12 24h6v1h-6zM20 24h1v1h-1zM23 24h5v1h-5zM29 24h2v1h-2zM32 24h5v1h-5zM2 25h1v1h-1zM5 25h1v1h-1zM7 25h1v1h-1zM9 25h4v1h-4zM17 25h2v1h-2zM21 25h4v1h-4zM26 25h1v1h-1zM28 25h1v1h-1zM31 25h4v1h-4zM36 25h1v1h-1zM38 25h1v1h-1zM3 26h1v1h-1zM5 26h1v1h-1zM8 26h3v1h-3zM12 26h5v1h-5zM18 26h1v1h-1zM22 26h1v1h-1zM25 26h3v1h-3zM29 26h1v1h-1zM31 26h6v1h-6zM38 26h1v1h-1zM2 27h2v1h-2zM6 27h1v1h-1zM9 27h1v1h-1zM15 27h2v1h-2zM19 27h3v1h-3zM23 27h1v1h-1zM25 27h1v1h-1zM27 27h1v1h-1zM29 27h1v1h-1zM34 27h2v1h-2zM5 28h1v1h-1zM8 28h1v1h-1zM11 28h4v1h-4zM16 28h2v1h-2zM19 28h3v1h-3zM23 28h1v1h-1zM25 28h1v1h-1zM28 28h2v1h-2zM31 28h1v1h-1zM33 28h2v1h-2zM36 28h1v1h-1zM4 29h1v1h-1zM6 29h1v1h-1zM9 29h2v1h-2zM12 29h1v1h-1zM14 29h1v1h-1zM16 29h8v1h-8zM25 29h2v1h-2zM28 29h2v1h-2zM31 29h1v1h-1zM34 29h1v1h-1zM36 29h1v1h-1zM2 30h5v1h-5zM8 30h3v1h-3zM14 30h3v1h-3zM19 30h1v1h-1zM22 30h3v1h-3zM26 30h1v1h-1zM28 30h1v1h-1zM30 30h5v1h-5zM36 30h3v1h-3zM10 31h2v1h-2zM14 31h1v1h-1zM16 31h3v1h-3zM20 31h1v1h-1zM23 31h1v1h-1zM25 31h1v1h-1zM27 31h2v1h-2zM30 31h1v1h-1zM34 31h1v1h-1zM38 31h1v1h-1zM2 32h7v1h-7zM10 32h5v1h-5zM17 32h1v1h-1zM19 32h1v1h-1zM22 32h1v1h-1zM25 32h3v1h-3zM30 32h1v1h-1zM32 32h1v1h-1zM34 32h1v1h-1zM2 33h1v1h-1zM8 33h1v1h-1zM12 33h1v1h-1zM17 33h1v1h-1zM19 33h2v1h-2zM22 33h1v1h-1zM24 33h1v1h-1zM29 33h2v1h-2zM34 33h3v1h-3zM38 33h1v1h-1zM2 34h1v1h-1zM4 34h3v1h-3zM8 34h1v1h-1zM10 34h2v1h-2zM13 34h2v1h-2zM17 34h1v1h-1zM20 34h2v1h-2zM24 34h1v1h-1zM26 34h1v1h-1zM30 34h7v1h-7zM2 35h1v1h-1zM4 35h3v1h-3zM8 35h1v1h-1zM13 35h4v1h-4zM18 35h1v1h-1zM21 35h3v1h-3zM25 35h1v1h-1zM28 35h6v1h-6zM35 35h1v1h-1zM38 35h1v1h-1zM2 36h1v1h-1zM4 36h3v1h-3zM8 36h1v1h-1zM14 36h1v1h-1zM18 36h2v1h-2zM22 36h1v1h-1zM25 36h6v1h-6zM32 36h1v1h-1zM36 36h1v1h-1zM2 37h1v1h-1zM8 37h1v1h-1zM11 37h1v1h-1zM13 37h2v1h-2zM19 37h2v1h-2zM23 37h1v1h-1zM25 37h1v1h-1zM29 37h1v1h-1zM34 37h4v1h-4zM2 38h7v1h-7zM10 38h1v1h-1zM15 38h1v1h-1zM17 38h1v1h-1zM19 38h1v1h-1zM21 38h1v1h-1zM23 38h4v1h-4zM29 38h1v1h-1zM31 38h1v1h-1zM33 38h1v1h-1zM36 38h3v1h-3z" fill="#1f3d2b"/></svg><div class="swt"><svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#f2c464" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 11h2a2 2 0 0 1 0 4h-2"/><path d="M8 3c0 2 2 2 2 4M12 3c0 2 2 2 2 4"/></svg><b>Mountain Mama’s</b><span>Cozy coffee lounge: lattes, pastries &amp; fresh bites</span></div></div></div><div><div class="osub">Dessert <em>· scan for directions &amp; hours</em></div><div class="swi"><svg class="rq" viewBox="0 0 37 37" shape-rendering="crispEdges" role="img" aria-label="Map QR code"><rect width="37" height="37" fill="#f6f0e2"/><path d="M2 2h7v1h-7zM13 2h3v1h-3zM19 2h2v1h-2zM23 2h2v1h-2zM28 2h7v1h-7zM2 3h1v1h-1zM8 3h1v1h-1zM10 3h3v1h-3zM19 3h2v1h-2zM22 3h2v1h-2zM26 3h1v1h-1zM28 3h1v1h-1zM34 3h1v1h-1zM2 4h1v1h-1zM4 4h3v1h-3zM8 4h1v1h-1zM10 4h4v1h-4zM17 4h2v1h-2zM20 4h2v1h-2zM23 4h1v1h-1zM25 4h1v1h-1zM28 4h1v1h-1zM30 4h3v1h-3zM34 4h1v1h-1zM2 5h1v1h-1zM4 5h3v1h-3zM8 5h1v1h-1zM10 5h1v1h-1zM13 5h1v1h-1zM16 5h4v1h-4zM23 5h1v1h-1zM25 5h1v1h-1zM28 5h1v1h-1zM30 5h3v1h-3zM34 5h1v1h-1zM2 6h1v1h-1zM4 6h3v1h-3zM8 6h1v1h-1zM11 6h4v1h-4zM17 6h1v1h-1zM19 6h2v1h-2zM22 6h4v1h-4zM28 6h1v1h-1zM30 6h3v1h-3zM34 6h1v1h-1zM2 7h1v1h-1zM8 7h1v1h-1zM13 7h1v1h-1zM16 7h1v1h-1zM18 7h2v1h-2zM22 7h3v1h-3zM28 7h1v1h-1zM34 7h1v1h-1zM2 8h7v1h-7zM10 8h1v1h-1zM12 8h1v1h-1zM14 8h1v1h-1zM16 8h1v1h-1zM18 8h1v1h-1zM20 8h1v1h-1zM22 8h1v1h-1zM24 8h1v1h-1zM26 8h1v1h-1zM28 8h7v1h-7zM10 9h1v1h-1zM12 9h3v1h-3zM16 9h1v1h-1zM21 9h1v1h-1zM24 9h1v1h-1zM2 10h1v1h-1zM8 10h1v1h-1zM10 10h1v1h-1zM12 10h6v1h-6zM19 10h1v1h-1zM21 10h1v1h-1zM24 10h1v1h-1zM26 10h3v1h-3zM31 10h3v1h-3zM2 11h1v1h-1zM4 11h2v1h-2zM7 11h1v1h-1zM10 11h1v1h-1zM15 11h3v1h-3zM19 11h3v1h-3zM23 11h4v1h-4zM30 11h3v1h-3zM3 12h2v1h-2zM6 12h1v1h-1zM8 12h3v1h-3zM12 12h2v1h-2zM15 12h3v1h-3zM20 12h1v1h-1zM23 12h1v1h-1zM30 12h1v1h-1zM32 12h2v1h-2zM2 13h3v1h-3zM6 13h1v1h-1zM9 13h2v1h-2zM12 13h1v1h-1zM15 13h1v1h-1zM17 13h1v1h-1zM21 13h2v1h-2zM24 13h9v1h-9zM34 13h1v1h-1zM4 14h2v1h-2zM7 14h3v1h-3zM11 14h2v1h-2zM14 14h2v1h-2zM17 14h2v1h-2zM22 14h1v1h-1zM24 14h3v1h-3zM28 14h3v1h-3zM33 14h2v1h-2zM2 15h1v1h-1zM6 15h1v1h-1zM10 15h2v1h-2zM14 15h1v1h-1zM18 15h4v1h-4zM23 15h1v1h-1zM25 15h1v1h-1zM27 15h3v1h-3zM33 15h2v1h-2zM6 16h7v1h-7zM14 16h1v1h-1zM17 16h2v1h-2zM22 16h1v1h-1zM24 16h1v1h-1zM27 16h2v1h-2zM30 16h4v1h-4zM5 17h3v1h-3zM10 17h1v1h-1zM12 17h4v1h-4zM17 17h1v1h-1zM27 17h1v1h-1zM31 17h2v1h-2zM34 17h1v1h-1zM3 18h1v1h-1zM5 18h4v1h-4zM10 18h2v1h-2zM13 18h2v1h-2zM16 18h2v1h-2zM19 18h2v1h-2zM24 18h2v1h-2zM27 18h1v1h-1zM29 18h2v1h-2zM34 18h1v1h-1zM6 19h2v1h-2zM9 19h1v1h-1zM11 19h1v1h-1zM16 19h1v1h-1zM18 19h1v1h-1zM20 19h2v1h-2zM23 19h1v1h-1zM25 19h1v1h-1zM28 19h1v1h-1zM31 19h3v1h-3zM3 20h1v1h-1zM8 20h1v1h-1zM10 20h2v1h-2zM14 20h2v1h-2zM17 20h1v1h-1zM19 20h1v1h-1zM21 20h1v1h-1zM24 20h6v1h-6zM31 20h2v1h-2zM34 20h1v1h-1zM2 21h3v1h-3zM6 21h2v1h-2zM12 21h1v1h-1zM14 21h2v1h-2zM18 21h1v1h-1zM20 21h1v1h-1zM22 21h1v1h-1zM24 21h1v1h-1zM26 21h1v1h-1zM28 21h1v1h-1zM30 21h5v1h-5zM5 22h1v1h-1zM8 22h2v1h-2zM11 22h1v1h-1zM14 22h2v1h-2zM19 22h1v1h-1zM23 22h2v1h-2zM26 22h2v1h-2zM29 22h3v1h-3zM34 22h1v1h-1zM2 23h2v1h-2zM6 23h2v1h-2zM10 23h1v1h-1zM13 23h2v1h-2zM16 23h1v1h-1zM19 23h3v1h-3zM23 23h3v1h-3zM30 23h3v1h-3zM2 24h1v1h-1zM5 24h4v1h-4zM13 24h7v1h-7zM22 24h1v1h-1zM24 24h1v1h-1zM27 24h2v1h-2zM32 24h2v1h-2zM2 25h1v1h-1zM5 25h2v1h-2zM10 25h1v1h-1zM15 25h3v1h-3zM22 25h1v1h-1zM24 25h1v1h-1zM26 25h2v1h-2zM29 25h1v1h-1zM31 25h2v1h-2zM2 26h3v1h-3zM8 26h2v1h-2zM11 26h2v1h-2zM16 26h1v1h-1zM20 26h3v1h-3zM25 26h7v1h-7zM10 27h2v1h-2zM13 27h1v1h-1zM17 27h1v1h-1zM21 27h2v1h-2zM25 27h2v1h-2zM30 27h1v1h-1zM32 27h1v1h-1zM34 27h1v1h-1zM2 28h7v1h-7zM11 28h3v1h-3zM15 28h1v1h-1zM17 28h3v1h-3zM25 28h2v1h-2zM28 28h1v1h-1zM30 28h1v1h-1zM32 28h1v1h-1zM2 29h1v1h-1zM8 29h1v1h-1zM11 29h3v1h-3zM15 29h2v1h-2zM18 29h1v1h-1zM24 29h3v1h-3zM30 29h5v1h-5zM2 30h1v1h-1zM4 30h3v1h-3zM8 30h1v1h-1zM13 30h2v1h-2zM16 30h2v1h-2zM19 30h1v1h-1zM21 30h2v1h-2zM24 30h1v1h-1zM26 30h6v1h-6zM33 30h1v1h-1zM2 31h1v1h-1zM4 31h3v1h-3zM8 31h1v1h-1zM13 31h1v1h-1zM15 31h1v1h-1zM17 31h1v1h-1zM19 31h4v1h-4zM25 31h3v1h-3zM29 31h6v1h-6zM2 32h1v1h-1zM4 32h3v1h-3zM8 32h1v1h-1zM11 32h1v1h-1zM15 32h1v1h-1zM17 32h1v1h-1zM21 32h2v1h-2zM25 32h3v1h-3zM29 32h2v1h-2zM33 32h2v1h-2zM2 33h1v1h-1zM8 33h1v1h-1zM13 33h4v1h-4zM18 33h1v1h-1zM22 33h1v1h-1zM24 33h1v1h-1zM27 33h1v1h-1zM29 33h4v1h-4zM2 34h7v1h-7zM10 34h3v1h-3zM16 34h4v1h-4zM21 34h1v1h-1zM24 34h4v1h-4zM29 34h1v1h-1zM33 34h1v1h-1z" fill="#1f3d2b"/></svg><div class="swt"><svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#f2c464" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 11l5 10 5-10z"/><path d="M6 11a6 6 0 1 1 12 0z"/></svg><b>Blue Ridge Creamery</b><span>Ice cream shop: 36 flavors, waffle cones, sundaes &amp; shakes</span></div></div></div></div>
    </div>
    """
def add_sweets(s):
    if SWEETS_MARK in s:
        return s
    a = s.index('<button data-p="1">')
    a = s.index('</button>', a) + 9
    s = s[:a] + SWEETS_BTN + s[a:]
    b = s.index('<h2>Get outside</h2>')
    b = s.rindex('<div class="pane">', 0, b)
    s = s[:b] + SWEETS_PANE + s[b:]
    assert s.count('</body>') == 1
    return s.replace('</body>', SWEETS_CSS + '</body>')

def updates(s):
    s = re.sub(r'\$20(?!\d)', '$10', s)          # Share & get $10 (was $20)
    # Dec 25, 2026: "Happy Holidays" capitalized, and its i wears an ornament instead of a dot
    s = re.sub(r"(?i)happy holidays from all of us(?!!)", 'Happy Holidays from all of us!', s)
    # replace the first version of the dots (one ornament on Holidays only) with v2
    s = re.sub(r'<style>/\* holiday-ornament-i:.*?</script>\n', '', s, flags=re.S)
    # Dec 25, 2026: amenity names capitalized
    for a, b in (('Pickleball, hoops &amp; putting', 'Pickleball, Hoops &amp; Putting'),
                 ('Hoops, creek &amp; games', 'Hoops, Creek &amp; Games'), ('<div>Hot tub<span>', '<div>Hot Tub<span>')):
        s = s.replace(a, b)
    s = add_review(s)
    s = add_followup(s)
    s = checkout_site_qr(s)
    s = add_polish(s)
    s = add_amen(s)
    s = add_netqr(s)
    s = add_sound(s)
    s = add_birds(s)
    s = add_deer(s)
    s = no_creek(s)
    s = add_sweets(s)
    s = fix_santa(s)
    if ORN_MARK not in s:
        assert s.count('</body>') == 1
        s = s.replace('</body>', ORN + '</body>')
    end = s.index('</div>', s.index('<b>Need anything?</b><span>Scan to text')) + 6
    start = s.rindex('<div class="txq">', 0, end)
    return s[:start] + HELP + s[end:]

# ===== bedroom lists per cabin (Dec 24, 2026) =====
# The bedroom page had Windy's Eat & drink / Get outside lists at both cabins. Copy those two panes from the
# living-room page, which marks each cabin's own places with data-cabin (Papa John's / Kenny's, Mineral Springs /
# Fightingtown Creek, Curtis Switch / Long Creek Falls, Bigfoot / Rail Bikes); the page hides the other cabin's items.
def _lists(s):
    a = s.index('<h2 class="vh">Eat &amp; drink</h2>')
    a = s.rindex('<div class="pane">', 0, a)
    b = s.index('<h2>Get outside</h2>', a)
    b = s.index('<div class="pane', b + 1)
    return a, b

def bedroom_lists(light, full):
    # a TV has no viewer setting to respect; Cog may report "reduced motion", which stopped every animation (Dec 25, 2026)
    light = re.sub(r'@media\s*\(prefers-reduced-motion:\s*reduce\)\{[^{}]*\{[^{}]*\}\}', '', light)
    if "Kenny's Pizza" in light:
        return light
    fa, fb = _lists(full)
    la, lb = _lists(light)
    return light[:la] + full[fa:fb] + light[lb:]

if __name__ == '__main__':
    live = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live')
    done = {}
    for name, fn in (('full.html', lighter), ('light.html', lighter_bedroom)):
        p = os.path.join(live, name)
        s = updates(fn(open(p, encoding='utf-8', newline='').read()))
        if name == 'light.html':
            s = bedroom_lists(s, done['full.html'])
        done[name] = s
        open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok')
