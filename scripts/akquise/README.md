# Akquise-Werkzeuge: Betriebslisten nach Region

Gebaut am 2026-12-20 für die Company-Brain-Akquise. Erzeugt aus öffentlichen
Branchenverzeichnissen eine Betriebsliste mit Anschrift, Telefon, Ansprechpartner
und E-Mail, gefiltert nach Luftlinien-Umkreis.

## Ablauf

### Liste bauen, einmal je Region
```
python3 -I sammeln.py      # Verzeichnisseiten abrufen, JSON-LD parsen  -> roh.json
python3 -I filtern.py      # Duplikate zusammenfassen, Umkreis, Ausschluesse -> gefiltert.json
python3 -I impressum.py    # Website + Impressum je Kapitalgesellschaft -> Ansprechpartner, E-Mail
<venv>/bin/python excel.py # Arbeitsmappe mit Liste, Legende, Auswertung
```

### Liste bereinigen, nach jedem impressum.py-Lauf Pflicht
```
<venv>/bin/python reparieren.py   # Fremdkontakte und Parsing-Muell entfernen, Prio neu
```
Beim ersten Lauf gehoerten **109 der 469 Mailadressen nicht den Betrieben**, sondern
ihren Website-Dienstleistern (Sellwerk 49x, Sutter Local Media 14x, Schluetersche 12x,
TVG-Verlag 10x), deren Impressum auf der Betriebsseite mitsteht. Dazu 18 Adressen, die
aus Google-Fonts-URLs und npm-Paketnamen geparst waren (`wght@100..900`,
`splide@4.1.4`). Laeuft idempotent, also gefahrlos mehrfach.

### Vor dem Versand, je fertiger Mail
```
for f in brain/07-material/mails-prio-a/[0-9][0-9]-*.txt; do
  d=$(head -1 "$f" | sed 's/^An: *//'); dig +short MX "${d##*@}" | head -1
done
```
Eine Domain ohne MX-Eintrag nimmt keine Mail an, die Mail bouncet. Am 2026-12-21 waren
alle 41 Empfaengerdomains in Ordnung, aber sieben Adressen in der Liste waren es nicht
(siehe Fallstrick 5).

### Vor jeder Mail, je Betrieb
```
python3 websites.py ziele.json    # Website lesen, Signale ziehen, Warnzeichen melden
```
Liefert Mitarbeiterzahl, Gruendungsjahr, Generation, Ausbildung, Zertifikate und
Warnzeichen (Niederlassung, weltweit, Franchise). Ersetzt keine Entscheidung, sondern
liefert die Grundlage dafuer. Wer schon geprueft wurde, steht in `geprueft.txt`, eine
Zeile je Betrieb; die naechste Charge waehlt darueber reproduzierbar nur neue aus.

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
- **Mitarbeiterzahl steht in keiner Quelle.** In der Liste dient die Rechtsform als
  Ersatz: GmbH und GmbH & Co. KG sprechen fuer Substanz, ein Name ohne Zusatz oft fuer
  einen Einzelunternehmer. Die echte Zahl steht nur dort, wo ein Betrieb sie selbst
  nennt, also auf der eigenen Website: dafuer `websites.py`.
- **Zielkorridor 8 bis 25 Beschaeftigte** (seit 2026-12-20, Begruendung in
  `brain/07-material/mails-prio-a/00-UEBERSICHT.md`). Darunter fehlt der Leidensdruck,
  darueber entscheidet nicht mehr einer allein.
- **Eine Verzeichnisrubrik ist keine Qualifikation.** Unter "Heizung/Sanitaer" stand
  eine Versicherungsagentur, unter "Elektro" ein Wildkamera-App-Anbieter und eine
  Baeckerei mit 650 Mitarbeitern. Von 62 geprueften Prio-A-Betrieben waren 32
  brauchbar, also gut die Haelfte.
- Die Namen sind **maschinell aus Impressen gelesen**. Vor einer persoenlichen Anrede
  gegenpruefen: ein Impressum nennt manchmal den Webmaster statt des Chefs.

## Technische Fallstricke, die Zeit gekostet haben

0. **Nicht jede Seite ist UTF-8.** Aeltere Auftritte liefern ISO-8859-1 oder -15. Hart
   als UTF-8 gelesen wird aus "Moeglichkeit" ein Wort mit Fragezeichen, und Umlaute in
   Namen und Orten gehen kaputt. Loesung: `zeichensatz()` in `websites.py` wertet
   Header und Meta-Tag aus und faellt bei undekodierbarem UTF-8 auf Latin-15 zurueck.
0. **Was kein HTML ist, gehoert nicht in die Auswertung.** Ohne Pruefung des
   Content-Type sammelt der Unterseiten-Sucher Favicons ein und wertet deren Bytes als
   Text aus. Am 2026-12-21 steckten so je 1700 Zeichen PNG in zwei Auswertungen.
0. **gzip ohne Nachfrage.** Manche Server komprimieren, auch wenn der Client kein
   `Accept-Encoding` sendet, und `urllib` dekomprimiert nicht von sich aus. Der Text
   sieht dann wie kaputte Bytes aus, als waere die Website defekt. Loesung:
   `Content-Encoding` auswerten, siehe `holen()` in `websites.py`. Das hat am
   2026-12-21 beinahe zwei gute Meisterbetriebe aus der Liste geworfen.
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

5. **Angeklebte Impressums-Woerter.** Steht im Impressum "info@betrieb.deWebsite: ..."
   ohne Trennzeichen, liest der Extraktor "info@betrieb.deWebsite". Die Adresse ist
   richtig, nur zu lang. `reparieren.py` schneidet sie ab, statt sie zu loeschen.
   `mail_gueltig()` allein findet das nicht, weil "deWebsite" formal eine
   Buchstaben-TLD ist. Am 2026-12-21 betraf das sieben Adressen, die beim Versand
   gebouncet waeren. Dasselbe am Anfang: aus "...3536731office@betrieb.de" wird
   "office@betrieb.de". Dort nur Ziffern abschneiden, nie Buchstaben, sonst
   verstuemmelt man echte lokale Teile wie "weblocator@".

6. **Platzhalter und Herstelleradressen.** "max.muster@mann.de" stammt aus einer nicht
   fertig ausgefuellten Website-Vorlage, "kontakt-citroen@citroen.com" ist die Adresse
   des Autoherstellers und nicht die des Autohauses. Beide werden geleert.

7. **Die statistische Fremdkontakt-Regel hat eine Luecke.** `GETEILT_AB = 3` faengt nur
   Kontakte, die sich mehrere Betriebe teilen. Ein Dienstleister, der genau einmal
   vorkommt, rutscht durch: so gefunden `weblocator@krick.com` (Online-Marketing-
   Verlag), `happy@hirsch-woelfl.de` (Website-Agentur fuer Kommunen) und
   `dpo@wordpress.org`, der Datenschutzbeauftragte von WordPress aus dem
   Datenschutztext. Dafuer gibt es die Liste `NIE_BETRIEB`. Ein Abgleich von
   Mail-Domain gegen Firmenname taugt dagegen **nicht** zum automatischen Loeschen:
   `info@duerr-t.de` (Duerr Schreinerei), `info@fm-energiezentrum.de` (Fritz
   Moenikheim) und `info@sh-gmbh.de` (Scheuermann + Heilig) sind korrekte Kuerzel, und
   Umlaute (emueller, foerdertechnik) zaehlt so ein Vergleich ohnehin falsch. Von 25
   Verdachtsfaellen waren nur 3 echte Fehler.

8. **Dubletten.** Verzeichnisse fuehren denselben Betrieb unter zwei Anschriften oder
   zwei Firmierungen (Alfred Link stand als Rang 64 und 76 in derselben Charge).
   `reparieren.py` vermerkt das in der Notiz-Spalte, statt zu loeschen: 23 Faelle in
   Prio A und B.
