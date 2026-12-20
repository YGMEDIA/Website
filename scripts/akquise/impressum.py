# Holt zu jedem Betrieb: Website (ueber die Oertliche-Detailseite), dann aus dem
# Impressum Inhaber/Geschaeftsfuehrer und E-Mail. Reine Textauswertung, nichts wird ausgefuehrt.
import json, re, io, sys, time, urllib.parse, urllib.request, html as htmllib

D = "/private/tmp/claude-501/s/616503188907/scratchpad/hwk-daten/"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

def sicher(url):
    """Umlaute im Pfad prozent-kodieren, sonst scheitert urllib an ASCII."""
    try:
        sp = urllib.parse.urlsplit(url)
        return urllib.parse.urlunsplit((
            sp.scheme, sp.netloc.encode("idna").decode("ascii") if any(ord(c) > 127 for c in sp.netloc) else sp.netloc,
            urllib.parse.quote(sp.path, safe="/%"),
            urllib.parse.quote(sp.query, safe="=&%?"), ""))
    except Exception:
        return url

def get(url, timeout=20):
    url = sicher(url)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "de-DE,de;q=0.9"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            ct = r.headers.get("Content-Type", "")
            if "html" not in ct and "text" not in ct:
                return None
            return r.read(900000).decode("utf-8", "replace")
    except Exception:
        return None

def text(s):
    s = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', s)
    s = re.sub(r'(?s)<[^>]+>', ' ', s)
    return re.sub(r'[ \t\xa0]+', ' ', htmllib.unescape(s))

BLACK = ("dasoertliche","adition","consentmanager","chatwerk","mapandroute","dtme.de",
         "krick.com","bahn.de","facebook","instagram","google","golocal","schema.org",
         "wipe.de","youtube","linkedin","xing","twitter","tiktok","whatsapp","apple.com",
         "gstatic","googleapis","cloudflare","jquery","bootstrapcdn","w3.org","gravatar",
         "usercentrics","etracker","matomo","doubleclick","11880","gelbeseiten","meinestadt",
         "wlw.de","werkenntdenbesten","provenexpert","trustedshops","cylex","yelp","goyellow")

def plausibel(host, firmenname):
    """Waehlt den Host, der am ehesten die Firmenseite ist."""
    kern = re.sub(r'[^a-z]', '', host.split('.')[-2] if host.count('.') >= 1 else host)
    worte = [re.sub(r'[^a-z]', '', w.lower()) for w in firmenname.split()]
    worte = [w for w in worte if len(w) >= 4 and w not in
             ("gmbh","kgaa","gesellschaft","beschraenkter","haftung","sohn","soehne","und")]
    for w in worte:
        if len(w) >= 4 and (w[:6] in kern or kern[:6] in w):
            return 2
    return 1

def website_von_oertliche(detail_url):
    if not detail_url: return ""
    s = get(detail_url)
    if not s: return ""
    name = ""
    m = re.search(r'"name":"([^"]{3,80})"', s)
    if m: name = m.group(1)
    kandidaten = {}
    for h in re.findall(r'https?://([a-z0-9][a-z0-9.-]*\.[a-z]{2,})', s, re.I):
        h = h.lower().rstrip('.')
        if any(b in h for b in BLACK): continue
        if h.count('.') > 3: continue
        kandidaten[h] = max(kandidaten.get(h, 0), plausibel(h, name))
    if not kandidaten: return ""
    best = sorted(kandidaten.items(), key=lambda kv: (-kv[1], len(kv[0])))[0][0]
    return "https://" + best

def impressum_url(basis, s):
    for m in re.finditer(r'href="([^"]*)"[^>]*>([^<]{0,60})', s, re.I):
        href, label = m.group(1), m.group(2).lower()
        if "impressum" in href.lower() or "impressum" in label or "imprint" in href.lower():
            return urllib.parse.urljoin(basis, href)
    return urllib.parse.urljoin(basis, "/impressum")

STOPP = {"HRB","HRA","Kontakt","Telefon","Fax","Telefax","Umsatzsteuer","Registergericht",
         "Amtsgericht","Sitz","Steuernummer","USt","UStIdNr","Handelsregister","Impressum",
         "Datenschutz","Adresse","Anschrift","Mail","E","Internet","Web","Geschaeftsfuehrer",
         "Inhaber","Vertreten","Verantwortlich","Redaktionell","Haftung","Gesellschaft",
         "Postfach","Strasse","Str","Tel","Mobil","Gewerbe","Handwerkskammer","Innung",
         "Berufsbezeichnung","Aufsichtsbehoerde","Kammer","Plattform","Streitbeilegung","Quelle",
         "GmbH","mbH","KG","AG","OHG","GbR","UG","Co","KGaA","eK","gGmbH","Firma","Betrieb"}

NAME = re.compile(
    r'(?:Gesch\u00e4ftsf\u00fchrer(?:in)?|Gesch\u00e4ftsf\u00fchrung|Inhaber(?:in)?|'
    r'Vertreten durch|Betriebsinhaber|Eigent\u00fcmer(?:in)?)\s*:?\s*'
    r'((?:(?:Dipl\.-?\s*Ing\.|Dipl\.|Dr\.|Ing\.|Herr|Frau)\s+)*'
    r'[A-Z\u00c4\u00d6\u00dc][\w\u00e4\u00f6\u00fc\u00df-]{1,}'
    r'(?:\s+[A-Z\u00c4\u00d6\u00dc][\w\u00e4\u00f6\u00fc\u00df-]{1,}){1,3})')
MAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]{2,}')

def saeubern(roh):
    """Schneidet Impressums-Vokabular hinter dem Namen ab."""
    if not roh: return ""
    teile = re.sub(r'\s+', ' ', roh).strip().split()
    titel, rest = [], []
    for t in teile:
        if t.rstrip('.') in ("Dipl", "Dr", "Ing", "Herr", "Frau") or t in ("Dipl.-Ing.",):
            titel.append(t); continue
        key = t.strip(".,;:()").replace("ä","ae").replace("ö","oe").replace("ü","ue")
        if key in STOPP or (len(key) <= 2 and not rest):
            break
        rest.append(t)
        if len(rest) == 3: break
    if len(rest) < 2: return ""
    return " ".join(titel + rest).strip(" .,;:")

def auswerten(u):
    s = get(u)
    if not s: return "", "", ""
    imp = impressum_url(u, s)
    si = get(imp) or s
    t = text(si)
    namen = []
    for nm in NAME.finditer(t):
        c = saeubern(nm.group(1))
        if c and c not in namen: namen.append(c)
        if len(namen) == 2: break
    name = ", ".join(namen)
    mails = [m for m in MAIL.findall(si) if not m.lower().endswith((".png",".jpg",".webp",".gif"))]
    mail = ""
    for m in mails:
        if not any(x in m.lower() for x in ("sentry","wixpress","example","domain.de","@2x")):
            mail = m; break
    return name, mail, imp

if __name__ == "__main__":
    betriebe = json.loads(io.open(D+"gefiltert.json", encoding="utf-8").read())
    # Vorrang: Kapitalgesellschaften (Geschaeftsfuehrer im Impressum Pflicht, Zielprofil 5-50 MA)
    VOR = {"GmbH", "GmbH & Co. KG", "AG", "OHG", "e.K."}
    ziel = [b for b in betriebe if b.get("rechtsform") in VOR]
    print("zu pruefen: %d von %d Betrieben" % (len(ziel), len(betriebe)), flush=True)
    for i, b in enumerate(ziel, 1):
        if b.get("geprueft"): continue
        w = b.get("website") or website_von_oertliche(b.get("detail_url",""))
        b["website"] = w
        if w:
            b["ansprechpartner"], b["email"], b["impressum"] = auswerten(w)
        b["geprueft"] = True
        if i % 25 == 0:
            io.open(D+"gefiltert.json","w",encoding="utf-8").write(json.dumps(betriebe, ensure_ascii=False))
            print("  %d/%d bearbeitet, bisher %d Ansprechpartner" % (i, len(ziel), sum(1 for x in betriebe if x.get("ansprechpartner"))), flush=True)
        time.sleep(0.4)
    io.open(D+"gefiltert.json","w",encoding="utf-8").write(json.dumps(betriebe, ensure_ascii=False))
    mit_ap = sum(1 for b in betriebe if b.get("ansprechpartner"))
    mit_mail = sum(1 for b in betriebe if b.get("email"))
    mit_web = sum(1 for b in betriebe if b.get("website"))
    print("fertig: %d Betriebe, davon %d mit Website, %d mit Ansprechpartner, %d mit E-Mail"
          % (len(betriebe), mit_web, mit_ap, mit_mail))
