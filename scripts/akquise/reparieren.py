#!/usr/bin/env python3
"""Bereinigt Fremdkontakte und Parsing-Muell in der Betriebsliste.

Zwei Fehlerklassen, die beim ersten Lauf (2026-12-20) durchrutschten:

1. Website-Dienstleister und Verlage. Viele Handwerksbetriebe lassen ihre Seite
   von Sellwerk, Sutter Local Media, der Schlueterschen oder dem TVG-Verlag
   bauen. Deren Impressum steht dann auf der Betriebsseite, also hat der
   Extraktor die Mailadresse und den Ansprechpartner des Dienstleisters
   eingesammelt. Erkennbar daran, dass derselbe Kontakt bei vielen
   verschiedenen Betrieben auftaucht.

2. Aus Quelltext geparste Pseudo-Adressen. Google-Fonts-URLs
   (family=Inter:wght@100..900) und npm-Paketnamen (splide@4.1.4) enthalten ein
   @ und wurden als Mailadresse gelesen.

3. Angeklebte Impressums-Woerter (2026-12-21). Steht im Impressum
   "info@betrieb.deWebsite: ..." ohne Trennzeichen, las der Extraktor
   "info@betrieb.deWebsite". Die Adresse ist richtig, nur zu lang, also wird
   sie abgeschnitten statt geloescht. mail_gueltig() allein fand das nicht,
   weil "deWebsite" formal eine Buchstaben-TLD ist. Sieben solcher Adressen
   waeren beim Versand gebounct.

4. Platzhalter aus Website-Vorlagen und Herstelleradressen (2026-12-21).
   "max.muster@mann.de" stammt aus einer nicht fertig ausgefuellten Vorlage,
   "kontakt-citroen@citroen.com" ist die Adresse des Autoherstellers, nicht
   die des Autohauses. Beide gehoeren geleert.

Ausserdem markiert der Lauf Dubletten: Betriebe, die mit derselben Mailadresse
und Website mehrfach in der Liste stehen, weil das Verzeichnis sie unter zwei
Anschriften oder zwei Firmierungen fuehrt. Sie werden nicht geloescht, sondern
in der Notiz-Spalte vermerkt, damit die naechste Charge sie nicht doppelt
bearbeitet.

Statt einer Namensliste von Anbietern (die nie vollstaendig wird) greift hier
eine generische Regel: Ein Kontakt, den sich mehrere Betriebe an verschiedenen
Anschriften teilen, gehoert keinem von ihnen.

ACHTUNG openpyxl: Die Mail- und Website-Zellen tragen Hyperlinks. Wird nur
cell.value auf None gesetzt, bleibt der Hyperlink stehen und openpyxl schreibt
beim Speichern dessen Ziel als neuen Zellwert. Aus einer geloeschten Adresse
wird dann "mailto:beratung@sellwerk.de". Deshalb immer leeren() benutzen, das
Wert und Hyperlink gemeinsam entfernt.
"""
import re, sys
from collections import defaultdict
from openpyxl import load_workbook

PFAD = "/Users/yasingundogdu/Downloads/Neuer Ordner/Handwerksbetriebe-Lauda-60km.xlsx"
GETEILT_AB = 3          # ab so vielen verschiedenen Anschriften gilt ein Kontakt als fremd
KAPITAL = {"GmbH", "GmbH & Co. KG", "AG", "OHG", "e.K."}

# Woerter, die im Impressum direkt hinter der Mailadresse stehen koennen
ANGEKLEBT = (r'(?i)^([\w.%+-]+@[\w.-]+?\.(?:de|com|net|org|eu|info|biz|at|ch))'
             r'(?:www\.|internet|website|web|homepage|handelsregister|registergericht|'
             r'vertreten|telefon|tel\.|fax|ust|umsatzsteuer|geschaeft|inhaber)')
# Ziffern vor dem lokalen Teil: im Impressum klebt die Telefonnummer an der Adresse
# ("...3536731office@betrieb.de"). Nur Ziffern abschneiden, nie Buchstaben: ein
# vermeintliches Praefix wie "web" in "weblocator@krick.com" ist ein echter lokaler Teil.
VORNE = (r'(?i)^\d{2,}(?=(info|office|kontakt|mail|buero|service|verwaltung|'
         r'zentrale|post|firma)@)')
# Platzhalter aus unausgefuellten Website-Vorlagen
PLATZHALTER = (r'(?i)(max\.?muster|mustermann|musterfrau|beispiel@|example\.|'
               r'^test@|ihre-?mail|deine-?mail|name@domain|info@domain|@domain\.)')
# Domains, hinter denen nie ein Handwerksbetrieb steckt. Die statistische Regel oben
# (GETEILT_AB) faengt nur Kontakte, die sich mehrere Betriebe teilen; ein Dienstleister,
# der genau einmal vorkommt, rutscht durch. Am 2026-12-21 so gefunden: krick.com
# (Online-Marketing-Verlag), hirsch-woelfl.de (Website-Agentur fuer Kommunen) und
# dpo@wordpress.org, der Datenschutzbeauftragte von WordPress aus dem Datenschutztext.
NIE_BETRIEB = {"wordpress.org", "wordpress.com", "krick.com", "hirsch-woelfl.de",
               "sellwerk.de", "sutter-local-media.de", "schluetersche.de", "tvg-verlag.de",
               "googlemail.com", "w3.org", "gstatic.com", "jquery.com", "cloudflare.com",
               "automattic.com", "wix.com", "jimdo.com", "ionos.de", "strato.de"}
# Autohersteller: deren Adresse steht auf Vertragshaendler-Seiten statt der eigenen
HERSTELLER = (r'(?i)@(citroen|volkswagen|vw|opel|ford|renault|peugeot|fiat|toyota|'
              r'nissan|hyundai|kia|mazda|seat|skoda|dacia|suzuki|mitsubishi|honda|'
              r'mercedes-benz|bmw|audi)\.')

def norm(wert):
    """Vergleichsform eines Kontakts. Muss beim Zaehlen UND beim Abgleich
    dieselbe sein, sonst findet der Abgleich die gezaehlten Fremdkontakte nicht."""
    t = str(wert).strip().lower()
    if t.startswith("mailto:"): t = t[7:]
    if t.startswith("http://"): t = t[7:]
    if t.startswith("https://"): t = t[8:]
    return t.rstrip("/")


def leeren(zelle):
    """Wert UND Hyperlink entfernen, sonst kehrt das Linkziel als Wert zurueck."""
    zelle.value = None
    zelle.hyperlink = None


def mail_gueltig(e):
    """Verlangt eine echte Domain mit Buchstaben-TLD."""
    e = norm(e)
    if not e or e.count("@") != 1: return False
    lokal, dom = e.split("@")
    if not lokal or "." not in dom: return False
    tld = dom.rsplit(".", 1)[-1]
    if not (tld.isalpha() and 2 <= len(tld) <= 24): return False
    if re.search(r'\d', dom.rsplit(".", 1)[0].split(".")[-1] or ""): pass
    if re.match(r'^[\d.]+$', dom.rsplit(".", 1)[0]): return False   # splide@4.1.4
    if ".." in dom or dom.startswith(".") or dom.endswith("."): return False
    return True

def mail_kuerzen(e):
    """Schneidet ein angeklebtes Impressums-Wort ab. Gibt None, wenn nichts anzupassen ist."""
    m = re.match(ANGEKLEBT, str(e).strip())
    return m.group(1) if m else None


def prio(rechtsform, ap, email, website, km):
    k = rechtsform in KAPITAL
    hat = bool(ap) and bool(email)
    if k and hat and km <= 30: return "A"
    if k and (hat or website): return "B"
    if k: return "C"
    return "D"

def main():
    wb = load_workbook(PFAD)
    ws = wb["Betriebe"]
    kopf = [c.value for c in ws[1]]
    S = {n: kopf.index(n) + 1 for n in kopf}
    zeilen = range(2, ws.max_row + 1)

    # Schritt 1: zaehlen, wie viele verschiedene Anschriften je Kontakt
    orte = defaultdict(set)
    for r in zeilen:
        schluessel = (str(ws.cell(r, S["Strasse"]).value).lower(),
                      str(ws.cell(r, S["PLZ"]).value))
        for feld in ("E-Mail", "Website", "Ansprechpartner"):
            w = ws.cell(r, S[feld]).value
            if w: orte[(feld, norm(w))].add(schluessel)

    fremd = {k for k, v in orte.items() if len(v) >= GETEILT_AB}

    # Schritt 2: bereinigen und Prio neu setzen
    zahl = defaultdict(int)
    for r in zeilen:
        for feld in ("E-Mail", "Website", "Ansprechpartner"):
            w = ws.cell(r, S[feld]).value
            if w and (feld, norm(w)) in fremd:
                leeren(ws.cell(r, S[feld]))
                zahl[feld + " fremd"] += 1
        e = ws.cell(r, S["E-Mail"]).value
        if e:
            ohne = re.sub(VORNE, "", str(e).strip())
            if ohne != str(e).strip():
                ws.cell(r, S["E-Mail"]).value = ohne
                ws.cell(r, S["E-Mail"]).hyperlink = None
                zahl["E-Mail Praefix weg"] += 1
                e = ohne
            kurz = mail_kuerzen(e)
            if kurz and kurz != str(e).strip():
                ws.cell(r, S["E-Mail"]).value = kurz
                ws.cell(r, S["E-Mail"]).hyperlink = None
                zahl["E-Mail gekuerzt"] += 1
                e = kurz
        if e and re.search(PLATZHALTER, str(e)):
            leeren(ws.cell(r, S["E-Mail"]))
            zahl["E-Mail Platzhalter"] += 1
            e = None
        if e and str(e).split("@")[-1].strip().lower().rstrip(".") in NIE_BETRIEB:
            leeren(ws.cell(r, S["E-Mail"]))
            zahl["E-Mail Dienstleister"] += 1
            e = None
        if e and re.search(HERSTELLER, str(e)):
            leeren(ws.cell(r, S["E-Mail"]))
            zahl["E-Mail Hersteller"] += 1
            e = None
        if e and not mail_gueltig(e):
            leeren(ws.cell(r, S["E-Mail"]))
            zahl["E-Mail ungueltig"] += 1
        w = ws.cell(r, S["Website"]).value
        if w and str(w).strip().lower().startswith(("mailto:", "http://mailto")):
            leeren(ws.cell(r, S["Website"]))
            zahl["Website Altlast"] += 1
        alt = ws.cell(r, S["Prio"]).value
        neu = prio(ws.cell(r, S["Rechtsform"]).value,
                   ws.cell(r, S["Ansprechpartner"]).value,
                   ws.cell(r, S["E-Mail"]).value,
                   ws.cell(r, S["Website"]).value,
                   ws.cell(r, S["km"]).value or 999)
        if alt != neu:
            ws.cell(r, S["Prio"]).value = neu
            zahl["Prio geaendert"] += 1

    # Schritt 2b: Dubletten vermerken, nicht loeschen
    gleich = defaultdict(list)
    for r in zeilen:
        e, w = ws.cell(r, S["E-Mail"]).value, ws.cell(r, S["Website"]).value
        if e and w:
            gleich[(norm(e), norm(w))].append(r)
    for rs in gleich.values():
        if len(rs) < 2:
            continue
        erste = rs[0]
        for r in rs[1:]:
            z = ws.cell(r, S["Notiz"])
            hinweis = "Dublette von Zeile %d (%s)" % (
                erste, str(ws.cell(erste, S["Betrieb"]).value)[:40])
            if hinweis not in str(z.value or ""):
                z.value = (str(z.value) + " · " if z.value else "") + hinweis
                zahl["Dublette vermerkt"] += 1

    # Schritt 3: Auswertungsblatt nachziehen
    if "Auswertung" in wb.sheetnames:
        aw = wb["Auswertung"]
        p = defaultdict(int)
        for r in zeilen: p[ws.cell(r, S["Prio"]).value] += 1
        for r in range(1, aw.max_row + 1):
            a = str(aw.cell(r, 1).value or "")
            for stufe in "ABCD":
                if a.strip() in ("Prio " + stufe, stufe):
                    aw.cell(r, 2).value = p[stufe]
    wb.save(PFAD)

    for k in sorted(zahl): print("  %-22s %4d" % (k + ":", zahl[k]))
    p = defaultdict(int)
    wb2 = load_workbook(PFAD); w2 = wb2["Betriebe"]
    for r in range(2, w2.max_row + 1): p[w2.cell(r, S["Prio"]).value] += 1
    print("  Prio jetzt: " + "  ".join("%s %d" % (s, p[s]) for s in "ABCD"))

if __name__ == "__main__":
    main()
