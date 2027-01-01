# TV welcome screens: notes for when the Raspberry Pis arrive

Saved Dec 13, 2026. Nothing below is built yet; this is the plan to pick up from.

## FINAL design (approved and locked Dec 13, 2026, 4:51 PM)
The approved TV design is saved in this folder as `design/FINAL-tv-design.html`
(same as https://claude.ai/artifact/FVxAjSEm5dCvYj6yq3pNuz on Dec 13). Build the TVs to match it exactly:
weather + moon scene, Wi-Fi & check-out, Eat & drink (3 columns, Date night / Casual, icons, 92 px QRs),
Get outside (icons), Book ahead (QR codes), How-to & notes (fireplace / fire pit / pickleball net), Share & get $20 (arrow to big $20, Instagram/TikTok icons).
Brookwood: same design with its own restaurants (Twisted Tomato, + Kenny's Pizza & Subs) and activities.

## Living rooms: Raspberry Pi 5 (1 GB) "max graphics" version (Dec 19, 2026)
Christian bought 2 Raspberry Pi 5 1 GB boards (PiShop) for the living-room TV in each cabin; the other TVs stay on the Zero design.
Design: `design/pi5-living-room-max.html` (built from FINAL-tv-design.html by `design/build_pi5_max.py`;
preview https://claude.ai/artifact/SU4fyZKjb9YXfYfyzv7iTg). Same content and layout as FINAL, plus:
frosted-glass panels, sun rays and a glowing sun, a third far ridge with drifting mist, glowing fireflies and moon,
shooting stars, lightning in rain, soft out-of-focus snowflakes, a shimmer across the guest's name, blur-in page changes.
Per cabin: Brookwood gets a sparkling creek along the bottom (brand "The View at the Blue · Brookwood", Kenny's Pizza
instead of Papa John's, its own trails/things to do, "Hoops, creek & games", no pickleball-net card); Windy gets blowing leaves.
Per occasion: birthday balloons float up behind the panels; Christmas/holidays get twinkling string lights along the top.
Fun extras (Dec 19, build_pi5_fun.py after build_pi5_max.py): birthdays get 16 rising balloons in mixed sizes, a balloon bunch tied
to the welcome panel and falling confetti; New Year's gets gold/silver fireworks (canvas, behind the mountains) + confetti,
"Happy New Year," / "cheers to 2027!"; 4th of July gets red/white/blue fireworks + red/white/blue bunting, "Happy 4th of July,".
Snow: a cartoon snowman (top hat, red scarf) throws snowballs that splat. Rain: a kid in a yellow raincoat with a red umbrella
hops puddle to puddle with splashes. Both stand in front of the trees, bottom left of center.
TODO when building the live pages: add a July 4 occasion (stays that include Jul 4) alongside the existing xmas/ny ones.
Pi 5 needs the official 27W USB-C supply and a micro-HDMI to HDMI cable.

## Occasions + weather characters on the Pi Zero 2 W TVs (Dec 19, 2026)
FINAL-tv-design.html now includes light versions (build_zero_fun.py, from the Dec 15 design): 8 balloons + a 3-balloon bunch and
28 confetti pieces for birthdays, twinkling string lights for Christmas (no glow), simple CSS firework bursts (5 spots, 18 dots each)
for New Year's and the 4th of July with red/white/blue bunting, the snowman throwing snowballs in snow and the puddle-jumping kid in rain.
Zero rules kept: transform/opacity animations only, no blur, no glow shadows, no canvas.
NOTE FOR THE PI 5 (living rooms): use pi5-living-room-max.html instead, which has the full versions of all of these
(canvas rocket fireworks, glowing bulbs, 16 balloons + 4-balloon bunch, 70 3D confetti, frosted glass, creek/leaves, etc.).
If the Zero TVs stutter, first drop confetti, then the firework bursts.

## Painted scene background for the Pi 5 living rooms (Dec 19, 2026)
Inspired by an ambient Christmas-village video Christian liked. Higgsfield video generation needs the Plus plan
(Basic was refused; a 5 s clip quoted 35 credits), so instead: one painted still made in Higgsfield
(`design/scenes/cabin-winter-night.webp`, log cabin in snow at night with porch lights) is animated in the browser by
`build_pi5_scene.py`: slow camera drift, canvas snow at three depths with wind, twinkling porch/tree bulbs
(positions in cabin-winter-night-bulbs.json), flickering lanterns, glowing windows, chimney smoke, moon glow.
Shown ONLY on snowy days (forecast = snow; Christian, Dec 19); every other day uses the drawn mountains.
Idle mode (snow days): with no remote button for 90 s the screen shows only the scene + welcome + weather and
"Press any button for Wi-Fi, food & things to do"; any button brings the menu back.
Next: a set of scenes (spring, summer, fall colors, Brookwood creek, downtown Blue Ridge) picked by date/weather;
bedroom Zeros can use the same stills with the light CSS snow only.

## "This week" menu item: events in Blue Ridge (Dec 20, 2026)
New 4th menu item on both designs ("This week" → page "This week in Blue Ridge"), between Get outside and Book ahead.
Shows up to 6 events whose dates overlap the next 7 days, with a gold date tag (Today / Now · till Dec 24 / Wed, Dec 31),
an icon, time and place, plus a QR to the full Blue Ridge events calendar (blueridgemountains.com/events).
Data: `tv/events.json` (fields title, start, end, optional days [0=Sun..6=Sat], when, where, icon:
train/theater/gift/lights/skate/music/party/plunge). The TV loads it live from GitHub Pages; a copy is baked in as backup.
A weekly scheduled task (Mondays) researches the next ~3 weeks of events and updates events.json.
Build order: build_week.py (base-dec15.html -> zero-max.html) -> build_zero_fun.py (Zero) and
build_pi5_max.py -> build_pi5_fun.py -> build_pi5_scene.py (Pi 5).

## Weather: always 3 days ahead on every screen (Christian, Dec 20, 2026)
Rule: every TV (Pi 5 and Zero) and both e-paper signs show today's weather PLUS the next 3 days
(day, icon, high / low, chance of rain or snow). Same source everywhere: Open-Meteo daily forecast, forecast_days=4,
Windy 34.9125,-84.3388 / Brookwood 34.864,-84.324. E-paper already did this (#wx rows); TVs got #wx3 under today (build_week.py).
Keep this when changing any design.

## Holidays on every TV (Dec 20, 2026), build_holidays.py (runs last, on both designs)
Greeting + animated character/scene for: New Year's, MLK Day (doves, respectful), Valentine's (rising hearts),
Presidents' Day (waving flag + stars), St. Patrick's (rainbow, shamrocks, pot of gold), Easter (hopping bunnies,
egg garland, eggs + basket), Mother's Day (flowers growing + butterflies), Memorial Day (flag + poppies, respectful),
Father's Day (fish jumping from a pond), Juneteenth (star bursts + confetti), 4th of July (fireworks + bunting),
Labor Day (bear napping in a swinging hammock), Columbus / Indigenous Peoples' Day (neutral "long weekend" + falling
leaves), Halloween (bats, friendly ghost, glowing jack-o'-lanterns), Veterans Day (flag + stars, respectful),
Thanksgiving (waddling turkey + leaves), Christmas (lights + Santa's sleigh crossing the sky).
When: holidayFor(date) — the holiday plus the days leading in (long weekends Sat-Mon, Easter Fri-Sun,
Thanksgiving Wed-Sun, Halloween Oct 25-31, Christmas Dec 18-26, New Year Dec 30-Jan 1, July 4 Jul 2-5).
A guest's own occasion (birthday/anniversary) wins over a holiday. Falling things stay behind the panels
so they never cross a QR code. Zero gets the same with fewer pieces (LITE).

## "Need anything? Scan to text us" QR (Dec 20, 2026)
On the Wi-Fi & check-out page of every TV. The QR opens a text to Christian's phone with a starter message;
the number itself is never shown on the TV. Note: the number is inside the QR, so anyone who scans it
(and the public GitHub page source) can see it. Swap for a Google Voice number later if wanted.

## Check-out screen (Christian, Dec 23, 2026)
From 10:00 AM the day before check-out until check-out (10:00 AM), every TV switches to check-out mode:
- Welcome panel: "Thank you for staying, [name]!", "Check-out tomorrow/today by 10:00 AM" and a live countdown
  ("Check-out in 23:41:10 · cleaners arrive right at 10"). Occasion effects keep running.
- A "Check-out" item appears at the top of the menu and its page "Before you go" opens first:
  1 Bag all the trash (bags provided, no loose trash, not even cans) 2 Empty the refrigerator
  3 Windy: Load and run the dishwasher / Brookwood: Load the dishwasher 4 Turn off the fireplaces, leave the pilot light on
  5 Lock the door. Same steps as the Hospitable check-out messages ("Brookwood check-out", "Windy Check-out instructions").
- "Come back soon! Text us to book again" QR (text to Christian with a starter message).
- Comes up by itself (guests don't pick it). If a guest browses the menu, it returns to "Before you go" after
  2 minutes without a remote button. All other menu pages stay reachable. Demo: ?checkout=1 (picker "Check-out view: Night before").
Live pages: use the current guest's depart date at 10:00 AM instead of the demo's "next 10:00 AM".

## Setup plan (Christian, Dec 23, 2026)
- The Raspberry Pis (2 x Pi 5 for the living rooms + the Pi Zero 2 Ws for the bedrooms) arrive in Orlando by ~Dec 25.
- Program ALL of them in Orlando first (OS, Wi-Fi BlueRidgeGuest, hostnames, live TV pages, kiosk start on boot,
  HDMI-CEC remote), using these saved designs and settings. Then install at the cabins from Jan 2 (plug into HDMI 1).
- Live pages to build from the designs: guest name/occasion/dates + check-out mode from guests.json (+ guest-overrides.json),
  holidays from holidayFor(), events from tv/events.json, 3-day weather from Open-Meteo per cabin, night from real sunset,
  painted cabin on snow days (Pi 5), Zero light versions in bedrooms.

## The 6 TV Pi cards (flashed Dec 23, 2026; username `windy` on all, Wi-Fi BlueRidgeGuest, SSH + Pi Connect on)
| Hostname | Board | Cabin | Room | Design |
|---|---|---|---|---|
| windy-tv-Livingroom | Pi 5 | Windy Valley | Living room | pi5-living-room-max (full) |
| windy-tv-whitebedroom | Pi Zero 2 W | Windy Valley | White bedroom | FINAL-tv-design (light) |
| windy-tv-master | Pi Zero 2 W | Windy Valley | Master bedroom | FINAL-tv-design (light) |
| Brookwood-tv-Livingroom | Pi 5 | Brookwood | Living room | pi5-living-room-max (full) |
| Brookwood-tv-basementliving (card not made yet) | Pi 5 (bought Dec 23, PiShop) | Brookwood | Basement living room | pi5-living-room-max (full) |
| Brookwood-tv-master | Pi Zero 2 W | Brookwood | Master bedroom | FINAL-tv-design (light) |
| Brookwood-tv-2ndbed | Pi Zero 2 W | Brookwood | 2nd bedroom | FINAL-tv-design (light) |
Installer rule: cabin = hostname starts with windy/brookwood (ignore case); full design if "living" in the name (ignore case).
Pi 5 cards: Raspberry Pi OS (64-bit) with desktop. Zero cards: Raspberry Pi OS Lite (64-bit).

## 3D test for the Pi 5 living rooms (Dec 23, 2026)
`design/pi5-3d-test.html` (artifact "Living-room TV 3D test (Raspberry Pi 5)"): real 3D with three.js (WebGL) —
mountains gliding past in fog, 7,000-flake 3D snow, 3D fireworks bursting toward the screen — each switchable,
with a live fps / memory / triangle readout and a frosted-glass panel on top. Decision (Christian, Dec 23): NO 3D mountains (didn't look good) — keep the drawn ridges; keep 3D snow + 3D fireworks.
MUST KEEP when merging 3D: all the bottom characters (Easter bunnies + eggs, snowman throwing snowballs, puddle-jumping kid,
turkey, hammock bear, fish, pumpkins, poppies/flowers, etc.). 3D snow/fireworks go BEHIND the characters and panels.
Plan: run it full screen on the first
Pi 5 at 1080p. Keep what holds 50-60 fps and merge it into pi5-living-room-max.html; if a combo drops under 40 fps,
lower snow count / terrain detail first, then frosted glass. (Uses three.js from cdnjs; live TVs should load a local copy.)

## Hardware (ordered)
- 6 x Raspberry Pi Zero 2 WH kits (Lucairrye / Seeed, order #1019): board with header, heatsink,
  mini-HDMI to HDMI adapter, OTG cable. No power supply in the kit.
- 6 cases, 6 PNY 32 GB microSD cards, HDMI cables.
- Power: 5V 2.5A micro-USB wall supply (official 12.5W is safest). TV USB only if the port says 1A,
  and then make the Pi read-only so power cuts can't hurt the card.

## Where they go (decided Dec 19, 2026)
- Install at the cabins starting Jan 2, 2027 (Christian connects HDMI on site).
- **Living room, each cabin: Raspberry Pi 5 (1 GB)** running `design/pi5-living-room-max.html` (full graphics).
  Needs the official 27W USB-C supply + micro-HDMI to HDMI cable.
- **Bedrooms: Raspberry Pi Zero 2 W(H)** running `design/FINAL-tv-design.html` (light graphics).
  Needs a 5V 2.5A micro-USB supply + mini-HDMI to HDMI adapter (in the Zero kits).
- Hostnames: `windy-tv-living`, `windy-tv-bed1`, `windy-tv-bed2`..., `brookwood-tv-living`, `brookwood-tv-bed1`...
  (Zeros left over after the bedrooms are spares.)
- Each TV: Pi on HDMI 1, TV set to start on HDMI 1, Anynet+ (HDMI-CEC) on so the remote's arrows/OK reach the Pi.
- Both designs are approved and saved; when we set up, build the live pages from them (guest name/occasion/dates from
  guests.json, live Blue Ridge weather, real sunset for night, July 4 occasion still to add).

## Design (approved)
- Use the "Pi Zero 2 W max" design: https://claude.ai/artifact/FVxAjSEm5dCvYj6yq3pNuz
  - Sky fades afternoon -> sunset -> stars, two gliding mountain layers, fireflies, solid (not frosted) panels.
  - Remote menu (arrows + OK): Wi-Fi & check-out, Eat & drink, Get outside, House notes,
    **Share & get $20** (the "Post it. Tag us. Get paid." card from the Share the Love designs, C · Pop Confetti).
- Share & get $20 page (final, Dec 13): same dark green panel as the other pages, cream/gold text sized for the TV.
  Gold "Post it. Tag us." + cream "Get paid.", a big gold arrow from "Get paid." to a large gold $20 THANK-YOU
  starburst (arrow nudges gently), each account on its own line (@theviewattheblue Windy Valley,
  @theviewatthebluecreek Brookwood, @theviewat_theblue TikTok), "One $20 per reservation", and a cream card
  with the theviewattheblue.com QR + WELCOMEBACK10 = 10% off. Copy it exactly from the demo link above.
- Eat & drink page (final, Dec 13): three columns, 3 rows. Gold headings: DATE NIGHT · make a reservation
  (Grace Prime, The Falls, Whiskey & Water - seafood & bourbon bar, 187 Depot St, gold "★ Host favorite" tag) and CASUAL spanning two
  columns (Harvest on Main, Habanero's, Chester's, Southern Charm, Twisted Tomato - replaces The Pullman,
  Papa John's). Each row: gold icon, name, short description, Google Maps QR 92 px (about 2.7 in on a 65").
  Brookwood: same layout with the Brookwood sign's restaurants (Twisted Tomato) + Kenny's Pizza & Subs,
  64 Toccoa Ave, McCaysville (local pizza, across from the McCaysville train stop).
- Get outside page: two columns with the same icons as the e-paper sign. Trails (Fall Branch Falls host
  favorite, Mineral Springs, Aska, Curtis Switch) with a mountain icon; things to do with train, Bigfoot foot,
  apple and sailboat icons. Brookwood uses its own sign's list and icons.
- Book ahead page (new, Dec 13): menu item after Get outside (calendar icon). Same as the 1-day-after-booking
  Hospitable message: Firewood delivered ($75) and Early check-in/late checkout ("Message us to add it" pill);
  Blue Ridge Cabin Cuisine (706) 374-1298, Appalachian Trail Rides (706) 374-0362 (call QR codes),
  Hibachi Now (replaced the Scenic Railway Dec 15; grill icon, hibachinow.com QR; their service list names
  Atlanta but not Blue Ridge, so description says "Call to check the date!"), and each on its own line with its own icon + map QR:
  Ocoee whitewater rafting, Zipline Canopy Tours of Blue Ridge, Couples massage (Serenity in the Mountains /
  Tea Tree's Boutique Spa). 8 rows, 2 columns, 70 px QRs. "Message us to add it" pill has a chat-bubble icon
  and sits on its own line under Firewood and Early check-in. Fun one-line descriptions, gold icons.
  Early check-in / late checkout is SMART (from guests.json, same list the signs use):
  - nobody checks out on this guest's arrival day -> show "Early check-in" ("no one checks out the day you arrive")
  - nobody checks in on their departure day -> show "Late checkout" ("no one arrives the day you leave")
  - both free -> "Early check-in or late checkout"; neither -> hide the item completely.
  Matches Hospitable's Early Check-in / Late Checkout upsells, which already block same-day turnovers.
- House notes page: gold icon on every line ("Pickleball, hoops & putting" gets three icons: paddle + ball, hoop with basketball, putter + ball + flag; hot tub icon from the e-paper sign; no-smoking,
  trash, chat bubble, envelope). "Need anything?" shows Airbnb and Vrbo as small cream name tags (plain text, not the brand logos).
- How-to & notes page (Dec 15, replaces the House notes tab, house icon): left column HOUSE NOTES
  (hot tub, pickleball/hoops/putting, no smoking, trash, Need anything + email); right column HOW-TO cards:
  1. Fireplace & pilot light (both cabins): "Knob to PILOT, push & hold, click the striker until it lights.
     Hold 30 sec, then turn to ON. Gas fireplaces run Oct-Apr." QR -> .../brookwood-welcome/fireplace.html
  2. Building a fire pit fire (both cabins): teepee of paper + kindling, logs leaned around, keep it small.
     "VIDEO COMING SOON" - Christian will film it at the cabin; then add a QR to the video.
  3. Removing the PICKLEBALL net so the court can be used for basketball (WINDY ONLY, data-cabin="windy"):
     net icon, "VIDEO COMING SOON" - Christian will film it.
  TODO when videos arrive: host them (e.g. a page in this repo like fireplace.html) and swap the pill for a QR.
- Share page: Instagram camera icon next to each Instagram account, music-note icon next to TikTok.
- Smallest TV is 65": size all text and QR codes for that.
- Same data as the e-paper signs: guests.json (Hospitable, every 6 h), live weather,
  Christmas / New Year's / Easter editions (Easter = stay includes Easter Sunday; bunny hops).
- Weather + time of day (approved Dec 13): live Blue Ridge forecast (Open-Meteo, no key) sets the scene:
  clear, cloudy (drifting clouds), rain (gray sky, rain streaks), snow (falling flakes, snow on the peaks).
  Night follows the real sunset: dark sky, stars, and a moon rising (hidden behind clouds when it rains/snows).
  Weather box shows the moon icon and "tonight" after dark. No fireflies in rain/snow.
- Build one page per cabin (Windy and Brookwood content), widescreen 1920x1080.

## Pi behaviour to build
- Chromium kiosk full-screen at boot, page reloads itself (guest switch on check-in day, weather live).
- CEC: tell the TV "switch to me" at power-on; pass the remote's arrows/OK to the page; return to
  the Wi-Fi page after ~2 min without buttons.
- Cooling: pause motion when the TV is off or overnight; drop fireflies/gliding layers if it runs hot.
- Logs in RAM / read-only root so the cards last 24/7.
- Raspberry Pi Connect signed in on every Pi for remote fixes from Orlando.

## Setup steps (in Orlando, then take to the cabins)
1. Raspberry Pi Imager: Pi Zero 2 W, Raspberry Pi OS Lite (64-bit), hostname, user `windy`,
   Wi-Fi `BlueRidgeGuest` (same name/password in Orlando and at the cabins), SSH on, Pi Connect on.
2. One install command (TV installer, to be written), pick the cabin.
3. Test on any TV in Orlando, `sudo shutdown now`, label the case with its room.
4. At the cabin: plug into HDMI 1 + power, Anynet+ on, turn the TV on.

## Still open
- Room names for the 6 TVs.
- Bedroom TVs: full motion or a calmer night version?
- Brookwood e-paper sign was off on Dec 13: needs turning on (and charging) for the holiday signs.

## Install log
- Dec 23, 2026 — Brookwood-tv-Livingroom (Pi 5) installed in Orlando with pi/tv-install.sh (commit be4d89e) over SSH
  (`ssh windy@Brookwood-tv-Livingroom.local`; this Pi did not join Raspberry Pi Connect). Live screen confirmed on the TV:
  "Merry Christmas, Andy!", live weather + 3 days, night, creek. CEC sees the TV on /dev/cec1 (physical address 2.0.0.0);
  remote not tested yet (no remote). Temps 57-62 C, throttled 0x0 after a first boot that showed under-voltage (0x50000).
  TODO: replace the Active Cooler (fan plug broken); test remote at the cabin; run the 3D test page on this Pi.
- Dec 24, 2026 — windy-tv-Livingroom (Pi 5, new Active Cooler working) installed in Orlando with pi/tv-install.sh (be4d89e), then
  re-run with commit 3433e9d (1080p + lighter graphics). Live screen confirmed on the TV: "Merry Christmas, Dan!", Dec 22-27,
  live weather + 3 days, lights, day sky. Temp 56 C, throttled 0x0. Remote not tested yet.
  Lesson: after the first reboot the laptop could not find the Pi (not by name, not in an ARP sweep) although the TV page was live.
  Restarting the router fixed it. If SSH fails but the TV works, restart the router, check the laptop is on BlueRidgeGuest, retry by name.
  TODO: Brookwood-tv-Livingroom still needs the 3433e9d re-run (1080p) after its passive case is on.

- Dec 24, 2026 — Brookwood-tv-master (Zero 2 W): card turned out to have the DESKTOP OS. First install started Chromium on the desktop
  and the Pi's chromium launcher stopped on "not recommended ... less than 1GB of RAM / Cancel / Launch anyway". Installer fixed: under
  1 GB RAM it turns the desktop off (multi-user target), uses the cage kiosk, and starts /usr/lib/chromium/chromium directly.

- Dec 24-25, 2026 — Brookwood-tv-master: even with the desktop off, Chromium on the Zero (415 MB, ~200 MB in swap) never finished
  the bedroom page (pale screen, page title blank; a headless test printed nothing). Network was fine (guests.json / Open-Meteo 200 in <1 s).
  FIX: the Zeros no longer run the page. scripts/render_tv_zero.py (GitHub Action, now also hourly at :47) takes one 1920x1080 JPEG
  per menu item of tv/live/light.html for each cabin -> tv/zero/<cabin>-<n>.jpg + <cabin>.json; tv/live/zero.html shows them,
  up/down on the remote change pictures, back to the first after 2 idle min, reloads every 10 min. Installer uses zero.html under 1 GB RAM.
  UPDATE 00:20: even zero.html stayed white (Chromium draws nothing on this Zero). Installer now skips Chromium on Zeros entirely:
  /usr/local/bin/cabin-tv-zero.sh downloads tv/zero/<cabin>-*.jpg every 10 min and shows them with fbi, 15 s each (no remote needed).
  Also seen: the laptop kept dropping onto the other Wi-Fi (192.168.50.x) and the router sometimes stops Wi-Fi devices seeing each
  other (fixed by a router restart). Ask Christian for the router model to turn off client/AP isolation.

- Dec 25, 2026 — FINAL for the Zeros: Cog (WPE WebKit, `cog --platform=drm URL`, run by systemd as root, no desktop) runs the
  real tv/live/light.html on Brookwood-tv-master: live page, stays on its menu, lights animate. Installer now installs cog on Zeros
  (no Chromium, no fbi). The hourly tv/zero/ pictures are still made by the Action as a fallback (not used by any Pi).
  CONFIRMED 09:38: after the installer (b178e08) the TV remote (a Vizio) moves the bedroom menu over HDMI-CEC: live page + remote work.
  But one press jumped 2-3 menu items (video). cabin-tv-cec.py now counts only Received USER_CONTROL_PRESSED and ignores the
  same key repeated within 0.35 s. Re-run the installer on any Pi to get it.
  REAL CAUSE (fixed efa33d7, confirmed working 10:47 Dec 25): the Pi's own CEC driver also creates a key input device
  (vc4-hdmi), so the browser got every press twice. cabin-tv-cec.py now grabs any input device named *cec*/*hdmi* and
  logs each key it sends (journalctl -u cabin-tv-cec). Use installer commit efa33d7 or later on all Pis.
- Dec 25, 2026 11:05 — Brookwood-tv-2ndbed (Zero) installed with 13c1fee: Cog live page, good to go.
  Dec 25 11:15: bedroom page moving details back on for Cog (all lights twinkle, Santa's sleigh, clouds, stars) and the
  prefers-reduced-motion switch removed from light.html (a TV has no viewer setting; it could stop every animation).
  Dec 25 11:25: "Happy Holidays from all of us" capitalized on all TVs; the i in Holidays has a small swinging red ornament
  instead of its dot (ORN in build_lighter.updates()).
  Dec 25 11:35: holiday icon dots (holiday-dots-v2): each occasion's icon replaces the dot of the ! after the guest's
  name (ornament, Easter bunny, US flag, heart, shamrock, pumpkin, leaf, balloon, flower, fish, star, sun); at Christmas also
  the i in "Christmas" and "Holidays". Occasion is read from the greeting text. MLK Day: no icon. Sub-line now ends with "!".
  Amenities capitalized: Pickleball, Hoops & Putting / Hoops, Creek & Games / Hot Tub.
  Installer: "basement" in the hostname also gets the full design (basement card was named Brookwood-tv-Basement).
  Dec 25 12:00: Brookwood-tv-Basement (Pi 5) installed (d1d3809), but the remote did nothing: cec-ctl's monitor never sees
  the presses (same on the Zero); they only arrive on the driver's own input devices (vc4-hdmi-0/1), which the previous
  version grabbed and threw away. cabin-tv-cec.py rewritten: grab vc4-hdmi-*/cec devices (not the "HDMI Jack" ones), read their
  presses (value 1 only, repeats ignored, same key within 0.35 s ignored), send one key from cabin-tv-remote.
  Dec 25 12:05: basement Pi 5 remote test: cec-ctl --give-device-power-status -> "Not Acknowledged" = the CEC wire isn't
  getting through (cable/adapter); same TV works with the Zero. Christian ordered 4 UGREEN one-piece micro-HDMI to HDMI 4K60
  cables (arrive Dec 26). RULE for Pi 5s: full micro-HDMI cable, no adapter, into the TV's HDMI 1. Test: the command above
  should answer pwr-state. Backup if CEC ever fails: Flirc USB IR receiver (ordered; may be returned).
  Dec 25 12:35: check-out screen asks for a review in the 6th "Before you go" spot: five hopping gold stars, "Loved it? Leave
  us 5 stars" / "Anything not perfect? Message us in the app before you go, and we'll make it right" (add_review in
  build_lighter.py). Worded so it never steers guests away from reviewing (Airbnb/FTC).
  Dec 26 08:30: check-out right column: text-us QR + "Rebook direct & save / No fees · scan to text"; squared gold-bordered
  "Safe travels home!" card: follow line, cabin Instagram + @theviewat_theblue (TikTok) in gold badges (generic icons, no brand
  logos), "Return guests: COMEBACK10 / 10% off your next stay" (add_followup in build_lighter.py). Christian honors the code.
  Dec 26 08:55: check-out "Rebook direct & save" QR now opens https://theviewattheblue.com ("No fees · scan to book");
  the Wi-Fi & check-out page keeps the text-Jessica QR (checkout_site_qr in build_lighter.py).
  NOTE: everything until Jan 2, 2027 is a TEST WEEK in Orlando (guest names/dates on screen are real bookings, but no guest
  sees the TVs yet). Install at the cabins starts Jan 2.
  STILL TO DO: windy-tv-whitebedroom, windy-tv-master (Zeros); re-run 13c1fee on both living-room Pi 5s for the remote fix;
  Brookwood-tv-basementliving (Pi 5) card not made yet.
  Connection gotchas that day: Proton VPN on the laptop (10.2.0.2) hides the Pis; "Windows PowerShell (x86)" has no ssh
  (use the normal PowerShell or C:\Windows\Sysnative\OpenSSH\ssh.exe); router again needed a restart before Pis were visible.

## Lighter graphics for the living rooms (Dec 24, 2026)
Brookwood-tv-Livingroom showed "Aw, Snap! Error code: 9" (page force-killed; most likely the 1 GB Pi ran out of memory, not yet
confirmed in its log). `design/build_lighter.py` now runs last on tv/live/full.html (build_live.py calls it): solid panels instead of
frosted glass, still sky / clouds / mountains / water, steady string lights with every 8th bulb fading, solid guest name,
half-size snow and fireworks canvases, fewer moving pieces. All holiday characters stay. Applies to BOTH cabins' living rooms.
tv-install.sh also asks for 1080p output at login (wlr-randr); not yet tested on a Pi.
Bedrooms (Zero 2 W, 512 MB): `lighter_bedroom()` in the same file does the same for tv/live/light.html, and fixes the guest script
(liveOcc was out of reach, so the page stopped before the holiday greeting and real dates), daytime on New Year's / July 4 /
Halloween, the anniversary greeting, and Windy's dishwasher step showing at Brookwood. Test one Zero for a full day first.
DONE Dec 24: the bedroom page's Eat & drink / Get outside lists now match the living room's per cabin (bedroom_lists() in
build_lighter.py copies both panes from full.html). Brookwood: Kenny's Pizza, Fightingtown Creek Park, Long Creek Falls, Blue Ridge
Rail Bikes. Windy: Papa John's, Mineral Springs Trail, Curtis Switch, Expedition: Bigfoot!

## Offer and contact changes (Christian, Dec 24, 2026)
- Share offer is now **$10**, not $20, on every TV ("Share & get $10", "We'll send you $10!", "One $10 per reservation", $10 starburst).
- "Need anything?" now says "Scan to text Jessica, cabin manager"; one QR per cabin, and the starter text names the cabin. "Come back soon!" (check-out) still texts Christian.
- Done by updates() in design/build_lighter.py on the live pages; the older design files still show the old values.

## Griddle and fireplace how-tos with QR codes (Dec 25, 2026)
- New phone page `griddle.html` (both cabins: Christian says they have the same griddle and valve). `fireplace.html` now has the
  written steps under the animation. Both use the look of the printed signs.
- TVs (full.html + light.html, How-to & notes): new griddle card with QR at both cabins; "Video coming soon" pills moved beside the titles to make room; fireplace text updated (hold 30-60 sec).
- E-paper footers: both cabins show fireplace + griddle codes (the fireplace code is hidden May-Sep).

## Fire pit how-to with QR code (Dec 25, 2026)
- New phone page `fire-pit.html` (both cabins): 7 cartoon steps, including no-tools kindling. No hatchet, on purpose.
- TVs (full.html + light.html, How-to & notes): the fire pit card's "Video coming soon" pill is now a QR to that page, with new
  text (2 logs, starter and kindling, 2 logs across). Card padding cut to 1px so all 4 cards fit at Windy.
- Leave with the firewood: fire starters, long lighter, gloves, poker, water bucket.

## Dec 26 15:05 — "polish-v1" visual enhancements (approved: 1-5 and 7; idle photo mode NOT done)
- Live gold clock + date, top-right of the greeting card (moves/hides if a long greeting would touch it).
- Animated weather icons (sun rays turn, rain falls, snow drifts) in the main icon and 3-day list.
- Golden-hour glow ~50 min before sunset -> blue dusk after; pink-gold glow at sunrise. Real sunrise/sunset
  from Open-Meteo shown as "Sunrise 7:40 · Sunset 5:38" in the weather card.
- Real moon phase on the night moon. Shooting stars every 20-40 s at night: living rooms (Pi 5) only.
- Fade between pages: living rooms only. Gold shimmer across the guest name once a minute: all TVs.
- Code: add_polish() in tv/design/build_lighter.py (marker polish-v1). Bedrooms (light.html) skip meteors + fades.

## Dec 26 15:20 — "amen-v1" amenities corner (all TVs, both cabins)
- Bottom-left: one small animated stick-figure amenity at a time, 10 s each, fades out then the next fades in.
- Windy: Pickleball, Hoops, Putting, Hot Tub. Brookwood (NO pickleball): Hoops, Putting, Game Room (arcade + pool table; NO ping pong or air hockey since Dec 26),
  Creek (stone skipping), Hot Tub, Outdoor Movies (pergola + screen showing our own brown pup in a red bandana chasing a blue songbird; theater is planned/coming).
- Drawings: tv/design/amenities.html; inserted by add_amen() in build_lighter.py (marker amen-v1).

## Dec 26 23:42 — windy-tv-master (Zero 2 W) installed
- Cog bedroom page (light, cabin=windy) + remote work. 63.4°C right after boot, throttled 0x0, 122 MB available.
- Left: windy-tv-whitebedroom (Zero); Monday cables for Pi 5s.

## Dec 27 00:01 — windy-tv-whitebedroom (Zero 2 W) installed
- Cog bedroom page (light, cabin=windy). 59.6°C after boot, throttled 0x0, 138 MB available. All 4 bedroom Zeros done.
- Left: Monday cables for the Pi 5s (basement, Windy living), Brookwood living room after its case.

## Dec 27 00:40 — Windy How-to: "Removing the pickleball net" now has a QR
- New guest page pickleball-net.html (owner's drone photo pickleball-net-court.jpg + animated arrows:
  unhook at hoop pole -> clip to yellow post; plus "Back to pickleball" steps).
- TV How-to item: "Video coming soon" removed, text "Unhook the net from the hoop pole and clip it to the yellow post",
  QR (tv/design/qr_pickleball_net.svg, checked it scans) via add_netqr() in build_lighter.py. Windy only.

## Cartoon cabin behind the "text Jessica" QR (Christian, Dec 27, 2026)
Living-room TVs only (`tv/live/full.html`): a flat cartoon of the real cabin sits behind the QR on Wi-Fi & check-out.
Windy Valley: front of the cabin (`design/windy_cabin_art.py`). Brookwood: "Creekside", option 3 of 3
(`design/brookwood_cabin_art.py`, opt3; opt1 front porch and opt2 back decks at night are kept there too).
The QR keeps its size and solid tile so it still scans.
Run `design/add_cabin_art.py` last, after `build_live.py`, or a rebuild drops both drawings.

## Dec 27 16:50 — "sound-v1" background music on both cabins (all TVs)
- Original ambient piece (Claude-made, no copyright): slow warm chords + soft piano over a smooth forest hush and
  distant birds. 72 s seamless loop: tv/live/serene.ogg (Opus, used) + serene.m4a (fallback).
- Volume 35% of the TV's level, 5 s fade in/out, plays 8 AM - 10 PM only (checked every minute). add_sound() in build_lighter.py.
- Pi 5 Chromium already had --autoplay-policy=no-user-gesture-required. Zeros (Cog): installer now also installs
  gstreamer1.0-plugins-base/-good/-alsa. If a Zero is silent, re-run the installer on it. Tested: plays at 3 PM, silent at 11 PM.

## Dec 28 08:10 — birds + cabin picture on all TVs
- "birds-v1": three birds (56/46/40 px) flap slowly across the top of the sky behind the cards, ~38 s per crossing,
  hidden at night. tv/design/birds.html, add_birds() in build_lighter.py. All TVs, both cabins.
- Cartoon cabin behind the text-Jessica QR now also on the bedroom pages: add_cabin_art.py writes full.html AND light.html
  (and no longer adds extra spaces on re-runs). Rebuild order: build_lighter.py, then add_cabin_art.py.

## Dec 28 08:40 — birds doubled (112/92/80 px), tops 10/36/2 px so they fly above the cards.

## Dec 28 08:45 — deer added, fireflies removed (owner)
- "deer-v1" (tv/design/deer.html, add_deer()): small deer at the bottom by the treeline, all TVs. Windy grazes on grass;
  Brookwood living room/basement drinks from the creek with ripples; bedroom pages graze (no creek there). Darker at night.
- Fireflies (.fly) hidden everywhere. Bug fixed: the birds' animation was also named "fly", which made the fireflies
  slide across the screen; birds now use "birdfly".

## Dec 28 12:25 — birds moved to the open sky in the middle (between the welcome and weather cards), away from the Christmas lights at the top. 36 s glide loop.

## Dec 28 12:40 — "santa-v2": Christmas sleigh redrawn (Santa in red suit/hat/beard, red sleigh, gift sack, 2 brown reindeer in front). tv/design/sleigh.svg, fix_santa() in build_lighter.py.

## Dec 28 12:52 — "chase-v2" replaces the grazing deer on all TVs (both cabins): deer grazes ~4 s, bear walks in, deer bolts left, bear runs after (smooth leg gallop, same ground line), deer escapes and walks back. 18 s loop. tv/design/deer.html. Darker at night.

## Dec 28 12:58 — "chase-v3": deer grazes ~5 s (0.5-5.4 s) before the bear comes; same spot as before. Head/leg timeline (SMIL) restarted together with the movement (CSS) so they stay in step. Generator: scripts/make_chase.py (session copy).

## Dec 28 13:00 — Griddle amenity scene added (stick figure flipping burgers on the flat-top, steam rising). Windy: after Hot Tub. Brookwood: before Outdoor Movies. tv/design/amenities.html.

## Dec 28 13:02 — griddle cook wears a chef hat; new "Fire Pit & S’mores" scene (two people on logs toasting marshmallows that turn golden, flickering fire, sparks). Both cabins, right after Griddle.

## Dec 28 13:10 — Hoops scene: 10 s = two jump shots, then he dribbles in and dunks (hangs on the rim). Each amenity scene now restarts from the beginning when it appears. Generator: scripts/make_hoops.py (session copy).

## Dec 28 15:20 — chase-v4 + Zero stale-page fix
- Deer/bear chase: both fade into the forest before the amenities corner and come back out of the forest
  (no more crossing the amenities or the remote hints). Deer spot moved to x 960.
- A Brookwood Zero still showed this morning's page (sliding fireflies, no deer/griddle/s'mores). Cause: Cog keeps a saved
  copy, and the Zero has no clock battery, so right after boot its clock is hours behind and the saved copy looks "fresh".
  Installer now waits for the real time (NTP) and deletes Cog's saved copy before every start. Re-run the installer on
  each Zero once to get this.

## Dec 28 15:58 — chase-v5: when the bear walks in, the deer looks back over its shoulder, jumps with its tail up (startled), then bolts; it now fades out closer to the amenities corner (~x 450). Bear runs a little farther too.

## Dec 28 16:03 — chase-v6: while the deer looks back it trembles, its eye goes wide and a gold "!" with alarm lines pops above its head.

## Dec 28 17:00 — chase-v8: while the deer is scared, the bear roars: mouth wide open with teeth, sound lines and "ROAR!".

## Dec 28 17:20 — chase-v9 (30 s loop): after the deer and bear leave, a detailed wild turkey walks out and pecks; a red fox (black socks, white muzzle/chest, dark ear backs, amber eye, banded tail) creeps in; turkey looks back trembling with "!", fox bares its teeth with "GRRR!"; both run and fade before the amenities; deer walks back at 24 s. All TVs. Generator: scripts/make_chase2.py (session copy).

## Dec 28 17:55 — chase-v10 (42 s loop): permanent small tree at x~1190; after the fox and turkey, a squirrel family comes out: the mother climbs the tree, comes down head-first with two acorns and gives one to each baby; they nibble, then go back behind the tree. Deer returns at 34.5 s. Detailed squirrels (layered bushy tails, ear tufts, cream bellies, whiskers). Generator: scripts/make_chase3.py (session copy).

## Dec 28 19:00 — Brookwood-tv-Basement: new UGREEN micro-HDMI cable into HDMI 1 + installer re-run -> remote works (one step per press). Flirc no longer needed for it.

## Dec 29 06:08 — owner: ALL TV Pis re-installed with the latest installer (remote fix, Zero stale-page fix, audio packages). Remotes OK. Next: Jan 2 cabin install (Wi-Fi at each cabin; Windy e-paper IP in /etc/windy-sign.conf).

## Dec 29 09:20 — Brookwood creek/water strip at the bottom removed on all TVs (no_creek(), marker no-creek-v1). The creek in the cartoon cabin picture is kept.

## Dec 29 11:30 — e-paper sign: 10:05 update failed (screen asleep, no retry). install.sh now retries a failed push every 15 min, up to 8 times. Existing Pis: add the drop-in /etc/systemd/system/windy-sign.service.d/retry.conf (command given to owner).

## Dec 29 17:16 — Brookwood-tv-Livingroom (Pi 5, passive case) all-day temp log 06:20-17:10: steady 52.7-56.0 C, throttled 0x0 the whole day. Passive case is fine.

## Dec 29 17:47 — Brookwood-tv-Livingroom: magnetic USB fan on top of the passive case (high) + official 27W supply: 54 C -> 33.4 C in 30 min, throttled 0x0, 4.99 V in. Good setup for all Pi 5s.

## Dec 31 11:05 — chase-v11: deer waits until the bear is right behind him; bear rears up on hind legs with open mouth/teeth + ROAR while the deer looks back shaking with "!" (8.35-9.85 s), then deer runs and bear chases. Fox stops closer (left 975); turkey "!" and fox GRRR together (16.2-17.7 s), then turkey runs and fox follows. More detailed deer (antlers, white throat/rump/tail, shading) and bear (hump, fur shading, claws, muzzle). Made with tv/design/scripts/retime_v11.py from the v10 file.

## Dec 31 11:18 — chase-v12: squirrels removed; "raccoon raid" at 21-33 s: stick-figure parent + kid roast marshmallows at a campfire (x 690-880), detailed raccoon tiptoes from the tree, "hehe!", steals the s-mores bag, both shout "Hey!", marshmallows bounce out, he comes back for one ("nom!", kid "haha!") and runs back to the tree. Script: tv/design/scripts/make_raccoon.py (run on the v11 file). It also collapses repeated animation frames: pages now full 635 KB / light 449 KB.

## Dec 31 11:40 — chase-v13: (1) every TV now re-syncs all chase animations to one clock every second (JS in add_deer), so the roar/rear-up and "!" can no longer drift behind the movement on slow Pis. (2) turkey+fox scene moved 2.8 s later (turkey arrives after the bear has gone; "!"/GRRR 19.0-20.5 s). (3) raccoon/campfire scene moved 4 s later (25-37 s). (4) deer return moved to 37.5-41.5 s. Rebuild chain: scripts/retime_v11.py deer_v10_source.html -> v11, then scripts/make_raccoon.py v11 -> deer.html.

## Dec 31 22:58 — sweets-v1: new menu item "Breakfast & dessert" (after Eat & drink) on all TVs, both cabins: Breakfast = Mountain Mama's, Dessert = Blue Ridge Creamery, each with a large Google Maps QR (searches by name). add_sweets() in build_lighter.py. Menu buttons and panes are matched by position: keep both lists in the same order. E-paper signs not changed (no menu, page is full).

## Jan 1 09:22 — chase-v14: fox has more detail (shaded fur, ruff, whiskers, ear fur) and swipes twice at the turkey with a raised paw + swish marks during GRRR (19.45-20.35 s); the turkey hops back each time and is never touched. Stick figures: humming note, blinks, kid bounces; on the raid wide eyes, raised brows, open mouths, shock lines, waving arm, jumps, "Hey!"/"Hey!!"; then sad brows + "aww..."; then laughing faces, kid holds belly, "haha!"/"ha ha!". Chain: retime_v11.py (deer_v10_source) -> make_raccoon.py -> fox_v14.py -> deer.html.

## Jan 1 09:56 — windy-welcome sign Pi: retry drop-in installed (/etc/systemd/system/windy-sign.service.d/retry.conf: Restart=on-failure, RestartSec=15min, StartLimitBurst=8 in 3h). Manual --force at 09:45 failed (screen asleep, Errno 113), 09:50 pushed OK.

## Jan 1 10:03 — sign retry changed to every 5 min, up to 24 tries in 3 h (windy-welcome drop-in updated; pi/install.sh updated to match).
