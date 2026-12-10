# 2026-12-10 · Company Brain: Verkaufsunterlage als /company-brain online (content)

## Was
Die Verkaufsunterlage für das Company Brain liegt jetzt im Repo und ist live unter
**https://yg-media.de/company-brain**. Yasin verschickt den Link an Kunden, damit sie
die Unterlage vor dem Gespräch anschauen können.

Vorher existierte sie nur zweimal außerhalb des Repos: lokal unter
`~/Downloads/Neuer Ordner/Unternehmensmodell/Auslieferung/Company-Brain-Uebersicht.html`
und als Artifact. Beides nicht verschickbar.

## Wie
Datei als `company-brain.html` in den Root kopiert und in `scripts/verify.py` unter
`INTERNAL_PAGES` eingetragen. Die Kategorie passt genau: eigenständige Gestaltung ohne
Site-DNA (keine Nav, kein Flow-Pflichtmarker, kein GA, kein Cookie-Banner), dafür
Pflicht auf noindex und Sitemap-Verbot. Der Kommentarblock über `INTERNAL_PAGES` ist
von "Yasins Standalone-Uploads" auf eine saubere Kategoriebeschreibung umgestellt und
führt beide Seiten einzeln mit Herkunft auf.

Fünf Änderungen gegenüber der Auslieferungs-Fassung, bevor die Datei ins Web ging:

1. **noindex + nofollow.** Die Seite hat kein eigenes Ziel-Keyword und konkurriert
   sonst mit der Startseite (§C1). Verkaufsunterlagen gehören nicht in den Index.
   Der Link funktioniert trotzdem für jeden, der ihn bekommt - das ist der Zweck.
2. **og-Tags.** Ohne sie wäre die Link-Vorschau in Mail und WhatsApp leer. Bild ist
   das vorhandene `assets/og-image-2026.jpg`, og:url zeigt auf die Clean-URL.
3. **Impressum und Datenschutz im Fuß verlinkt.** Siehe "Warum so".
4. **Interner Platzhalter raus.** Der Abschnitt hieß "Noch zu setzen" und enthielt
   einen gestrichelten Kasten mit "Vor dem ersten Gespräch ausfüllen: wie viele
   Termine das Aufsetzen braucht, was es einmalig kostet...". Eine Notiz an Yasin,
   die beim Kunden auf dem Bildschirm gestanden hätte. Ersetzt durch den Abschnitt
   "Was das Aufsetzen umfasst": was geliefert wird, und dass Termine und Preis vom
   Betrieb abhängen und im ersten Gespräch geklärt werden.
5. **Veralteter CSS-Kommentar.** Zeile 12 sagte noch "dunkler Grund, Orbs, Inter" -
   auf Flow korrigiert, dieselbe Sache wie im Protokoll von heute früh.

Dazu ein Layout-Fix: `p + p { margin-top: 12px; }`. Der neue Abschnitt ist der erste
mit zwei Absätzen hintereinander, und der globale Reset setzt `margin: 0` - die beiden
Absätze klebten aneinander. Im Browser gesehen, nicht im Code vermutet.

Die Fuß-Links sind **absolut** (`https://yg-media.de/impressum`), nicht `/impressum`.
Damit sind Repo-, Auslieferungs- und Artifact-Fassung byteweise identisch und die
Links funktionieren auch, wenn Yasin die Datei lokal öffnet oder per Mail anhängt.
Eine Quelle, drei Orte, kein Drift.

## Warum so
**Impressum im Fuß ist der Punkt, der sonst durchgerutscht wäre.** Die Seite trägt
bewusst keine Site-Nav (das ist der ganze Sinn der INTERNAL_PAGES-Ausnahme). Damit
hätte ein Kunde, der nur diesen Link bekommt, von einer gewerblichen Seite auf der
Firmendomain aus keinen Weg zum Impressum gehabt. §5 DDG verlangt "leicht erkennbar,
unmittelbar erreichbar und ständig verfügbar". Zwei Links im Fuß schließen das, ohne
die Gestaltung anzufassen.

**noindex statt Sitemap** ist dieselbe Logik wie bei den Rechtsseiten und den
Kunden-Previews: die Seite soll erreichbar sein, nicht gefunden werden.

**Den Preis-Platzhalter zu ersetzen statt den Abschnitt zu löschen** - der Abschnitt
beantwortet eine Frage, die jeder Kunde hat. Weglassen hätte die Frage offen gelassen,
der Platzhalter hätte sie falsch beantwortet. Der neue Text sagt ehrlich, wovon es
abhängt und wann es geklärt wird. Wenn Yasin feste Zahlen hat, ersetzt er die beiden
Absätze - die Stelle steht unter der Überschrift "Umfang und Preis".

## Verify
- `python3 scripts/verify.py` → GRUEN, 10 Seiten (vorher 9) + 2 Weiterleitungen,
  0 Fehler, 0 Warnungen. Zweimal gelaufen: vor dem Commit und nach dem Rebase auf
  die drei Pitch-Deck-Commits, die währenddessen auf origin/main kamen.
- Im Browser gegen die ausgelieferte Datei geprüft: `robots`-Meta vorhanden,
  og:url = https://yg-media.de/company-brain, vier Fuß-Links
  (yg-media.de, mailto, Impressum, Datenschutz), kein `.offen`-Kasten mehr,
  **0 Em-Dashes im sichtbaren Text**, kein Querlauf.
- Mobil 375x812: `scrollWidth == clientWidth == 375`, kein horizontales Scrollen.
  Die einzigen Elemente über den Rand sind die vier `.flow-*`-Felder, die im
  `overflow: hidden`-Container liegen - so gebaut.
- `diff -q` zwischen Auslieferungs- und Repo-Fassung: identisch.

## Gelernt
**Eine Datei, die den Ort wechselt, wechselt die Pflichten.** Dieselben Bytes waren
als lokale Präsentationsdatei vollständig in Ordnung und als Seite auf der
Firmendomain unvollständig: kein Impressum erreichbar, keine Link-Vorschau, ein
interner TODO-Kasten sichtbar, indexierbar. Nichts davon war ein Fehler in der Datei.
Beim nächsten "pack das ins Repo" gehört deshalb immer eine kurze Liste dazu, bevor
kopiert wird: Wer kommt auf die Seite, was erwartet die Rechtslage von dieser Domain,
soll Google sie sehen, und steht etwas drin, das nur für innen gedacht war.

**Der Platzhalter-Fund kam nicht vom Lesen des Codes, sondern vom Ernstnehmen des
Satzes "den Link schick ich dann Kunden zu".** Die Absicht des Auftrags prüft die
Datei schärfer als jede Checkliste.

## Offen bei Yasin
- **Termine und Preis**: sobald die Zahlen stehen, die beiden Absätze unter
  "Umfang und Preis" ersetzen (`company-brain.html`, Abschnitt am Ende).
- **Google Fonts (ganze Site, nicht nur diese Seite):** `index.html` und diese Seite
  laden Inter von `fonts.googleapis.com`. Für eine deutsche Firmenseite ist das die
  bekannte Abmahn-Fläche (LG München I, 20.01.2022, 3 O 17493/20: IP-Übermittlung an
  Google ohne Einwilligung). Bei USELY sind die Schriften am 2026-09-03 schon selbst
  gehostet, auf yg-media.de noch nicht - steht seit dem 2026-09-22 als Restpunkt im
  Web-Vitals-Schritt 0. Durch diese Seite nicht schlimmer geworden, aber sie geht
  jetzt gezielt an Firmenkunden, die so etwas prüfen. Eigenes Arbeitspaket.
