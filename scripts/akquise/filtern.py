import json, io, re, collections
D = "/private/tmp/claude-501/s/616503188907/scratchpad/hwk-daten/"
roh = json.loads(io.open(D+"roh.json", encoding="utf-8").read())
print("Rohtreffer:", len(roh))

# 1) Zusammenfassen: gleicher Betrieb aus mehreren Rubriken -> ein Eintrag, Rubriken gesammelt
GEW = {"Elektrohandwerk":"Elektro","Elektroinstallationen":"Elektro","Elektrotechnik":"Elektro",
       "Heizungen":"Heizung/Sanitaer","Sanitaerinstallationen":"Heizung/Sanitaer",
       "Sanitaer":"Heizung/Sanitaer","Haustechnik":"Heizung/Sanitaer",
       "Bauunternehmen":"Bau","Zimmerei":"Zimmerei/Holzbau","Dachdeckerei":"Dachdecker",
       "Metallbau":"Metall","Schlossereien":"Metall","Schreinereien":"Schreinerei",
       "Garten--und-Landschaftsbau":"GaLaBau","Kfz-Werkstaetten":"Kfz",
       "Maler-und-Lackierer":"Maler"}
zus = {}
for r in roh:
    key = (re.sub(r'\s+',' ',r["name"]).strip().lower(), r["plz"], r["strasse"].lower())
    g = GEW.get(r["gewerk_suche"], r["gewerk_suche"])
    if key in zus:
        zus[key]["gewerke"].add(g)
        if not zus[key]["detail_url"]: zus[key]["detail_url"] = r["detail_url"]
    else:
        r = dict(r); r["gewerke"] = {g}; zus[key] = r
print("nach Zusammenfassen:", len(zus))

# 2) 60-km-Grenze um Lauda-Koenigshofen
innen = [b for b in zus.values() if b["entfernung_km"] <= 60]
print("innerhalb 60 km:", len(innen))

# 3) Firma Braun, Bad Mergentheim, Heizung Sanitaer -> raus (Yasins Ausschluss)
def ist_braun(b):
    n = b["name"].lower()
    if "braun" not in n: return False
    in_bm = "mergentheim" in b["ort"].lower() or b["plz"].startswith("979")
    shk = bool({"Heizung/Sanitaer"} & b["gewerke"])
    return in_bm and (shk or "sanit" in n or "heiz" in n or "haustechnik" in n)
raus = [b for b in innen if ist_braun(b)]
innen = [b for b in innen if not ist_braun(b)]
for b in raus:
    print("  ausgeschlossen:", b["name"], "|", b["strasse"], b["plz"], b["ort"], "|", sorted(b["gewerke"]))
if not raus: print("  (kein Braun-Treffer in den Verzeichnisdaten)")

# 4) Rechtsform als Groessenhinweis
def rechtsform(n):
    t = n.lower()
    if "gmbh & co. kg" in t or "gmbh & co.kg" in t: return "GmbH & Co. KG"
    if "gmbh" in t: return "GmbH"
    if re.search(r'\be\.?\s?k\.?\b', t): return "e.K."
    if " ohg" in t: return "OHG"
    if "gbr" in t: return "GbR"
    if " ag" in t.split("ag")[0]+"ag" and re.search(r'\bag\b', t): return "AG"
    return "Einzel/unklar"
for b in innen:
    b["rechtsform"] = rechtsform(b["name"])
    b["gewerke"] = sorted(b["gewerke"])
    b["gewerk"] = b["gewerke"][0]

innen.sort(key=lambda b: (b["entfernung_km"], b["name"]))
io.open(D+"gefiltert.json","w",encoding="utf-8").write(json.dumps(innen, ensure_ascii=False))

print("\n=== Verteilung nach Gewerk ===")
for g, n in collections.Counter(b["gewerk"] for b in innen).most_common():
    print("  %-18s %4d" % (g, n))
print("\n=== Rechtsform (Groessenhinweis) ===")
for g, n in collections.Counter(b["rechtsform"] for b in innen).most_common():
    print("  %-18s %4d" % (g, n))
print("\n=== Entfernungsringe ===")
for lo, hi in [(0,15),(15,30),(30,45),(45,60)]:
    print("  %2d bis %2d km: %4d" % (lo, hi, sum(1 for b in innen if lo < b["entfernung_km"] <= hi)))
print("\nEndstand gefiltert:", len(innen))
