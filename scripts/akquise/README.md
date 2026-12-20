# Akquise-Werkzeuge: Betriebslisten nach Region

Gebaut am 2026-12-20 für die Company-Brain-Akquise. Erzeugt aus öffentlichen
Branchenverzeichnissen eine Betriebsliste mit Anschrift, Telefon, Ansprechpartner
und E-Mail, gefiltert nach Luftlinien-Umkreis.

## Ablauf

```
python3 -I sammeln.py      # Verzeichnisseiten abrufen, JSON-LD parsen  -> roh.json
python3 -I filtern.py      # Duplikate zusammenfassen, Umkreis, Ausschluesse -> gefiltert.json
python3 -I impressum.py    # Website + Impressum je Kapitalgesellschaft -> Ansprechpartner, E-Mail
<venv>/bin/python excel.py # Arbeitsmappe mit Liste, Legende, Auswertung
```

`excel.py` braucht openpyxl, das Homebrew-Python global sperrt (PEP 668):
`python3 -m venv venv && venv/bin/pip install openpyxl`.

## Anpassen für eine andere Region

In `sammeln.py`: `LAUDA` auf die Zielkoordinaten setzen, `ORTE` auf die Orte der
Region, `GEWERKE` auf die gesuchten Rubriken. In `filtern.py` die Umkreisgrenze
(`<= 60`) und die Ausschlussregel `ist_braun` anpassen.

## Was die Werkzeuge leisten und was nicht

- Die **Koordinaten** stehen im JSON-LD der Verzeichnisseiten, daher ist der Umkreis
  exakt gerechnet und nicht nach Landkreisen geschaetzt. Es ist **Luftlinie**, nicht
  Fahrstrecke.
- **Ansprechpartner** werden nur fuer Kapitalgesellschaften erhoben: dort ist die
  Angabe im Impressum Pflicht. Trefferquote beim ersten Lauf 339 von 687.
- **Mitarbeiterzahl steht in keiner Quelle.** Als Ersatz dient die Rechtsform:
  GmbH und GmbH & Co. KG sprechen fuer Substanz, ein Name ohne Zusatz oft fuer einen
  Einzelunternehmer. Das Zielprofil des Company Brain sind 5 bis 50 Beschaeftigte.
- Die Namen sind **maschinell aus Impressen gelesen**. Vor einer persoenlichen Anrede
  gegenpruefen: ein Impressum nennt manchmal den Webmaster statt des Chefs.

## Technische Fallstricke, die Zeit gekostet haben

1. **Umlaute in URLs.** Die Detailseiten haben Umlaute im Pfad; `urllib` wirft dort
   `UnicodeEncodeError`, `curl` nicht. Loesung: `sicher()` in `impressum.py`
   prozent-kodiert den Pfad vor dem Abruf.
2. **Die Firmenseite steht nicht in einem `href`.** Sie taucht nur als Host irgendwo
   im Seitenquelltext auf. Loesung: alle externen Hosts sammeln, Tracker, Social und
   Portale per Sperrliste entfernen, den Rest gegen den Firmennamen auf Aehnlichkeit
   pruefen.
3. **Impressums-Vokabular klebt am Namen.** "Hermann Utz HRB", "Felix Kuhn
   Postanschrift". Loesung: Stoppwortliste plus Nachputzen; Eintraege mit Ziffern,
   Strassen oder Firmenkuerzeln werden verworfen.
4. **`-I` verhindert den Import lokaler Module.** Die Skripte laufen deshalb
   eigenstaendig, nicht als Modul. Code und heruntergeladene Daten liegen bewusst in
   getrennten Verzeichnissen.
