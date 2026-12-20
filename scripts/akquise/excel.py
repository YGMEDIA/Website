import json, io, collections, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

D = "/private/tmp/claude-501/s/616503188907/scratchpad/hwk-daten/"
ZIEL = "/Users/yasingundogdu/Downloads/Neuer Ordner/Handwerksbetriebe-Lauda-60km.xlsx"

bs = json.loads(io.open(D+"gefiltert.json", encoding="utf-8").read())

KAPITAL = {"GmbH", "GmbH & Co. KG", "AG", "OHG", "e.K."}
def prio(b):
    k = b.get("rechtsform") in KAPITAL
    hat = bool(b.get("ansprechpartner")) and bool(b.get("email"))
    if k and hat and b["entfernung_km"] <= 30: return "A"
    if k and (hat or b.get("website")): return "B"
    if k: return "C"
    return "D"
for b in bs: b["prio"] = prio(b)
bs.sort(key=lambda b: ({"A":0,"B":1,"C":2,"D":3}[b["prio"]], b["entfernung_km"], b["name"]))

ARIAL   = "Arial"
KOPF    = Font(name=ARIAL, bold=True, color="FFFFFF", size=10)
KOPFBG  = PatternFill("solid", fgColor="1F4E5F")
NORMAL  = Font(name=ARIAL, size=10)
FETT    = Font(name=ARIAL, size=10, bold=True)
RAHMEN  = Border(bottom=Side(style="thin", color="D9D9D9"))
PRIOBG  = {"A": PatternFill("solid", fgColor="D5EDDC"),
           "B": PatternFill("solid", fgColor="FFF4D6"),
           "C": PatternFill("solid", fgColor="F2F2F2"),
           "D": PatternFill("solid", fgColor="FFFFFF")}

wb = Workbook()

# ---------- Blatt 1: Betriebe ----------
ws = wb.active; ws.title = "Betriebe"
SPALTEN = [("Nr.",5),("Prio",6),("Betrieb",42),("Gewerk",17),("weitere Rubriken",26),
           ("Rechtsform",15),("Ansprechpartner",26),("Strasse",26),("PLZ",7),("Ort",24),
           ("km",6),("Telefon",19),("E-Mail",32),("Website",30),
           ("Status",14),("Kontaktiert am",14),("Notiz",34)]
for i,(t,w) in enumerate(SPALTEN, 1):
    c = ws.cell(1, i, t); c.font = KOPF; c.fill = KOPFBG
    c.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True)
    ws.column_dimensions[get_column_letter(i)].width = w
ws.row_dimensions[1].height = 28

for n, b in enumerate(bs, 1):
    r = n + 1
    weitere = ", ".join(g for g in b.get("gewerke", []) if g != b["gewerk"])
    werte = [n, b["prio"], b["name"], b["gewerk"], weitere, b.get("rechtsform",""),
             b.get("ansprechpartner",""), b.get("strasse",""), b.get("plz",""), b.get("ort",""),
             b["entfernung_km"], b.get("tel",""), b.get("email",""),
             (b.get("website") or "").replace("https://",""), "", "", ""]
    for i, v in enumerate(werte, 1):
        c = ws.cell(r, i, v); c.font = NORMAL; c.border = RAHMEN
        if i == 2:
            c.fill = PRIOBG[b["prio"]]; c.font = FETT
            c.alignment = Alignment(horizontal="center")
        if i == 11: c.number_format = "0.0"
        if i in (9, 11): c.alignment = Alignment(horizontal="center")
    if b.get("email"):
        c = ws.cell(r, 13); c.hyperlink = "mailto:"+b["email"]; c.font = Font(name=ARIAL, size=10, color="0563C1", underline="single")
    if b.get("website"):
        c = ws.cell(r, 14); c.hyperlink = b["website"]; c.font = Font(name=ARIAL, size=10, color="0563C1", underline="single")

ws.freeze_panes = "C2"
ws.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(SPALTEN)), len(bs)+1)

# ---------- Blatt 2: Legende ----------
wl = wb.create_sheet("Legende")
wl.column_dimensions["A"].width = 24; wl.column_dimensions["B"].width = 96
zeilen = [
 ("Handwerksbetriebe im Umkreis von 60 km um Lauda-Koenigshofen", ""),
 ("", ""),
 ("Stand", datetime.date.today().strftime("%d.%m.%Y")),
 ("Betriebe gesamt", len(bs)),
 ("Quelle", "Das Oertliche, Branchenrubriken je Gewerk und Ort. Je Eintrag Name, Anschrift, "
            "Telefon und Koordinaten aus den strukturierten Daten der Verzeichnisseiten."),
 ("Entfernung", "Luftlinie zum Ortsmittelpunkt Lauda-Koenigshofen (49.5656 N, 9.7036 O), aus den "
                "Koordinaten des Eintrags berechnet. Nicht Fahrstrecke."),
 ("Ansprechpartner", "Aus dem Impressum der Firmenwebsite gelesen (Geschaeftsfuehrer, Inhaber, "
                     "Vertreten durch). Nur fuer Kapitalgesellschaften erhoben, dort ist die Angabe Pflicht."),
 ("", ""),
 ("Prio A", "Kapitalgesellschaft, Ansprechpartner und E-Mail vorhanden, bis 30 km. Direkt anschreibbar."),
 ("Prio B", "Kapitalgesellschaft mit Website, Ansprechpartner oder E-Mail teilweise vorhanden."),
 ("Prio C", "Kapitalgesellschaft ohne auffindbare Website. Telefonisch angehen."),
 ("Prio D", "Einzelunternehmen oder Rechtsform unklar. Oft unter fuenf Beschaeftigte und damit "
            "ausserhalb des Zielprofils des Company Brain (5 bis 50)."),
 ("", ""),
 ("Ausgeschlossen", "Braun Heizungs- und Sanitaertechnik GmbH, Bad Mergentheimer Str. 11, "
                    "97980 Bad Mergentheim. Auf Weisung nicht in der Liste."),
 ("", ""),
 ("Spalten zum Ausfuellen", "Status, Kontaktiert am, Notiz. Alles andere ist Recherchestand."),
 ("Pruefen vor dem Versand", "Ansprechpartner und E-Mail stammen aus automatisch gelesenen Impressen. "
                             "Vor einer persoenlichen Anrede kurz gegenpruefen."),
]
for i,(a,b2) in enumerate(zeilen, 1):
    ca = wl.cell(i,1,a); ca.font = FETT if a and not a.startswith("Handwerks") else Font(name=ARIAL, size=12, bold=True)
    cb = wl.cell(i,2,b2); cb.font = NORMAL; cb.alignment = Alignment(wrap_text=True, vertical="top")
    if a.startswith("Prio"): ca.fill = PRIOBG.get(a.split()[1], PRIOBG["D"])
wl.cell(1,1).font = Font(name=ARIAL, size=14, bold=True)

# ---------- Blatt 3: Auswertung ----------
wa = wb.create_sheet("Auswertung")
wa.column_dimensions["A"].width = 30; wa.column_dimensions["B"].width = 12
def block(ws_, start, titel, paare):
    c = ws_.cell(start,1,titel); c.font = Font(name=ARIAL, size=11, bold=True); c.fill = KOPFBG; c.font = KOPF
    ws_.cell(start,2,"Anzahl").font = KOPF; ws_.cell(start,2).fill = KOPFBG
    for j,(k,v) in enumerate(paare, 1):
        ws_.cell(start+j,1,k).font = NORMAL
        ws_.cell(start+j,2,v).font = NORMAL
    return start + len(paare) + 2
z = 1
z = block(wa, z, "Nach Gewerk", collections.Counter(b["gewerk"] for b in bs).most_common())
z = block(wa, z, "Nach Prioritaet", sorted(collections.Counter(b["prio"] for b in bs).items()))
z = block(wa, z, "Nach Entfernung", [("%d bis %d km" % (lo,hi), sum(1 for b in bs if lo < b["entfernung_km"] <= hi))
                                      for lo,hi in [(0,15),(15,30),(30,45),(45,60)]])
z = block(wa, z, "Nach Rechtsform", collections.Counter(b.get("rechtsform","") for b in bs).most_common())
z = block(wa, z, "Datenstand", [("mit Website", sum(1 for b in bs if b.get("website"))),
                                 ("mit Ansprechpartner", sum(1 for b in bs if b.get("ansprechpartner"))),
                                 ("mit E-Mail", sum(1 for b in bs if b.get("email")))])
top = collections.Counter(b["ort"].split("-")[0].split(",")[0].strip() for b in bs).most_common(15)
block(wa, z, "Groesste Orte", top)

wb.save(ZIEL)
print("gespeichert:", ZIEL)
print("Betriebe:", len(bs))
for p, n in sorted(collections.Counter(b["prio"] for b in bs).items()):
    print("  Prio %s: %4d" % (p, n))
