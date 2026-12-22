#!/bin/bash
# Render the Windy Valley welcome page and push it to the Samsung e-paper screen.
# Runs from a systemd timer; also by hand:  sudo windy-sign --force   (new picture now)
#                                          sudo windy-sign --push-only (resend last picture fast)
set -uo pipefail
. /etc/windy-sign.conf          # PANEL_IP PANEL_MAC PANEL_PIN PAGE_URL PORT ROTATE
DIR=/opt/windy-sign
WWW=$DIR/www
FORCE=${1:-}
TEST_GUEST=${2:-}   # optional: sudo windy-sign --force "Name" makes a test picture for tonight
log() { echo "$(date '+%F %T') $*"; }

IP=$(hostname -I | awk '{print $1}')
BASE="http://$IP:$PORT"

if [ "$FORCE" = "--push-only" ] && [ -s "$WWW/content.json" ]; then
  log "sending the last picture again (no new screenshot)"
else
  # 1. Screenshot the live page (guest name, dates, live weather) at 1440x2560
  SHOT=$(mktemp --suffix=.png)
  # Normal runs: download the picture GitHub already made (sign.png next to the page).
  # The Pi Zero 2 W (512 MB) can hang running a browser, so it only renders itself for test names or as a backup.
  if [ -z "$TEST_GUEST" ]; then
    # The guest switches at 10:00 AM. Only use a picture GitHub made after the most recent 10:00 AM;
    # if it's older (GitHub runs late sometimes), wait 10 minutes and check again, for up to 2 hours.
    if [ "$(date +%H%M)" -ge 1000 ]; then NEED=$(date -d 'today 10:00' +%s); else NEED=$(date -d 'yesterday 10:00' +%s); fi
    for try in $(seq 1 13); do
      MADE=$(curl -fsSL --max-time 30 "${PAGE_URL%/}/sign-info.json?t=$(date +%s)" | sed -n 's/.*"made": *"\([^"]*\)".*/\1/p')
      MADE_S=$(date -d "$MADE" +%s 2>/dev/null || echo 0)
      [ "$MADE_S" -ge "$NEED" ] && break
      log "GitHub's picture is from ${MADE:-unknown}, before the 10:00 guest switch; checking again in 10 minutes"
      sleep 600
    done
    log "downloading the picture from GitHub (made ${MADE:-unknown})"
    curl -fsSL --max-time 60 -o "$SHOT" "${PAGE_URL%/}/sign.png?t=$(date +%s)" || : > "$SHOT"
    if [ "$(head -c 4 "$SHOT" | od -An -c | tr -d ' ')" = "211PNG" ] && [ "$(stat -c %s "$SHOT")" -gt 50000 ]; then
      log "picture downloaded"
    else
      log "download failed, making the picture here instead"; : > "$SHOT"
    fi
  fi
  if [ ! -s "$SHOT" ]; then
  CHROME=$(command -v chromium || command -v chromium-browser)
  log "making the picture (can take 1-2 minutes)"
  timeout 240 "$DIR/venv/bin/python" -u "$DIR/render.py" "${PAGE_URL}?t=$(date +%s)${TEST_GUEST:+&guest=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$TEST_GUEST")}" "$SHOT" "$CHROME" 2>&1 | grep -v '^$' | tail -5 | while read -r l; do log "$l"; done
  fi
  if [ ! -s "$SHOT" ]; then log "screenshot failed"; exit 1; fi

  # 2. Build the PNG + manifest (skips if nothing changed, to save battery)
  [ "$FORCE" = "--force" ] && rm -f "$WWW/last_id"
  python3 "$DIR/make_manifest.py" "$SHOT" "$WWW" "$BASE" "${ROTATE:-0}"
  rc=$?; rm -f "$SHOT"
  if [ $rc -eq 3 ]; then log "picture unchanged, not pushing"; exit 0; fi
  [ $rc -ne 0 ] && { log "manifest failed"; exit 1; }
fi
NEWID=$(grep -o 'windy-[0-9A-F]*' "$WWW/content.json" | head -1)

# 3. Wake the screen and tell it to fetch the manifest (MDC over TLS, port 1515)
wake() {
python3 - "$PANEL_MAC" "$PANEL_IP" <<'PY'
import socket, sys, time
mac = bytes.fromhex(sys.argv[1].replace(':', '').replace('-', '')); ip = sys.argv[2]
subnet_bcast = '.'.join(ip.split('.')[:3] + ['255'])
pkt = b'\xff' * 6 + mac * 16
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
for _ in range(3):
    for t in [(subnet_bcast, 9), (subnet_bcast, 7), ('255.255.255.255', 9), (ip, 9), (ip, 7)]:
        try: s.sendto(pkt, t)
        except OSError: pass
    time.sleep(0.1)
PY
}
log "waking screen"; wake
for i in $(seq 1 30); do
  ping -c 1 -W 1 "$PANEL_IP" >/dev/null 2>&1 && { log "screen is awake"; break; }
  [ $((i % 5)) -eq 0 ] && wake
done
# keep the screen in phone-app mode (04); VXT cloud mode (05) ignores pictures sent this way
"$DIR/venv/bin/samsung-mdc" -p "$PANEL_PIN" -t 12 --connect-timeout 8 "0@$PANEL_IP" raw c7:81 04 >/dev/null 2>&1 && sleep 2
for attempt in 1 2 3 4 5 6 7 8 9 10; do
  OUT=$("$DIR/venv/bin/samsung-mdc" -p "$PANEL_PIN" -t 12 --connect-timeout 8 "0@$PANEL_IP" \
        set_content_download "$BASE/content.json" 2>&1 | tail -1)
  case "$OUT" in
    *rror*|*NAK*|*imeout*|*refused*|*nreachable*)
      log "attempt $attempt: $OUT"; wake; sleep 4 ;;
    *) log "pushed $NEWID: $OUT"; echo "$NEWID" > "$WWW/last_id"; exit 0 ;;
  esac
done
log "FAILED: screen did not accept the push"; exit 1
