"""Lighter graphics for the Pi 5 (1 GB) living-room page, after Chromium ran out of memory (Dec 24, 2026).
Runs LAST. build_live.py calls lighter() for full.html; or run this file to update tv/live/full.html in place.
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

if __name__ == '__main__':
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live', 'full.html')
    s = open(p, encoding='utf-8', newline='').read()
    open(p, 'w', encoding='utf-8', newline='').write(lighter(s))
    print('ok')
