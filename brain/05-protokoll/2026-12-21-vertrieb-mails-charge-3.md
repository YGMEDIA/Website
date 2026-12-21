# 2026-12-21 · Vertrieb: Charge 3 der Prio-A-Mails

## Was
**Vierzehn weitere versandfertige Mails (Nummern 22 bis 35), damit 32 insgesamt.**
Geprüft wurden die Prio-A-Ränge 39 bis 62, also 24 Betriebe. Neu dazu:
`scripts/akquise/geprueft.txt`, damit die nächste Charge reproduzierbar nur Betriebe
auswählt, die noch niemand angesehen hat.

## Ergebnis der Qualifikation
| | |
|---|---|
| brauchbar, Mail geschrieben | 14 |
| zu groß | 2 |
| kein Handwerksbetrieb | 6 |
| zurückgestellt statt verworfen | 3 |

**Zu groß:** Elektra Rosenberg (ca. 55 Mitarbeiter, mehrere Standorte) und Metallbau
Konrad (Größe widersprüchlich, siehe unten).

**Kein Handwerk:** Qio (Vermietung mobiler Heizzentralen, Kette mit 0800-Nummer) ·
sol-technics-solutions (Photovoltaik-Sachverständige, 2 bis 5 Mitarbeiter) · K+T world
of cooling systems (Kältetechnik, weltweit) · RMS Metalwork (Motorrad-Koffersysteme und
Motorsportteile mit Shop) · Dostmann (TFA Dostmann, Messgerätehersteller) · Friedrich
Wolfarth (WOLFA, Hersteller von Lichtschacht- und Stahlbauelementen).

## Technischer Fund: gzip ohne Nachfrage
Drei Websites lieferten im ersten Durchgang **Binärmüll statt Text**. Ursache: Der
Server schickt gzip-komprimiert, obwohl der Abruf kein `Accept-Encoding` sendet, und
`urllib` dekomprimiert nicht von sich aus. Nach dem Nachladen mit Behandlung des
`Content-Encoding`-Headers wurden aus dem Müll 11458 beziehungsweise 12220 Zeichen
lesbarer Text.

**Das hätte zwei brauchbare Betriebe gekostet:** Barta (Meisterbetrieb seit 1981,
Külsheim) und Martin Haustechnik (Meisterbetrieb seit 1988, Helmstadt) wären mangels
Aufhänger und Größenangabe aussortiert worden. Bei Metallbau Konrad zeigte der zweite
Abruf dagegen, dass die Zweifel berechtigt waren.

Das Abrufwerkzeug liegt deshalb jetzt versioniert als `scripts/akquise/websites.py` im
Repo, mit der Behandlung und einer Warnung im Kopf. Vorher lag es nur im Scratchpad und
war damit nach jedem Sessionende verloren.

## Warum drei Betriebe zurückgestellt statt verworfen wurden
Liegen mit Begründung in `07-material/mails-prio-a/zurueckgestellt-unklar/`:

- **Metallbau Konrad, Walldürn.** Dieselbe Website nennt an einer Stelle 5, an anderer
  110 Mitarbeiter und spricht von einer Zentrale mit mehreren Standorten. Ein Anruf
  klärt, ob der Betrieb im Korridor liegt.
- **Scheder Ludwig, Kist.** Die Website besteht nur aus "Hier entsteht in Kürze der
  Internetauftritt" plus Impressum, also kein Aufhänger und keine Größenangabe. Dazu ist
  der Ansprechpartner unklar: Das Impressum nennt "Geschäftsführer: Track Patrick,
  Steinbach Eugen", vermutlich zwei Personen mit vorangestelltem Nachnamen. Stuck ist
  ein seltenes Gewerk und als Aufhänger interessant, deshalb lohnt der Anruf.
- **IB Metzger, Külsheim.** Ingenieurbüro für Elektro- und HLSK-Planung, kein
  ausführendes Handwerk. Ein Company Brain könnte dort passen, aber Nachkalkulation,
  Monteure und Azubis greifen daneben. Braucht eine eigene Fassung für Planungsbüros.

## Die stärksten Aufhänger dieser Charge
- **ELAN Müssig** kündigt die **Firmenübernahme 2027** selbst auf der Website an. Vor
  einer Übernahme ist der beste Zeitpunkt, Betriebswissen aufzuschreiben, weil ein
  Übernehmer sonst Monate braucht, es zusammenzufragen.
- **Greulich** firmiert als "ehemals Ackermann Haustechnik", hat die Übernahme also
  hinter sich, und deckt fünf Gewerke ab.
- **Maler Goldschmitt** stellt 145 Jahre und die fünfte Generation selbst in den
  Mittelpunkt.
- **Bauprojekt Wertheimer Juwel** heißt wie ein Bauträger, ist aber ein Malerbetrieb.

## Verify
- 32 Mails gesamt, keine mit Gedankenstrich, Sternchen oder Platzhalter.
- **0 doppelte Betreffzeilen** unter allen 32.
- Anrede je Person geprüft; Mail 26 (EMüller) trägt eine Warnung, weil der
  Ansprechpartner aus dem Impressum nicht zum Firmennamen passt und ein Beauftragter
  sein könnte.
- `websites.py` am lebenden Objekt geprüft: Barta und Martin Haustechnik liefern jetzt
  11458 und 12220 Zeichen Text statt Binärmüll.
- `python3 scripts/verify.py` grün.

## Gelernt
**Ein Server komprimiert, auch wenn man nicht fragt.** Wer HTML per `urllib` holt, muss
`Content-Encoding` auswerten, sonst sieht brauchbarer Text wie kaputte Bytes aus und
echte Kandidaten fallen aus der Liste. Der Fehler sah aus wie eine defekte Website und
war einer im eigenen Abrufcode.

**Die Trefferquote steigt mit der Entfernung.** Charge 1 (bis 9 km) brachte 6 von 16,
Charge 3 (16 bis 23 km) brachte 14 von 24. Nah am Ort sitzen mehr Industrie- und
Sonderbetriebe, weiter draußen mehr klassisches Handwerk.

**Werkzeug gehört ins Repo, nicht in den Scratchpad.** Das Abrufskript lag drei Chargen
lang nur im Sitzungsverzeichnis und war nach jedem Sessionende weg. Was zweimal
gebraucht wird, wird versioniert.

**Lange Dateien atomar schreiben.** Zweimal in dieser Session hinterließ ein Abbruch
mitten im Schreibvorgang eine abgeschnittene `STATUS.md` (134 statt 138 Zeilen, Einträge
7, 6, 4 und das Kompakt-Archiv weg) und einmal ein leeres Protokoll. Beim ersten Mal
hielt ich es für ein Fork-Artefakt, beim zweiten war das Muster eindeutig. Richtig ist:
in eine temporäre Datei im selben Verzeichnis schreiben, `fsync`, dann `os.replace`.
Dann überlebt bei einem Abbruch die alte Fassung unversehrt.

## Offen
- Versand macht Yasin selbst.
- Noch 78 ungeprüfte Prio-A-Betriebe, daraus grob 40 weitere Mails zu erwarten.
- Eigene Fassungen für Industriezulieferer (Kablitz, Exepd) und Planungsbüros
  (IB Metzger), falls gewünscht.
