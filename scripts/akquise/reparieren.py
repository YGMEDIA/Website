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
