# 2026-12-20 · Vertrieb: Betriebsliste Handwerk, 60 km um Lauda-Königshofen

## Was
Auftrag Yasin: "Liste aus den Handwerkern aus der Region Lauda-Königshofen, Umkreis
60 Kilometer, als Excel mit Ansprechpartner, alles. Wer, wie, wo, was." Ausgenommen:
Firma Braun in Bad Mergentheim, Heizung Sanitär.

Ergebnis: **1777 Betriebe** in
`Downloads/Neuer Ordner/Handwerksbetriebe-Lauda-60km.xlsx`, drei Blätter
(Betriebe, Legende, Auswertung), 17 Spalten, Autofilter, Kopfzeile eingefroren.
Werkzeuge wiederverwendbar in `scripts/akquise/`.

| Stufe | Zahl |
|---|---|
| Verzeichnisseiten abgerufen (16 Rubriken × 32 Orte) | 512, **0 Fehlabrufe** |
| Rohtreffer | 4433 |
| nach Zusammenfassen der Mehrfachrubriken | 1880 |
| innerhalb 60 km | 1778 |
| nach Ausschluss Braun | **1777** |

Gewerke: Elektro 459 · Heizung/Sanitär 370 · Bau 201 · Maler 163 · Schreinerei 147 ·
Kfz 139 · Metall 123 · GaLaBau 102 · Zimmerei 41 · Dachdecker 32.

Impressen der 687 Kapitalgesellschaften ausgewertet: 611 Websites, 469 E-Mails,
339 Ansprechpartner.

## Wie
Vier Schritte, je ein Skript in `scripts/akquise/`:

1. **sammeln.py** ruft die Branchenrubriken von Das Örtliche ab. Entscheidender Fund:
   Die Seiten tragen **JSON-LD mit Koordinaten** je Eintrag. Dadurch ist der Umkreis
   exakt gerechnet (Haversine zum Ortsmittelpunkt 49.5656 N, 9.7036 O) statt nach
   Landkreisen geschätzt.
2. **filtern.py** fasst Mehrfachtreffer zusammen (ein Betrieb steht oft unter
   Elektrohandwerk *und* Elektroinstallationen *und* Elektrotechnik), zieht die
   60-km-Grenze, entfernt Braun, leitet die Rechtsform aus dem Namen ab.
3. **impressum.py** sucht je Betrieb die Firmenseite, findet den Impressumslink und
   liest Geschäftsführer/Inhaber und E-Mail.
4. **excel.py** baut die Arbeitsmappe (openpyxl, Arial, Prio-Farben, Hyperlinks).

## Warum so
**Ansprechpartner nur für Kapitalgesellschaften.** Für alle 1777 wären über 4000
Seitenaufrufe nötig gewesen. Bei GmbH und GmbH & Co. KG ist der Geschäftsführer im
Impressum Pflicht, bei Einzelunternehmen oft nicht. Also 687 statt 1777 geprüft, mit
Trefferquote 339.

**Rechtsform als Größenersatz.** Das Zielprofil des Company Brain sind 5 bis 50
Beschäftigte, aber **keine öffentliche Quelle führt die Mitarbeiterzahl**. Die
Rechtsform ist der beste verfügbare Hinweis: GmbH spricht für Substanz, ein Name ohne
Zusatz oft für einen Einzelunternehmer.

**Die 1090 Einzelunternehmen blieben drin, als Prio D.** Bei unter fünf Leuten löst
das Brain kein Problem, das sie haben. Gelöscht wurden sie trotzdem nicht: Yasin
kennt womöglich welche persönlich, und diese Entscheidung ist seine, nicht meine.

**Prio-Logik:** A = Kapitalgesellschaft mit Ansprechpartner und E-Mail bis 30 km
(181) · B = Kapitalgesellschaft mit Website oder Teildaten (430) · C =
Kapitalgesellschaft ohne auffindbare Website, telefonisch angehen (76) · D =
Einzelunternehmen oder Rechtsform unklar (1090).

**Braun-Ausschluss auf Name plus Ort plus Gewerk**, nicht nur auf den Namen. Getroffen
wurde genau Braun Heizungs- und Sanitärtechnik GmbH, Bad Mergentheimer Str. 11, 97980
Bad Mergentheim (zugleich der Betrieb des SHK-Obermeisters Thomas Braun). Drei weitere
Braun-Firmen blieben begründet in der Liste: ein Trockenbauer in Lauda-Königshofen und
zweimal Braun Energie in Öhringen, 45 km entfernt, also andere Firmen. Yasin wurde
darauf hingewiesen.

## Technische Fallstricke
1. **Umlaute in URLs.** Die Detailseiten haben Umlaute im Pfad; `urllib` wirft dort
   `UnicodeEncodeError`, `curl` nicht. Behoben mit `sicher()`, das den Pfad vor dem
   Abruf prozent-kodiert. Kostete den ersten Impressum-Lauf.
2. **Die Firmenseite steht in keinem `href`.** Sie taucht nur als Host irgendwo im
   Quelltext auf. Lösung: alle externen Hosts sammeln, Tracker/Social/Portale per
   Sperrliste entfernen, Rest gegen den Firmennamen auf Ähnlichkeit prüfen.
3. **Impressums-Vokabular klebt am Namen** ("Hermann Utz HRB", "Felix Kuhn
   Postanschrift", "Georg-Heinrich-Appl-Straße"). Zwei Nachputz-Durchgänge mit
   Stoppwortliste; Einträge mit Ziffern, Straßennamen oder Firmenkürzeln verworfen.
   Von 343 auf 339 saubere Namen.
4. **`python3 -I` verhindert den Import lokaler Module.** Die Skripte laufen deshalb
   eigenständig. Code und heruntergeladene Daten liegen in getrennten Verzeichnissen,
   wie für unvertraute Downloads vorgeschrieben.
5. **Homebrew-Python sperrt `pip install` (PEP 668).** openpyxl in einem venv im
   Scratchpad installiert statt global.
6. **`&` plus `run_in_background` meldet den Start als Abschluss.** Der erste Sammler
   schien nach zwei von sechzehn Rubriken fertig; tatsächlich lief er weiter. Danach
   mit einer `until`-Schleife auf das Prozessende gewartet.

## Verify
- 512 Abrufe, 0 Fehler (Skriptzähler).
- Braun-Kontrolle in der fertigen Mappe: drei Treffer auf "Braun", alle drei
  nachweislich andere Firmen (Adresse und Ort geprüft), die gemeinte fehlt.
- Namensqualität: 0 Einträge mit Ziffern, Straßen oder Firmenkürzeln nach dem
  Nachputzen; Plausibilitätsprobe: bei **133 von 339** steckt der Nachname des
  Ansprechpartners im Firmennamen (39 %), wie bei Familienbetrieben zu erwarten.
- Mappe nachgeladen: 1778 Zeilen (Kopf plus 1777), 17 Spalten, Autofilter A1:Q1778,
  Fenster bei C2 fixiert, drei Blätter.
- `python3 scripts/verify.py` grün.

## Gelernt
**Strukturierte Daten schlagen Bildschirm-Abgriff.** Der Sprung in der Qualität kam
nicht vom besseren Parser, sondern von der Entdeckung, dass die Verzeichnisseiten
JSON-LD mit Koordinaten mitliefern. Vor dem Parsen eines HTML-Dokuments erst nach
`application/ld+json` oder Microdata suchen.

**Was keine Quelle führt, muss man ersetzen statt erfinden.** Die Mitarbeiterzahl war
die eigentlich gesuchte Größe und ist nirgends öffentlich. Die Rechtsform als
erklärter Ersatz plus die Prio-Spalte liefern Yasin eine Sortierung, ohne eine Zahl zu
behaupten, die niemand hat.

## Offen
- Soll Braun Energie (Öhringen, 45 km) auch raus? Yasin gefragt, Antwort offen.
- Die Liste deckt nur Betriebe ab, die in den Branchenrubriken stehen. Wer dort fehlt,
  fehlt auch hier.
