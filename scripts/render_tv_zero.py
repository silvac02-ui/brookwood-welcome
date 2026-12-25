#!/usr/bin/env python3
"""Pictures of the bedroom TV page for the Pi Zero 2 W (415 MB of memory is too little to run the page itself).
For each cabin, loads tv/live/light.html at 1920x1080 and saves one JPEG per menu item:
tv/zero/<cabin>-<n>.jpg plus tv/zero/<cabin>.json {"n": count, "made": time}. tv/live/zero.html shows them."""
import json, time, datetime, zoneinfo, threading, functools, http.server, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent.parent
out = root / 'tv' / 'zero'; out.mkdir(parents=True, exist_ok=True)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(
    http.server.SimpleHTTPRequestHandler, directory=str(root)))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
local = f'http://127.0.0.1:{srv.server_port}/'
SITE = 'https://silvac02-ui.github.io/brookwood-welcome/'
ok = True
import os
TEST_WX = os.environ.get('TEST_WX')   # only for testing without internet
with sync_playwright() as p:
    b = p.chromium.launch()
    for cab in ('brookwood', 'windy'):
        ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1,
                            timezone_id='America/New_York', locale='en-US')
        pg = ctx.new_page()
        # this repo's own files (guests.json, events.json) come from this checkout, not the last published site
        def mine(r):
            f = root / r.request.url[len(SITE):].split('?')[0]
            return r.fulfill(path=str(f)) if f.is_file() else r.continue_()
        pg.route(lambda u: u.startswith(SITE), mine)
        if TEST_WX: pg.route(lambda u: 'open-meteo' in u, lambda r: r.fulfill(body=TEST_WX, content_type='application/json'))
        pg.goto(local + f'tv/live/light.html?cabin={cab}&t={time.time():.0f}', wait_until='load', timeout=90000)
        pg.wait_for_timeout(4000)
        n = pg.evaluate("document.querySelectorAll('#menu button').length")
        for i in range(n):
            pg.evaluate(f"document.querySelectorAll('#menu button')[{i}].click()"); pg.wait_for_timeout(1200)
            f = out / f'{cab}-{i}.jpg'
            pg.screenshot(path=str(f), type='jpeg', quality=82)
            ok = ok and f.stat().st_size > 30000
        made = datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York')).isoformat(timespec='seconds')
        (out / f'{cab}.json').write_text(json.dumps({'n': n, 'made': made}))
        print(cab, n, 'pictures')
        ctx.close()
    b.close()
sys.exit(0 if ok else 1)
