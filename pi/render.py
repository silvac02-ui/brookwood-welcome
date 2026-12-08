#!/usr/bin/env python3
"""Screenshot the welcome page at 1440x2560, waiting for the live weather to load.
Usage: render.py URL OUT.png CHROMIUM_PATH"""
import sys
from playwright.sync_api import sync_playwright

url, out, chrome = sys.argv[1], sys.argv[2], sys.argv[3]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome, args=['--no-sandbox', '--disable-gpu'])
    pg = b.new_page(viewport={'width': 1440, 'height': 2560}, device_scale_factor=1)
    try:
        pg.goto(url, wait_until='domcontentloaded', timeout=90000)
    except Exception as e:
        print('page slow to load, continuing:', str(e).splitlines()[0])
    try:
        pg.wait_for_selector('#wx.on', timeout=30000)   # weather box appears once data arrives
        print('weather loaded')
    except Exception:
        print('weather did not load in 30s; using page without it')
    pg.wait_for_timeout(1500)                            # let fonts and layout settle
    pg.screenshot(path=out)
    b.close()
