#!/bin/bash
# One-command setup for the Windy Valley e-paper updater on a Raspberry Pi.
#   curl -fsSL https://raw.githubusercontent.com/silvac02-ui/brookwood-welcome/main/pi/install.sh | sudo bash
set -euo pipefail
[ "$(id -u)" -eq 0 ] || { echo "Run with sudo."; exit 1; }
REPO=https://raw.githubusercontent.com/silvac02-ui/brookwood-welcome/main/pi
DIR=/opt/windy-sign
ask() { local prompt=$1 def=${2:-} ans; read -r -p "$prompt${def:+ [$def]}: " ans </dev/tty; echo "${ans:-$def}"; }

echo "== Installing packages (a few minutes) =="
apt-get update -qq
apt-get install -y -qq python3-venv python3-pil git curl >/dev/null
apt-get install -y -qq chromium >/dev/null 2>&1 || apt-get install -y -qq chromium-browser >/dev/null

echo "== Installing the Samsung MDC tool =="
mkdir -p "$DIR/www"
python3 -m venv "$DIR/venv"
"$DIR/venv/bin/pip" install -q "git+https://github.com/vgavro/samsung-mdc.git" playwright

echo "== Downloading the updater =="
curl -fsSL "$REPO/windy-sign.sh"     -o "$DIR/windy-sign.sh"
curl -fsSL "$REPO/make_manifest.py"  -o "$DIR/make_manifest.py"
curl -fsSL "$REPO/render.py"         -o "$DIR/render.py"
curl -fsSL "$REPO/server.py"         -o "$DIR/server.py"
chmod +x "$DIR/windy-sign.sh"; ln -sf "$DIR/windy-sign.sh" /usr/local/bin/windy-sign

if [ ! -f /etc/windy-sign.conf ]; then
  echo "== Screen details =="
  echo "Which cabin is this Pi for?  1) Windy Valley   2) Brookwood"
  CABIN=$(ask "Type 1 or 2" "1")
  if [ "$CABIN" = "2" ]; then
    DEF_MAC="74:6d:fa:51:60:92"; DEF_IP="192.168.50.248"
    DEF_URL="https://silvac02-ui.github.io/brookwood-welcome/"
  else
    DEF_MAC="b0:f2:f6:27:e1:52"; DEF_IP="192.168.101.135"
    DEF_URL="https://silvac02-ui.github.io/brookwood-welcome/windy-welcome/"
  fi
  echo "Check the screen's IP address in VXT (Screen > Detail Info) - it can change."
  PANEL_IP=$(ask "Screen IP address" "$DEF_IP")
  PANEL_MAC=$(ask "Screen MAC address" "$DEF_MAC")
  read -r -s -p "Screen PIN (the one set in VXT, not shown): " PANEL_PIN </dev/tty; echo
  PAGE_URL=$(ask "Welcome page" "$DEF_URL")
  umask 077
  cat > /etc/windy-sign.conf <<EOF
PANEL_IP="$PANEL_IP"
PANEL_MAC="$PANEL_MAC"
PANEL_PIN="$PANEL_PIN"
PAGE_URL="$PAGE_URL"
PORT=8088
ROTATE=0
EOF
fi

echo "== Setting up the picture server and daily schedule =="
cat > /etc/systemd/system/windy-sign-web.service <<EOF
[Unit]
Description=Windy Valley sign picture server
After=network-online.target
[Service]
ExecStart=/usr/bin/python3 $DIR/server.py 8088
Restart=always
[Install]
WantedBy=multi-user.target
EOF
cat > /etc/systemd/system/windy-sign.service <<EOF
[Unit]
Description=Update the Windy Valley e-paper sign
After=network-online.target windy-sign-web.service
Wants=network-online.target
# Dec 29, 2026: if the screen is asleep and the push fails, try again every 15 minutes (up to 8 times)
StartLimitIntervalSec=3h
StartLimitBurst=24
[Service]
Type=oneshot
ExecStart=$DIR/windy-sign.sh
Restart=on-failure
RestartSec=5min
EOF
# 5:00 am (morning weather), 10:05 am (after checkout: next guest), 4:00 pm (weather refresh)
cat > /etc/systemd/system/windy-sign.timer <<EOF
[Unit]
Description=Update the Windy Valley e-paper sign 3x a day
[Timer]
OnCalendar=*-*-* 05:00:00
OnCalendar=*-*-* 10:05:00
OnCalendar=*-*-* 16:00:00
Persistent=true
[Install]
WantedBy=timers.target
EOF
timedatectl set-timezone America/New_York || true
systemctl daemon-reload
systemctl enable --now windy-sign-web.service windy-sign.timer >/dev/null
systemctl restart windy-sign-web.service

echo "== First push to the screen =="
sleep 2
"$DIR/windy-sign.sh" --force || echo "First push failed - see above. Fix /etc/windy-sign.conf, then run: sudo windy-sign --force"
echo
echo "Done. Logs: journalctl -u windy-sign   Run now: sudo windy-sign --force"
echo "IMPORTANT: once a push works, delete this screen's schedule in VXT, or VXT will put its own picture back."
