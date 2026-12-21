#!/usr/bin/env python3
"""Holt die Website eines Betriebs und zieht die Signale heraus, die ueber
Qualifikation und Aufhaenger entscheiden.

Vor jeder Mail Pflicht, aus zwei Gruenden:

1. **Qualifikation.** Die Branchenrubriken der Verzeichnisse sind unzuverlaessig.
   Unter "Heizung/Sanitaer" stand schon eine Versicherungsagentur, unter "Elektro"
   ein Wildkamera-App-Anbieter und eine Baeckerei mit 650 Mitarbeitern. Von 62
   geprueften Prio-A-Betrieben waren 32 brauchbar, also gut die Haelfte.
2. **Betriebsgroesse.** Die Mitarbeiterzahl fuehrt keine oeffentliche Quelle. Sie
   steht nur da, wo ein Betrieb sie selbst nennt, also auf der eigenen Website.
   Zielkorridor sind 8 bis 25 Beschaeftigte (Begruendung in
   brain/07-material/mails-prio-a/00-UEBERSICHT.md).

ACHTUNG gzip: Manche Server komprimieren, ohne dass der Client danach fragt, und
urllib dekomprimiert nicht von sich aus. Ohne die Behandlung des Content-Encoding
in holen() sieht brauchbarer Text wie kaputte Bytes aus, als waere die Website
defekt. Das hat am 2026-12-21 beinahe zwei gute Meisterbetriebe aus der Liste
geworfen (Barta, Martin Haustechnik).

ACHTUNG Zeichensatz: Nicht jede Seite ist UTF-8. Aeltere liefern ISO-8859-1 oder
-15; hart als UTF-8 gelesen werden Umlaute zu Fragezeichen. Siehe zeichensatz().

ACHTUNG kein HTML: Ohne Pruefung des Content-Type landen die Bytes eines Favicons
als Text im Seitentext. Am 2026-12-21 steckten so 1700 Zeichen PNG in zwei
Auswertungen.

Aufruf:  python3 websites.py ziele.json
         ziele.json ist eine Liste von Objekten mit mindestens "name" und "website".
         Ergebnis wird in dieselbe Datei zurueckgeschrieben: "seitentext", "signale",
         "status".
"""
import gzip, html as H, json, io, os, re, sys, tempfile, time
import urllib.parse, urllib.request, zlib

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

SIGNALE = {
 "Mitarbeiter": r'((?:rund |ca\.? |etwa |über |mehr als )?\d{1,3}\s*(?:Mitarbeiter\w*|'
                r'Beschäftigte\w*|Kolleg\w+|Angestellte\w*|Mann stark|köpfige))',
 "Gegruendet":  r'((?:seit|gegründet|Gründung)\s*(?:im Jahre?\s*)?(?:19|20)\d{2})',
 "Generation":  r'((?:in\s+)?(?:erster|zweiter|dritter|vierter|fünfter|[2-5]\.)\s+Generation)',
 "Ausbildung":  r'(Auszubildende\w*|Ausbildungsbetrieb|Azubi\w*|bilden\w*\s+aus|Lehrling\w*)',
 "Zertifikat":  r'(Meisterbetrieb|Innungsbetrieb|Fachbetrieb|ISO\s*9001)',
 # Warnzeichen: deutet auf Konzern, Kette oder Franchise statt Handwerksbetrieb
 "Warnung":     r'(Niederlassung\w*|Zentrale|weltweit|international|Tochtergesellschaft|'
                r'Holding|Franchise|Partnerbetrieb\w*|unsere Standorte)',
}


def sicher(u):
    """Umlaute im Pfad prozent-kodieren, sonst scheitert urllib an ASCII."""
    if "://" not in u:
        u = "https://" + u
    sp = urllib.parse.urlsplit(u)
    return urllib.parse.urlunsplit((sp.scheme, sp.netloc,
                                    urllib.parse.quote(sp.path, safe="/%"), "", ""))


def holen(u, timeout=25, nur_html=True):
    """Laedt eine Seite, dekomprimiert sie und dekodiert sie im richtigen Zeichensatz.

    nur_html: wirft alles weg, was kein HTML ist. Ohne das landen die Bytes eines
    Favicons als Text im Seitentext und verfaelschen die Auswertung.
    """
    req = urllib.request.Request(sicher(u), headers={
        "User-Agent": UA, "Accept-Language": "de-DE,de;q=0.9",
        "Accept-Encoding": "gzip, deflate"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        roh = r.read(700000)
        enc = (r.headers.get("Content-Encoding") or "").lower()
        ct = (r.headers.get("Content-Type") or "").lower()
    if enc == "gzip":
        roh = gzip.decompress(roh)
    elif enc == "deflate":
        try:
            roh = zlib.decompress(roh)
        except zlib.error:
            roh = zlib.decompress(roh, -zlib.MAX_WBITS)
    if nur_html and ct and "html" not in ct and "xml" not in ct:
        raise ValueError("kein HTML, sondern %s" % ct.split(";")[0])
    return roh.decode(zeichensatz(ct, roh), "replace")


def zeichensatz(content_type, roh):
    """Welcher Zeichensatz gilt: erst der Header, dann das Meta-Tag, sonst UTF-8.

    Aeltere Seiten liefern ISO-8859-1 oder -15. Hart als UTF-8 gelesen wird daraus
    'M\ufffdglichkeit' statt 'Moeglichkeit', und Umlaute in Namen und Orten gehen
    kaputt. Gefunden am 2026-12-21 an einer Frames-Seite von 1990er-Machart.
    """
    m = re.search(r'charset=["\']?([\w-]+)', content_type or "", re.I)
    if not m:
        m = re.search(rb'charset=["\']?([\w-]+)', roh[:4000], re.I)
        if m:
            m = re.match(r'(.*)', m.group(1).decode("ascii", "replace"))
    name = (m.group(1) if m else "utf-8").strip().lower()
    if name in ("", "none"):
        name = "utf-8"
    try:
        "x".encode(name)
    except LookupError:
        name = "utf-8"
    # Als UTF-8 deklariert, aber nicht dekodierbar: dann ist es fast immer Latin-1.
    if name.startswith("utf"):
        try:
            roh.decode(name)
        except UnicodeDecodeError:
            name = "iso-8859-15"
    return name


def text(s):
    s = re.sub(r'(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>', ' ', s)
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'(?s)<[^>]+>', ' ', s))).strip()


def unterseiten(basis, s, hoechstens=4):
    """Ueber uns, Leistungen, Team: dort stehen Groesse und Geschichte."""
    host = urllib.parse.urlsplit(sicher(basis)).netloc
    raus = []
    for m in re.finditer(r'href="([^"]{2,120})"', s, re.I):
        h = m.group(1)
        if not re.search(r'(ueber-uns|über-uns|about|unternehmen|firma|team|leistung|'
                         r'service|referenz|projekt|historie|geschichte|karriere|jobs)',
                         h, re.I):
            continue
        # Bilder, Schriften und Downloads enthalten kein Wort ueber den Betrieb.
        if re.search(r'\.(png|jpe?g|gif|svg|webp|ico|pdf|zip|woff2?|ttf|eot|mp4|css|js)'
                     r'($|[?#])', h, re.I):
            continue
        u = urllib.parse.urljoin(sicher(basis), h)
        if host in u and u not in raus:
            raus.append(u)
    return raus[:hoechstens]


def auswerten(t):
    gefunden = {}
    for name, muster in SIGNALE.items():
        treffer = []
        for x in re.findall(muster, t, re.I):
            x = re.sub(r'\s+', ' ', x).strip()
            if x.lower() not in [y.lower() for y in treffer]:
                treffer.append(x)
        if treffer:
            gefunden[name] = treffer[:3]
    return gefunden


def atomar_schreiben(pfad, inhalt):
    """Erst temporaer, dann umbenennen. Ein Abbruch laesst die alte Datei intakt."""
    d = os.path.dirname(os.path.abspath(pfad))
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    with io.open(fd, "w", encoding="utf-8") as f:
        f.write(inhalt)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, pfad)


def main(pfad):
    ziele = json.loads(io.open(pfad, encoding="utf-8").read())
    for z in ziele:
        w = z.get("website")
        if not w:
            z["status"] = "keine Website"
            continue
        try:
            start = holen(w)
        except Exception as e:
            z["status"] = "nicht erreichbar: %s" % e
            print("  %-36s NICHT ERREICHBAR" % z["name"][:36], flush=True)
            continue
        teile = [text(start)[:6000]]
        for u in unterseiten(w, start):
            try:
                teile.append("\n--- %s ---\n" % u.split("/")[-1][:40] + text(holen(u))[:4000])
            except Exception:
                pass
            time.sleep(0.3)
        z["seitentext"] = "\n".join(teile)[:18000]
        z["signale"] = auswerten(z["seitentext"])
        z["status"] = "ok"
        warn = ""
        if "Warnung" in z["signale"]:
            warn = "   WARNUNG: " + " · ".join(z["signale"]["Warnung"])
        print("  %-36s %6d Zeichen%s" % (z["name"][:36], len(z["seitentext"]), warn), flush=True)
        time.sleep(0.4)
    atomar_schreiben(pfad, json.dumps(ziele, ensure_ascii=False))
    print("fertig: %d von %d erreichbar" % (
        sum(1 for z in ziele if z.get("status") == "ok"), len(ziele)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ziele.json")
