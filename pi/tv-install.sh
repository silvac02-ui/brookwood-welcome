#!/bin/bash
# Cabin TV welcome screen installer (Raspberry Pi 5 living rooms + Pi Zero 2 W bedrooms).
# Run on the Pi:  curl -fsSL https://raw.githubusercontent.com/silvac02-ui/brookwood-welcome/main/pi/tv-install.sh | sudo bash
# The hostname decides everything:  windy-... / brookwood-...  = which cabin;  "living" or "basement" in the name = full design (Pi 5).
set -euo pipefail
[ "$(id -u)" = 0 ] || { echo "Please run with sudo"; exit 1; }
U="${SUDO_USER:-$(getent passwd 1000 | cut -d: -f1)}"; H="$(getent passwd "$U" | cut -d: -f6)"
HOST="$(hostname)"; low="${HOST,,}"
# only TV Pis (names like windy-tv-master); never the e-paper sign Pis (windy-welcome, Brookwood-welcome)
[[ "$low" == *-tv-* ]] || { echo "This Pi is '$HOST', not a TV Pi (its name has no -tv-). Nothing changed."; exit 1; }
case "$low" in brookwood*) CAB=brookwood ;; windy*) CAB=windy ;; *) echo "Hostname '$HOST' must start with windy or brookwood"; exit 1 ;; esac
if [[ "$low" == *living* || "$low" == *basement* ]]; then PAGE=full; else PAGE=light; fi
URL="https://silvac02-ui.github.io/brookwood-welcome/tv/live/${PAGE}.html?cabin=${CAB}"
echo "== $HOST: cabin=$CAB design=$PAGE user=$U"
echo "   $URL"

echo "== Installing (a few minutes)"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
CHROME=chromium; apt-cache show chromium >/dev/null 2>&1 || CHROME=chromium-browser
ZERO=no; [ "$(awk '/MemTotal/{print $2}' /proc/meminfo)" -lt 900000 ] && ZERO=yes
# Pi Zero 2 W: Chromium never managed a page in 415 MB. Cog (WPE WebKit, made for small kiosk screens) runs the real
# bedroom page fine (tested on Brookwood-tv-master Dec 25, 2026), drawing straight to the TV with no desktop.
if [ "$ZERO" = yes ]; then apt-get install -y -qq cog v4l-utils python3-evdev curl gstreamer1.0-plugins-base gstreamer1.0-plugins-good gstreamer1.0-alsa >/dev/null
else apt-get install -y -qq "$CHROME" v4l-utils python3-evdev >/dev/null; fi
DESKTOP=no; [ -e /usr/bin/labwc ] || [ -e /usr/bin/wayfire ] && DESKTOP=yes
# Under 1 GB of RAM (Pi Zero 2 W): never run the desktop, even if the card has it. The desktop eats memory and
# Raspberry Pi's chromium launcher stops on an "under 1GB of RAM" question that a TV can't answer.
MEMKB="$(awk '/MemTotal/{print $2}' /proc/meminfo)"
if [ "$MEMKB" -lt 900000 ] && [ "$DESKTOP" = yes ]; then
  echo "== Small Pi (${MEMKB} kB): turning the desktop off, the welcome screen runs on its own"
  DESKTOP=no; systemctl set-default multi-user.target >/dev/null 2>&1 || true
  sed -i '/cabin-tv/d' "$H/.config/labwc/autostart" 2>/dev/null || true
fi
[ "$DESKTOP" = no ] && [ "$ZERO" = no ] && apt-get install -y -qq cage seatd >/dev/null
CBIN="$(command -v chromium || command -v chromium-browser || true)"
# skip the launcher's RAM question: start the real browser directly
[ "$MEMKB" -lt 900000 ] && for b in /usr/lib/chromium/chromium /usr/lib/chromium-browser/chromium-browser; do [ -x "$b" ] && CBIN="$b" && break; done || true
FLAGS="--kiosk --noerrdialogs --disable-infobars --incognito --password-store=basic --no-first-run --disable-session-crashed-bubble --disable-features=Translate --autoplay-policy=no-user-gesture-required --check-for-update-interval=31536000"
[ "$PAGE" != full ] && FLAGS="$FLAGS --disable-smooth-scrolling --renderer-process-limit=1"

# screen never blanks
raspi-config nonint do_blanking 1 2>/dev/null || true

if [ "$DESKTOP" = yes ]; then
  echo "== Desktop: log in by itself and start the welcome screen full screen"
  raspi-config nonint do_boot_behaviour B4 2>/dev/null || true
  install -d -o "$U" -g "$U" "$H/.config/labwc"
  AS="$H/.config/labwc/autostart"; touch "$AS"; sed -i '/cabin-tv/d' "$AS"
  # 1080p, not 4K: a quarter of the pixels, so the 1 GB Pi doesn't run out of memory
  echo "for o in HDMI-A-1 HDMI-A-2; do wlr-randr --output \$o --mode 1920x1080 2>/dev/null; done  # cabin-tv" >> "$AS"
  echo "$CBIN $FLAGS --ozone-platform=wayland '$URL' &  # cabin-tv" >> "$AS"; chown "$U:$U" "$AS"
  if [ -f "$H/.config/wayfire.ini" ]; then sed -i '/cabin-tv/d' "$H/.config/wayfire.ini"
    grep -q '^\[autostart\]' "$H/.config/wayfire.ini" || printf '\n[autostart]\n' >> "$H/.config/wayfire.ini"
    sed -i "/^\[autostart\]/a cabintv = $CBIN $FLAGS '$URL'  # cabin-tv" "$H/.config/wayfire.ini"; fi
elif [ "$ZERO" = yes ]; then
  echo "== Pi Zero: the live welcome page in Cog, full screen on the TV (no desktop, no Chromium)"
  systemctl stop cabin-tv 2>/dev/null || true; pkill -x fbi 2>/dev/null || true
  rm -f /usr/local/bin/cabin-tv-zero.sh
  cat > /etc/systemd/system/cabin-tv.service <<UNIT
[Unit]
Description=Cabin TV welcome screen (Pi Zero, Cog)
After=network-online.target
Wants=network-online.target
[Service]
ExecStartPre=/bin/sh -c 'for i in \$(seq 30); do getent hosts silvac02-ui.github.io >/dev/null && exit 0; sleep 2; done; exit 0'
# the Zero has no clock battery: wait for the real time, then drop Cog's saved copy so it always loads the newest page
ExecStartPre=/bin/sh -c 'for i in \$(seq 30); do [ "\$(timedatectl show -p NTPSynchronized --value)" = yes ] && break; sleep 2; done; rm -rf /root/.cache/cog /root/.local/share/cog; exit 0'
ExecStart=/usr/bin/cog --platform=drm '$URL'
Restart=always
RestartSec=5
[Install]
WantedBy=multi-user.target
UNIT
  systemctl disable getty@tty1 >/dev/null 2>&1 || true
  systemctl enable cabin-tv >/dev/null
  # 1080p on the TV (a quarter of the pixels of 4K, much easier for the Zero)
  grep -q 'video=HDMI-A-1:1920x1080' /boot/firmware/cmdline.txt 2>/dev/null || sed -i '1 s/$/ video=HDMI-A-1:1920x1080@60/' /boot/firmware/cmdline.txt 2>/dev/null || true
else
  echo "== No desktop: small kiosk that starts Chromium full screen on the TV"
  systemctl enable --now seatd >/dev/null 2>&1 || true
  usermod -aG video,render,input,seat "$U" 2>/dev/null || true
  cat > /etc/systemd/system/cabin-tv.service <<EOF
[Unit]
Description=Cabin TV welcome screen
After=network-online.target systemd-user-sessions.service
Wants=network-online.target
[Service]
User=$U
PAMName=login
TTYPath=/dev/tty1
StandardInput=tty
Environment=XDG_RUNTIME_DIR=/run/user/1000
ExecStartPre=/bin/sh -c 'for i in \$(seq 30); do getent hosts silvac02-ui.github.io >/dev/null && exit 0; sleep 2; done; exit 0'
ExecStart=/usr/bin/cage -s -- $CBIN $FLAGS --ozone-platform=wayland '$URL'
Restart=always
RestartSec=5
[Install]
WantedBy=multi-user.target
EOF
  systemctl disable getty@tty1 >/dev/null 2>&1 || true
  loginctl enable-linger "$U" 2>/dev/null || true
  systemctl enable cabin-tv >/dev/null
fi

echo "== TV remote (HDMI-CEC): arrows / OK / Back reach the welcome screen"
cat > /usr/local/bin/cabin-tv-cec.py <<'PY'
#!/usr/bin/env python3
# TV remote over HDMI-CEC -> one clean key press per button for the welcome screen.
# The Pi's HDMI-CEC driver turns remote presses into keys on its own input device ("vc4-hdmi-0" / "vc4-hdmi-1" /
# "vc4-hdmi"); it repeats while a button is held, and the page also saw some presses twice. So we hold (grab) those
# devices, read their presses ourselves, drop repeats and doubles, and send one key per press from 'cabin-tv-remote'.
# cec-ctl only announces the Pi to the TV ("Welcome", a playback device) so the TV sends it the remote's buttons.
# Fixed Dec 25, 2026: on the Pi 5 the presses only ever arrived on the driver's device, never in cec-ctl's monitor.
import glob, re, subprocess, threading, time
from evdev import UInput, InputDevice, list_devices, ecodes as e

OUT = [e.KEY_UP, e.KEY_DOWN, e.KEY_LEFT, e.KEY_RIGHT, e.KEY_ENTER, e.KEY_ESC]
MAP = {e.KEY_UP: e.KEY_UP, e.KEY_DOWN: e.KEY_DOWN, e.KEY_LEFT: e.KEY_LEFT, e.KEY_RIGHT: e.KEY_RIGHT,
       e.KEY_ENTER: e.KEY_ENTER, e.KEY_OK: e.KEY_ENTER, e.KEY_SELECT: e.KEY_ENTER, e.KEY_KPENTER: e.KEY_ENTER,
       e.KEY_ESC: e.KEY_ESC, e.KEY_BACK: e.KEY_ESC, e.KEY_EXIT: e.KEY_ESC}
NAMES = {e.KEY_UP: 'up', e.KEY_DOWN: 'down', e.KEY_LEFT: 'left', e.KEY_RIGHT: 'right', e.KEY_ENTER: 'ok', e.KEY_ESC: 'back'}
ui = UInput({e.EV_KEY: OUT}, name='cabin-tv-remote')
lock = threading.Lock()
last = {'key': None, 't': 0.0}

def send(code, why):
    with lock:
        now = time.monotonic()
        if code == last['key'] and now - last['t'] < 0.35:      # same button again within 0.35 s: a repeat/double
            return
        last['key'], last['t'] = code, now
        ui.write(e.EV_KEY, code, 1); ui.syn(); ui.write(e.EV_KEY, code, 0); ui.syn()
    print('key', NAMES.get(code, code), 'from', why, flush=True)

def is_remote(name):
    n = name.lower()
    return name != 'cabin-tv-remote' and 'jack' not in n and ('cec' in n or n.startswith('vc4-hdmi'))

def read_device(d):
    try:
        for ev in d.read_loop():
            if ev.type == e.EV_KEY and ev.value == 1 and ev.code in MAP:   # 1 = pressed (2 = held/repeat: ignored)
                send(MAP[ev.code], d.name)
    except OSError:
        pass
    held.pop(d.path, None)

held = {}
def watch_devices():
    while True:
        for path in list_devices():
            if path in held: continue
            try:
                d = InputDevice(path)
                if is_remote(d.name):
                    d.grab(); held[path] = d
                    print('listening to', d.name, path, flush=True)
                    threading.Thread(target=read_device, args=(d,), daemon=True).start()
            except OSError:
                pass
        time.sleep(15)
threading.Thread(target=watch_devices, daemon=True).start()

def run(*a): return subprocess.run(a, capture_output=True, text=True).stdout
CEC = {'up': e.KEY_UP, 'down': e.KEY_DOWN, 'left': e.KEY_LEFT, 'right': e.KEY_RIGHT, 'select': e.KEY_ENTER,
       'exit': e.KEY_ESC, 'back': e.KEY_ESC, 'backward': e.KEY_ESC}
while True:
    for dev in sorted(glob.glob('/dev/cec*')):
        run('cec-ctl', '-d', dev, '--playback', '--osd-name', 'Welcome', '-S')
        info = run('cec-ctl', '-d', dev)
        m = re.search(r'Physical Address\s*:\s*([0-9a-f.]+)', info)
        if not m or m.group(1) == 'f.f.f.f':
            continue                                  # nothing connected on this HDMI port
        print('TV found on', dev, 'at', m.group(1), flush=True)
        run('cec-ctl', '-d', dev, '-t0', '--image-view-on')
        run('cec-ctl', '-d', dev, '-t0', '--active-source', 'phys-addr=' + m.group(1))
        # some setups also show the presses here; same filter, so a press seen twice still counts once
        p = subprocess.Popen(['cec-ctl', '-d', dev, '-M'], stdout=subprocess.PIPE, text=True)
        pressed = False
        for line in p.stdout:
            if 'USER_CONTROL' in line:
                pressed = 'Received' in line and 'USER_CONTROL_PRESSED' in line
                continue
            k = re.search(r'ui-cmd:\s*([a-z-]+)', line)
            if pressed and k and k.group(1) in CEC:
                pressed = False
                send(CEC[k.group(1)], 'cec-ctl')
        p.wait()
    time.sleep(10)
PY
chmod +x /usr/local/bin/cabin-tv-cec.py
cat > /etc/systemd/system/cabin-tv-cec.service <<'EOF'
[Unit]
Description=Cabin TV remote (HDMI-CEC to keyboard)
After=multi-user.target
[Service]
ExecStart=/usr/local/bin/cabin-tv-cec.py
Restart=always
RestartSec=10
[Install]
WantedBy=multi-user.target
EOF
systemctl enable --now cabin-tv-cec >/dev/null

echo "== Fresh start every night at 4:30 AM (keeps the browser fast)"
cat > /etc/systemd/system/cabin-tv-reboot.service <<'EOF'
[Unit]
Description=Nightly restart of the cabin TV
[Service]
Type=oneshot
ExecStart=/usr/bin/systemctl reboot
EOF
cat > /etc/systemd/system/cabin-tv-reboot.timer <<'EOF'
[Unit]
Description=Nightly restart of the cabin TV at 4:30 AM
[Timer]
OnCalendar=*-*-* 04:30:00
[Install]
WantedBy=timers.target
EOF
timedatectl set-timezone America/New_York 2>/dev/null || true
systemctl enable --now cabin-tv-reboot.timer >/dev/null

echo
echo "Done. $HOST will show the $CAB welcome screen ($PAGE design)."
echo "Restarting in 10 seconds to start it..."
sleep 10; systemctl reboot
