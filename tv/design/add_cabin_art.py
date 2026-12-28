"""Cartoon cabin behind the "text Jessica" QR on the Wi-Fi & check-out page (living-room TV).
Run LAST, after build_live.py:  cd tv/design && python3 add_cabin_art.py   (safe to run twice)
Windy Valley approved by Christian Dec 27, 2026. Brookwood: option 3, Creekside (opt3), chosen by Christian Dec 27, 2026."""
import re
from windy_cabin_art import svg
from brookwood_cabin_art import opt3
import sys
for F in ['../live/full.html','../live/light.html']:
  s=open(F,encoding='utf8').read()
  s=re.sub(r'[ \t]*<!--cabart-->.*?<!--/cabart-->\n?','',s,flags=re.S)
  h='<h2>Wi-Fi &amp; check-out</h2>'
  assert s.count(h)==1 and s.count('</body>')==1
  art=svg('120 70 1038 802','class="cabart" data-cabin="windy"').replace('id="cb','id="wcab').replace('url(#cb','url(#wcab').replace('id="fl"','id="wcabfl"').replace('url(#fl)','url(#wcabfl)')
  art+=opt3().replace('class="cabart"','class="cabart" data-cabin="brook"',1)
  s=s.replace(h,'<!--cabart-->'+art+'<!--/cabart-->\n'+h)
  css='''<!--cabart--><style>
  .cabart{position:absolute;right:-40px;top:-34px;width:540px;height:calc(100% + 68px);border-radius:0 28px 28px 0;-webkit-mask:linear-gradient(90deg,transparent 0,#000 11%);mask:linear-gradient(90deg,transparent 0,#000 11%)}
  .wifi{position:relative}.wifi .txq svg.rq{box-shadow:0 0 0 5px #2a1a12,0 10px 22px rgba(0,0,0,.45)}
  .wifi .txq b,.wifi .txq span{opacity:1;text-shadow:0 2px 5px rgba(0,0,0,.65)}
  </style><!--/cabart-->
  '''
  s=s.replace('</body>',css+'</body>')
  open(F,'w',encoding='utf8').write(s)
