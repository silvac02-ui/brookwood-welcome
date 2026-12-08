#!/bin/bash
# Render the Windy Valley welcome page and push it to the Samsung e-paper screen.
# Runs from a systemd timer; also safe to run by hand:  sudo windy-sign  (add --force to repaint)
set -uo pipefail
. /etc/windy-sign.conf          # PANEL_IP PANEL_MAC PANEL_PIN PAGE_URL PORT ROTATE
DIR=/opt/windy-sign
WWW=$DIR/www
FORCE=${1:-}
log() { echo "$(date '+%F %T') $*"; }

# 1. Screenshot the live page (guest name, dates, live weather) at 1440x2560
CHROME=$(command -v chromium || command -v chromium-browser)
SHOT=$(mktemp --suffix=.png)
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --no-first-run \
  --force-device-scale-factor=1 --window-size=1440,2560 --virtual-time-budget=20000 \
  --screenshot="$SHOT" "${PAGE_URL}?t=$(date +%s)" >/dev/null 2>&1
if [ ! -s "$SHOT" ]; then log "screenshot failed"; exit 1; fi

# 2. Build the PNG + manifest (skips if nothing changed, to save battery)
IP=$(hostname -I | awk '{print $1}')
BASE="http://$IP:$PORT"
[ "$FORCE" = "--force" ] && rm -f "$WWW/last_id"
python3 "$DIR/make_manifest.py" "$SHOT" "$WWW" "$BASE" "${ROTATE:-0}"
rc=$?; rm -f "$SHOT"
if [ $rc -eq 3 ]; then log "picture unchanged, not pushing"; exit 0; fi
[ $rc -ne 0 ] && { log "manifest failed"; exit 1; }
NEWID=$(grep -o 'windy-[0-9A-F]*' "$WWW/content.json" | head -1)

# 3. Wake the screen and tell it to fetch the manifest (MDC over TLS, port 1515)
wake() {
python3 - "$PANEL_MAC" "$PANEL_IP" <<'PY'
import socket, sys, time
mac = bytes.fromhex(sys.argv[1].replace(':', '').replace('-', '')); ip = sys.argv[2]
pkt = b'\xff' * 6 + mac * 16
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
for _ in range(3):
    for t in [('255.255.255.255', 9), (ip, 9), (ip, 7)]:
        try: s.sendto(pkt, t)
        except OSError: pass
    time.sleep(0.1)
PY
}
log "waking screen"; wake; sleep 4
for attempt in 1 2 3 4 5 6; do
  OUT=$("$DIR/venv/bin/samsung-mdc" -p "$PANEL_PIN" -t 12 --connect-timeout 8 "0@$PANEL_IP" \
        set_content_download "$BASE/content.json" 2>&1 | tail -1)
  case "$OUT" in
    *rror*|*NAK*|*imeout*|*refused*|*nreachable*)
      log "attempt $attempt: $OUT"; [ $((attempt % 2)) -eq 0 ] && wake; sleep 4 ;;
    *) log "pushed $NEWID: $OUT"; echo "$NEWID" > "$WWW/last_id"; exit 0 ;;
  esac
done
log "FAILED: screen did not accept the push"; exit 1
