import json, re, io, os, sys, time, urllib.parse, urllib.request, math

LAUDA = (49.5656, 9.7036)  # Lauda-Koenigshofen

def km(a, b):
    R = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp = math.radians(b[0]-a[0]); dl = math.radians(b[1]-a[1])
    h = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*R*math.asin(math.sqrt(h))

GEWERKE = ["Elektrohandwerk","Elektroinstallationen","Heizungen","Sanitaerinstallationen",
           "Bauunternehmen","Metallbau","Schlossereien","Garten--und-Landschaftsbau",
           "Kfz-Werkstaetten","Schreinereien","Dachdeckerei","Maler-und-Lackierer",
           "Zimmerei","Elektrotechnik","Haustechnik","Sanitaer"]
ORTE = ["Lauda--Königshofen","Tauberbischofsheim","Bad-Mergentheim","Wertheim","Buchen-(Odenwald)",
        "Walldürn","Osterburken","Boxberg","Külsheim","Weikersheim","Igersheim","Niederstetten",
        "Creglingen","Grünsfeld","Hardheim","Künzelsau","Öhringen","Würzburg","Ochsenfurt",
        "Marktheidenfeld","Kitzingen","Rothenburg-ob-der-Tauber","Uffenheim","Mosbach","Adelsheim",
        "Krautheim","Freudenberg","Werbach","Großrinderfeld","Assamstadt","Ahorn","Ravenstein"]

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

def hole(gewerk, ort):
    url = "https://www.dasoertliche.de/Themen/%s/%s.html" % (
        urllib.parse.quote(gewerk), urllib.parse.quote(ort))
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "de-DE,de;q=0.9"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.read().decode("utf-8", "replace")
    except Exception as e:
        return None

def parse(s, gewerk, ort):
    out = []
    if not s: return out
    for m in re.finditer(r'\{"@type":"LocalBusiness".*?"geo":\{.*?\}\}', s):
        blob = m.group(0)
        try:
            d = json.loads(blob)
        except Exception:
            continue
        adr = d.get("address") or {}
        geo = d.get("geo") or {}
        try:
            lat, lon = float(geo.get("latitude")), float(geo.get("longitude"))
        except Exception:
            continue
        out.append({
            "name": d.get("name","").strip(),
            "tel": (d.get("telephone") or "").strip(),
            "strasse": (adr.get("streetAddress") or "").strip(),
            "plz": (adr.get("postalCode") or "").strip(),
            "ort": (adr.get("addressLocality") or "").strip(),
            "lat": lat, "lon": lon,
            "entfernung_km": round(km(LAUDA, (lat, lon)), 1),
            "gewerk_suche": gewerk, "ort_suche": ort,
            "detail_url": d.get("url",""),
        })
    return out

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        s = hole("Elektrohandwerk", "Tauberbischofsheim")
        r = parse(s, "Elektrohandwerk", "Tauberbischofsheim")
        print("Treffer:", len(r))
        for x in r[:5]:
            print("  %-42s %s %-22s %-18s %5.1f km" % (x["name"][:42], x["plz"], x["ort"][:22], x["tel"], x["entfernung_km"]))
        sys.exit(0)
    alle, seiten_ok, seiten_fehl = [], 0, 0
    for g in GEWERKE:
        for o in ORTE:
            s = hole(g, o)
            if s is None:
                seiten_fehl += 1; continue
            seiten_ok += 1
            alle.extend(parse(s, g, o))
            time.sleep(0.25)
        print("  %-28s fertig, Stand: %d Eintraege" % (g, len(alle)), flush=True)
    io.open("/private/tmp/claude-501/s/616503188907/scratchpad/hwk-daten/roh.json","w",encoding="utf-8").write(json.dumps(alle, ensure_ascii=False))
    print("Seiten ok %d, fehlgeschlagen %d, Rohtreffer %d" % (seiten_ok, seiten_fehl, len(alle)))
