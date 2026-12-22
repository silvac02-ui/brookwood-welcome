#!/usr/bin/env python3
"""Make the e-paper pictures in the cloud (GitHub Actions), so the Pi Zero never has to run a browser.
Writes sign.png (Brookwood) and windy-welcome/sign.png at 1440x2560, published with the site.
The Pi downloads <page>/sign.png and pushes it to the screen."""
import sys, time, threading, functools, http.server
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent.parent
pages = [('', root / 'sign.png'),                              # Brookwood
         ('windy-welcome/', root / 'windy-welcome' / 'sign.png')]  # Windy Valley
# serve the site locally so the pages can load their guests.json like on GitHub Pages
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(
    http.server.SimpleHTTPRequestHandler, directory=str(root)))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{srv.server_port}/'
ok = True
with sync_playwright() as p:
    b = p.chromium.launch()
    for path, out in pages:
        # guest/date logic on the page uses the browser clock: use cabin time, not the runner's UTC
        ctx = b.new_context(viewport={'width': 1440, 'height': 2560}, device_scale_factor=1,
                            timezone_id='America/New_York', locale='en-US')
        pg = ctx.new_page()
        pg.goto(base + path + f'?t={time.time():.0f}', wait_until='load', timeout=90000)
        try:
            pg.wait_for_selector('#wx.on', timeout=30000)
            print(out.relative_to(root), 'weather loaded')
        except Exception:
            print(out.relative_to(root), 'weather did not load in 30s; using page without it')
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(out))
        # when this picture was made, so the Pi can tell a picture made before the 10:00 guest switch
        import json, datetime, zoneinfo
        (out.parent / 'sign-info.json').write_text(json.dumps({'made': datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York')).isoformat(timespec='seconds')}))
        ok = ok and out.stat().st_size > 50000
        ctx.close()
    b.close()
sys.exit(0 if ok else 1)
