#!/usr/bin/env python3
"""Refresh each cabin's guests.json from Hospitable.

For every upcoming stay it writes the guest's first name and dates. For stays arriving
within the next 10 days (or happening now) it also reads the guest's reply to the
"Trip occasion survey" message and adds:
  occasion: birthday | anniversary | honeymoon | girls | guys | trip | family | reunion | holiday
  honoree:  first name of the person being celebrated (only when the guest named one)

Owner override: put a line like "Occasion: birthday Sarah" (or "Occasion: none") in the
reservation's notes in Hospitable. It wins over whatever the guest wrote.
"""
import datetime
import json
import os
import re
import time
import urllib.parse
import urllib.request

API = "https://public.api.hospitable.com/v2"
SURVEY_MARK = "occasion for your trip"
SITES = {
    "4865e9cb-7f63-401d-9f64-97a45ad775fd": "guests.json",                # Brookwood
    "bc4ec0cb-85c6-471d-b818-1915df407e23": "windy-welcome/guests.json",  # Windy Valley
}
NUMBERED = {"1": "birthday", "2": "anniversary", "3": "trip", "4": "family", "5": "holiday", "6": None}
STOP = set("""i im we were us our my me you your he she they it its it's the a an and or but so to of in on at for
with from by as is are was be been this that these those there here hi hello hey thanks thank yes no just
not all our birthday bday anniversary honeymoon girls girl guys guy ladies trip family reunion holiday holidays
christmas new year years getaway weekend celebration celebrating celebrate party mom dad mother father wife
husband son daughter sister brother friend friends best grandma grandpa aunt uncle cousin kids baby turning
th st nd rd big surprise number one two three four five six seven eight nine ten sweet sixteen happy
january february march april may june july august september october november december monday tuesday
wednesday thursday friday saturday sunday group crew team bachelorette bachelor bride groom fiance fiancee
early late check checkin checkout in out lock box code wood firewood wedding we're it's he's she's that's what's let's lol lmao haha hehe yay woo thx ty please pls too also very really so much love coming going this next week trip yall y'all everyone""".split())


def get(path, token, params=None):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + token, "Accept": "application/json"})
    for attempt in range(3):
        try:
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                time.sleep(30)
                continue
            raise


def first_name(s):
    s = (s or "").strip().split(" ")[0]
    return s[:1].upper() + s[1:].lower() if s else ""


def find_honoree(text):
    """Pull a celebrated person's first name out of a reply like 'birthday for Sarah' or "Mike's 40th"."""
    pats = [
        r"\bhappy\s+(?:\d+\s*(?:st|nd|rd|th)\s+)?(?:birthday|bday|b-day|anniversary)\s*,?\s+([A-Za-z]{2,15})\b",
        r"\b(?:birthday|bday|b-day)\s+(?:girl|boy)?\s*(?:is\s+)?([A-Z][a-z]{1,14})\b",
        r"\b(?:for|celebrating|honor(?:ing)?|is|name is|named|it's|its)\s+(?:my\s+|our\s+|the\s+)?(?:\w+\s+)?([A-Za-z]{2,15})\b(?!')",
        r"\b([A-Za-z]{2,15})'s\s+(?:\d|birthday|bday|b-day|anniversary|bachelorette|bachelor)",
        r"\b(?:birthday|bday|b-day)\s+(?:girl|boy)?\s*(?:is\s+)?([A-Za-z]{2,15})\b",
        r"\b([A-Za-z]{2,15})\s+(?:is|will be)\s+turning\b",
        r"^\s*\d\s*[-.,:)]?\s*(?:birthday\s*)?[-,:]?\s*([A-Za-z]{2,15})\s*[!.]*\s*$",
    ]
    for p in pats:
        for m in re.finditer(p, text, re.I):
            w = m.group(1)
            if w.lower() not in STOP and not w.isdigit():
                return w[:1].upper() + w[1:].lower()
    return None


def classify(text):
    """Turn the guest's reply into (occasion, honoree)."""
    t = " " + text.lower() + " "
    occ = None
    if re.search(r"honeymoon", t):
        occ = "honeymoon"
    elif re.search(r"anniversar", t):
        occ = "anniversary"
    elif re.search(r"birth ?day|bday|b-day|\bturning \d", t):
        occ = "birthday"
    elif re.search(r"girl|ladies|bachelorette|women|sister", t):
        occ = "girls"
    elif re.search(r"\bguys?\b|\bmen'?s?\b|bachelor\b|brothers|fishing trip|golf trip", t):
        occ = "guys"
    elif re.search(r"reunion", t):
        occ = "reunion"
    elif re.search(r"christmas|thanksgiving|new year|holiday|easter", t):
        occ = "holiday"
    elif re.search(r"family|kids|vacation", t):
        occ = "family"
    elif re.search(r"getaway|relax|just because|nothing special", t):
        occ = None
    else:
        m = re.match(r"\s*#?\s*([1-6])\b", text)
        if m:
            occ = NUMBERED[m.group(1)]
    honoree = find_honoree(text) if occ in ("birthday", "anniversary", "honeymoon") else None
    return occ, honoree


def from_notes(notes):
    m = re.search(r"occasion\s*:\s*([a-z']+)(?:\s+([A-Za-z]{2,15}))?", notes or "", re.I)
    if not m:
        return None
    occ = m.group(1).lower().replace("'", "")
    occ = {"none": None, "girlstrip": "girls", "guystrip": "guys", "bday": "birthday"}.get(occ, occ)
    return occ, (first_name(m.group(2)) if m.group(2) else None)


def survey_reply(res_id, token):
    msgs = (get(f"/reservations/{res_id}/messages", token) or {}).get("data", [])
    msgs.sort(key=lambda m: m.get("created_at") or "")
    asked = None
    for m in msgs:
        if m.get("sender_type") == "host" and SURVEY_MARK in (m.get("body") or "").lower():
            asked = m.get("created_at")
    if not asked:
        return None
    replies = [m for m in msgs if m.get("sender_type") == "guest" and (m.get("created_at") or "") > asked and (m.get("body") or "").strip()]
    if not replies:
        return None
    # Only the guest's answer to the survey: their first reply, plus anything they sent within 30 minutes of it.
    # (Later messages about check-in, firewood etc. must not be read as the birthday person's name.)
    first = replies[0].get("created_at") or ""
    def mins(a, b):
        try:
            fa = datetime.datetime.fromisoformat(a.replace("Z", "+00:00")); fb = datetime.datetime.fromisoformat(b.replace("Z", "+00:00"))
            return (fb - fa).total_seconds() / 60
        except Exception:
            return 0
    answer = [m.get("body") for m in replies if mins(first, m.get("created_at") or "") <= 30]
    return "\n".join(answer)


def main():
    token = os.environ["HOSPITABLE_TOKEN"]
    today = datetime.date.today()
    soon = (today + datetime.timedelta(days=10)).isoformat()
    for prop, out in SITES.items():
        base = [("properties[]", prop),
                ("start_date", (today - datetime.timedelta(days=30)).isoformat()),
                ("end_date", (today + datetime.timedelta(days=180)).isoformat()),
                ("include", "guest"), ("per_page", "100")]
        guests, page = [], 1
        while True:
            data = get("/reservations", token, base + [("page", str(page))])
            for r in data.get("data", []):
                status = ((r.get("reservation_status") or {}).get("current") or {}).get("category") or r.get("status")
                if status != "accepted" or r.get("stay_type", "guest_stay") != "guest_stay":
                    continue
                g = {"name": first_name((r.get("guest") or {}).get("first_name")) or "Friends",
                     "arrive": r["arrival_date"][:10], "depart": r["departure_date"][:10]}
                if g["depart"] >= today.isoformat() and g["arrive"] <= soon:
                    found = from_notes(r.get("notes"))
                    if found is None:
                        try:
                            reply = survey_reply(r["id"], token)
                            found = classify(reply) if reply else None
                        except Exception as e:  # never let one bad thread stop the screen update
                            print("could not read messages for", g["name"], g["arrive"], "-", e)
                    if found and found[0]:
                        g["occasion"] = found[0]
                        if found[1]:
                            g["honoree"] = found[1]
                        print(f"  {g['name']} {g['arrive']}: {g['occasion']} {g.get('honoree', '')}")
                guests.append(g)
            if page >= (data.get("meta") or {}).get("last_page", 1):
                break
            page += 1
        # Host changes the booking system doesn't know about (a guest left early, the next guest can show early):
        # guest-overrides.json -> [{"site": "windy-welcome/guests.json", "name": "Amber", "arrive_was": "2026-12-17",
        #                           "depart": "2026-12-22"}, ...]  (set "arrive" and/or "depart" for that stay)
        try:
            for o in json.load(open("guest-overrides.json")):
                if o.get("site") != out:
                    continue
                for g in guests:
                    if g["name"] == o.get("name") and g["arrive"] == o.get("arrive_was", g["arrive"]):
                        for k in ("arrive", "depart"):
                            if o.get(k):
                                g[k] = o[k]
                        print(f"  override: {g['name']} now {g['arrive']} to {g['depart']}")
        except FileNotFoundError:
            pass
        guests = sorted([g for g in guests if g["depart"] >= today.isoformat()], key=lambda g: g["arrive"])
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w") as f:
            json.dump(guests, f, indent=2)
        print(f"{out}: {len(guests)} upcoming stays written")


if __name__ == "__main__":
    main()
