# Raspberry Pi updater for the Samsung e-paper welcome screens

One Raspberry Pi per cabin, on **the same Wi-Fi as that cabin's screen**. The Pi opens the
cabin's welcome page (live guest name from Hospitable + live weather), saves it as a
1440x2560 picture, and sends it to the screen over Wi-Fi. It runs by itself at
**5:00 AM, 10:05 AM (after checkout) and 4:00 PM**, and skips the update if nothing changed.

| Cabin | Screen in VXT | MAC | Welcome page |
| --- | --- | --- | --- |
| Windy Valley | windy-welcome | b0:f2:f6:27:e1:52 | https://silvac02-ui.github.io/brookwood-welcome/windy-welcome/ |
| Brookwood | Brookwood Welcome | 74:6d:fa:51:60:92 | https://silvac02-ui.github.io/brookwood-welcome/ |

## Set up a new Pi

1. Raspberry Pi Imager: Raspberry Pi OS **Lite (64-bit)**. In settings: hostname
   (e.g. `windy-welcome` / `brookwood-welcome`), username `windy`, the **cabin's Wi-Fi**,
   SSH on with password. Write the password down.
2. Card in the Pi, power on, wait 5 minutes.
3. Windows PowerShell:
   `ssh -o StrictHostKeyChecking=accept-new windy@<hostname>.local`
   (if the Pi was re-flashed: `ssh-keygen -R <hostname>.local` first)
4. On the Pi:
   `curl -fsSL https://raw.githubusercontent.com/silvac02-ui/brookwood-welcome/main/pi/install.sh | sudo bash`
   Pick the cabin, check the screen IP in VXT (Screen > Detail Info), type the screen PIN.
5. If the first push says the screen did not answer, wake it (VXT: open the screen, click the
   refresh arrow) and run `sudo windy-sign --push-only`.
6. **Once the picture shows on the screen, delete that cabin's schedule in VXT**
   (Schedule > open it > three dots > Delete).

## Lessons learned (Dec 7, 2026)

- **The screen has no HDMI.** The Pi talks to it over Wi-Fi with Samsung's MDC protocol
  (TCP 1515, TLS with the screen's PIN). Method from lexdoudkin/frontpage and fayep/Joyous.
- **Play mode 04 vs 05.** MDC command `c7:81` is the screen's play mode. **05 = VXT cloud
  mode**: the screen downloads our picture but keeps showing VXT's content or the VXT logo.
  **04 = phone-app mode**: it shows what the Pi sends. The updater sets 04 before every push.
  Check by hand: `sudo bash -c '. /etc/windy-sign.conf; /opt/windy-sign/venv/bin/samsung-mdc -p "$PANEL_PIN" -t 12 0@$PANEL_IP raw c7:81'`
- **Remove the VXT schedule** for a screen the Pi drives, or VXT overwrites the Pi's picture
  (Michael's VXT picture would have covered the Pi's on Dec 11). Deleting it shows the VXT
  logo until the Pi's picture is sent in mode 04.
- **The screen must get a 200 reply to its `POST /content-transfer-progress`** report (echoing
  its body), or it never switches pictures. `server.py` does this; `python -m http.server` does not.
- **The screen sleeps** and drops off Wi-Fi. The Pi sends Wake-on-LAN to the subnet and waits
  for a ping before sending. If that fails, waking it from VXT works.
- Each send needs a new file id; same id = the screen skips it.
- Screen PIN is the one set in VXT (Screen > Settings > Security > Change PIN), 6 digits here.

## Lesson learned (Dec 19, 2026): the picture is made on GitHub, not on the Pi

- After reflashing the Windy Pi Zero 2 W (64-bit Raspberry Pi OS, 415 MB usable memory),
  Chromium hung: Playwright timed out after 3 minutes, and even plain `chromium --headless`
  ran for an hour without a picture. The Brookwood Pi had worked on Dec 10 with an older
  Chromium, so a new Chromium on a fresh install can break this at any time.
- Fix: the GitHub Action (`scripts/render_signs.py`) now makes `sign.png` for both cabins
  (Brookwood: `/brookwood-welcome/sign.png`, Windy: `/brookwood-welcome/windy-welcome/sign.png`)
  in Eastern time, about 40 minutes before each Pi run (and every 6 h). The Pi just downloads
  `<page>/sign.png` and pushes it. It only runs its own browser for a test name
  (`windy-sign --force "Name"`) or if the download fails, and then gives up after 4 minutes.
- To update a Pi that has the old updater: download the new `windy-sign.sh` over
  `/opt/windy-sign/windy-sign.sh` (use the commit-SHA URL; raw.githubusercontent caches ~5 min).
- If Chromium is stuck on a Pi: `sudo reboot` clears it.

## Handy commands (on the Pi)

- `sudo windy-sign --force` - make and send a fresh picture now
- `sudo windy-sign --push-only` - resend the last picture (fast, for a sleepy screen)
- `sudo windy-sign --force "Test Guest"` - test picture with that name for tonight
- `journalctl -u windy-sign --since today --no-pager | tail -20` - what the scheduled runs did
- `sudo journalctl -u windy-sign-web -n 15 --no-pager` - what the screen downloaded/reported
- Settings live in `/etc/windy-sign.conf` (IP, MAC, PIN, page)

## Weather rule
Both e-paper signs (and all TVs) always show today plus the next 3 days of weather (Open-Meteo, forecast_days=4). The GitHub picture maker waits for it ("weather loaded" in the Action log).
