#!/usr/bin/env python3
"""Turn a fresh screenshot into the PNG + content.json the Samsung e-paper downloads.

Usage: make_manifest.py SCREENSHOT WWW_DIR BASE_URL ROTATE
Exit 0: new picture ready to push.  Exit 3: same picture as last time (skip push).

Manifest format: reverse-engineered by fayep/Joyous, confirmed on an EM32DX by
lexdoudkin/frontpage (PROTOCOL.md). Every detail matters:
  - PNG only; file_size is a STRING; duration is the magic 91326
  - file_name must change on every push (we use a hash of the image)
  - every "/" must be escaped as "\\/"
"""
import hashlib, json, os, sys, glob, datetime
from PIL import Image

shot, www, base, rotate = sys.argv[1], sys.argv[2], sys.argv[3].rstrip('/'), int(sys.argv[4] or 0)
W, H = 1440, 2560

img = Image.open(shot).convert('RGB')
if img.size != (W, H):
    # headless Chrome can be off by a few pixels; fit exactly
    img = img.resize((W, H), Image.LANCZOS)
if rotate:
    img = img.rotate(-rotate, expand=True)   # clockwise degrees

os.makedirs(www, exist_ok=True)
tmp = os.path.join(www, '_new.png')
img.save(tmp, 'PNG', optimize=True)
data = open(tmp, 'rb').read()
hid = 'windy-' + hashlib.sha256(data).hexdigest()[:16].upper()   # same picture -> same hid
cid = hid + '-' + datetime.datetime.now().strftime('%m%d%H%M%S')  # unique per send

last = os.path.join(www, 'last_id')
if os.path.exists(last) and open(last).read().strip() == hid:
    os.remove(tmp)
    print('unchanged', hid)
    sys.exit(3)

for old in glob.glob(os.path.join(www, 'windy-*.png')):
    os.remove(old)
os.rename(tmp, os.path.join(www, cid + '.png'))

manifest = {
    'schedule': [{
        'start_date': '1970-01-01',
        'stop_date': '2999-12-31',
        'start_time': '00:00:00',
        'contents': [{
            'image_url': f'{base}/{cid}.png',
            'file_id': cid,
            'file_path': f'/home/owner/content/Downloads/vxtplayer/epaper/mobile/contents/{cid}/{cid}.png',
            'duration': 91326,
            'file_size': str(len(data)),
            'file_name': f'{cid}.png',
        }],
    }],
    'name': 'windy-welcome',
    'version': 1,
    'create_time': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    'id': cid,
    'program_id': 'com.samsung.ios.ePaper',
    'content_type': 'ImageContent',
    'deploy_type': 'MOBILE',
}
with open(os.path.join(www, 'content.json'), 'w') as f:
    f.write(json.dumps(manifest).replace('/', '\\/'))
print('ready', cid)
