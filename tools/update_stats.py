#!/usr/bin/env python3
"""Haalt Nikita's volgers/likes op (Instagram + TikTok) en schrijft stats.json.
Draait elke 6 uur via launchd op de Mac. Mislukt een bron, dan blijft de oude waarde staan."""
import json, re, subprocess, sys, urllib.request, html
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "stats.json"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
MONTHS_NL = ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]
MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US"})
    return urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")

def instagram():
    # Instagram geeft de volgers betrouwbaar aan link-previews (de user-agent van Facebook)
    t = subprocess.run(["curl", "-s", "-m", "20", "-A", "facebookexternalhit/1.1",
                        "https://www.instagram.com/nikitamasseling/"], capture_output=True, text=True).stdout
    m = re.search(r'content="([\d,.]+[KM]?) Followers', html.unescape(t))
    if not m or m.group(1)[-1] in "KM":
        return None
    return int(m.group(1).replace(",", "").replace(".", ""))

def tiktok():
    t = get("https://www.tiktok.com/@nikitamasseling")
    m = re.search(r'id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', t, re.S)
    s = json.loads(m.group(1))["__DEFAULT_SCOPE__"]["webapp.user-detail"]["userInfo"]["stats"]
    return int(s["followerCount"]), int(s["heartCount"])

def full(n):   # 5967 -> nl "5.967", en "5,967"
    return {"nl": f"{n:,}".replace(",", "."), "en": f"{n:,}"}

def short(n):  # 7114 -> nl "7,1K", en "7.1K"
    # naar beneden afgerond (5.967 -> 5,9K), zodat we nooit meer claimen dan er is
    v = (f"{n // 100 / 10:.1f}K" if n < 100000 else f"{n // 1000}K") if n >= 1000 else str(n)
    return {"nl": v.replace(".", ","), "en": v}

def main():
    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    new = dict(old)
    try:
        ig = instagram()
        if ig: new["igFollowers"] = short(ig)
    except Exception as e:
        print("instagram mislukt:", e, file=sys.stderr)
    try:
        f, likes = tiktok()
        if f: new["followers"] = short(f)
        if likes: new["likes"] = short(likes)
    except Exception as e:
        print("tiktok mislukt:", e, file=sys.stderr)
    if {k: v for k, v in new.items() if k != "date"} == {k: v for k, v in old.items() if k != "date"}:
        return  # niets veranderd
    d = date.today()
    new["date"] = {"nl": f"{d.day} {MONTHS_NL[d.month-1]} {d.year}", "en": f"{d.day} {MONTHS_EN[d.month-1]} {d.year}"}
    OUT.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n")
    git = lambda *a: subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True)
    git("pull", "-q", "--rebase", "--autostash")
    git("add", "stats.json")
    git("commit", "-q", "-m", "Stats bijgewerkt")
    git("push", "-q")

if __name__ == "__main__":
    main()
