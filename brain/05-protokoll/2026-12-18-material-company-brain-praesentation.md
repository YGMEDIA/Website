# 2026-12-18 · Material · Verkaufs-PDF als 13-Folien-Praesentation

## Was
Yasin wollte ein PDF, das "wie so eine kleine Keynote-Praesentation" aussieht,
nicht wie Text-Bild-Text. 13 Folien im Format 16:9, YG-Design, **1,38 MB**.

Quelle: `brain/07-material/company-brain-deck.html` (+ drei JPEG daneben).
Ausgabe: `Unternehmensmodell/Auslieferung/Company-Brain-Praesentation.pdf`.

Die Quelle liegt bewusst unter `brain/`: der Deploy schliesst den Ordner aus,
also geht das Deck nie live, und verify.py prueft nur die Seiten aus seinen
festen Listen.

## Der Folienbogen
Titel · 01 Problem (4 Zahlen) · 02 Was es ist (13/107/535/22) · 03 Aufbau
(Saeulenraster) · **Vorteil mit Bild** · 04 Ablauf (Zeitstrahl) · 05 Anbindung
(Diagramm) · **Vorteil mit Bild** · 06 Selbstpruefung (4 Meldungen) ·
**Vorteil mit Bild** · 07 Passung · 08 Grenzen · Abschluss mit Kontakt.

Jede Folie traegt eine Aussage und eine Form: Zahlenkacheln, Raster, Zeitstrahl,
Diagramm, farbcodierte Meldungen. Keine Folie ist eine Textwand.

## Rendern
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
      --headless --disable-gpu --window-size=1280,720 \
      --virtual-time-budget=25000 --run-all-compositor-stages-before-draw \
      --no-pdf-header-footer --print-to-pdf="<ziel>.pdf" "<quelle>.html"

Die Quelle muss ueber einen lokalen Server geladen werden, nicht per file://.

## Das Gewichtsproblem, in drei Schritten geloest
Die erste Fassung wog **14,0 MB** bei 91 Bildobjekten. Fuer einen Mailanhang
unbrauchbar. Gemessen statt geraten (`/Subtype /Image` zaehlen, Streamlaengen
summieren, `/Filter` auslesen):

| Schritt | Groesse | Warum |
|---|---|---|
| Ausgangslage | 14,0 MB | `filter: blur(52px)` + `mix-blend-mode: screen` zwingen Chrome, jede Folie flaechig zu rastern |
| Flow als reine CSS-Verlaeufe | 6,6 MB | half nur halb: Chrome schreibt CSS-Gradients **nicht** als PDF-Shading, sondern rastert sie kachelweise (115 Objekte, 0 Shadings) |
| Flow als **ein** vorgerendertes JPEG | 4,89 MB | 13 Bildobjekte statt 115, der Verlauf wiegt 22 KB |
| Fotos WebP → **JPEG** | **1,38 MB** | der eigentliche Brocken |

**Der Kern:** Chrome reicht ein JPEG unveraendert als `DCTDecode` ins PDF durch.
Ein WebP dekodiert es und schreibt es **verlustfrei** als `FlateDecode` — aus
drei Bildern von zusammen 188 KB wurden 4,16 MB (1862 + 1195 + 1098 KB). Die
Website behaelt ihre WebP, dort ist das richtig; fuers PDF liegen JPEG daneben.

Ohne `gs` oder `qpdf` auf der Maschine war das der einzige Weg: an der Quelle
statt am fertigen PDF.

## Verify
- 13 Seiten, MediaBox `0 0 960 540` (= 1280x720 px, exakt 16:9).
- **1,38 MB.**
- Text ist Text: 254 Bloecke / 4875 Textoperatoren, durchsuchbar und kopierbar.
  Gegengeprueft gegen die Erstfassung (273 / 4956) nach Dekomprimierung der
  Inhaltsstroeme.
- Beide Schriften eingebettet: im Chrome-Viewer erscheint Inter korrekt, obwohl
  Chrome sie nicht als Systemschrift hat.
- Alle 13 Folien einzeln angesehen.
- 0 Gedankenstriche im sichtbaren Text (der eine steht im Title-Tag, §A2-Ausnahme).

## Gelernt
**Ein roher Bytezaehler luegt bei PDF.** `d.count(b'BT')` sprang zwischen zwei
Fassungen von 238 auf 82 und sah aus wie "Text wurde zu Grafik". Nach dem
Dekomprimieren der Inhaltsstroeme: in beiden exakt 273 Bloecke. PDF-Inhalt steht
in Flate-Streams, jede Messung am Rohbyte ist wertlos.

**Bildformat schlaegt Bildgroesse.** WebP ist auf der Website richtig und im PDF
falsch, bei identischem Bild. Nicht die Aufloesung entschied ueber den Faktor 30,
sondern ob Chrome das Format durchreichen kann.

**Dasselbe Design, anderes Medium, andere Technik.** Der Flow lebt auf der
Website von `blur()` und `mix-blend-mode`. Im PDF ist beides ein Rasterbefehl.
Das Ergebnis sieht gleich aus, der Weg dahin ist ein anderer.
