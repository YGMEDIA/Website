# 2026-12-21 · Vertrieb: Charge 6, Prio A ist durch

## Was
**Fünfzehn weitere versandfertige Mails (Nummern 61 bis 75), damit 72 insgesamt.**
Geprüft wurden die letzten 26 Prio-A-Betriebe. **Damit ist Prio A vollständig
abgearbeitet:** 136 Betriebe geprüft, und das sind alle 132 Prio-A-Einträge ohne
Dubletten.

## Ergebnis der Qualifikation
| | |
|---|---|
| brauchbar, Mail geschrieben | 15 |
| zu groß | 3 |
| kein Handwerksbetrieb | 7 |
| zurückgestellt statt verworfen | 1 |

**Zu groß (3):** Josef Amling, Eibelstadt (rund 30 Mitarbeiter laut eigener Website) ·
Mannl Stahl- und Metallbau, Kreuzwertheim (50) · ZBT, Buchen (bis zu 50).

**Kein Handwerk (7):** Heller Stahlservice (Lohnfertiger für Pulverbeschichtung, Lasern
und Brünieren) · Ludwig Schneider Messtechnik (Hersteller von Temperatur- und
Dichtemesstechnik, seit 1910, international) · DIBOsafe (Hersteller von
Sicherheitstechnik) · WEETECH (125 Mitarbeiter, vier Niederlassungen, seit 2022
hundertprozentige Tochter des britischen Halma-Konzerns) · ABSINA (Onlineshop für
Ladekabel, nennt sich selbst Startup) · Kuhn Bauzentrum (Baustoffhandlung aus den
zwanziger Jahren) · Lademann Rent (Autovermietung des VW-Autohauses).

## Das Muster bestätigt sich zum dritten Mal
Charge 6 lag mit 27,5 bis 30 km am äußersten Rand des Suchradius und brachte trotzdem 15
von 26. Die drei zu großen Betriebe saßen in Eibelstadt, Kreuzwertheim und Buchen, also
wieder dort, wo Gewerbegebiete liegen. **Die Trefferquote hängt an der Siedlungsstruktur,
nicht an der Entfernung.** Das ist jetzt über drei Chargen hinweg belegt und widerlegt
meine Erklärung aus Charge 3 endgültig.

## Vierter und fünfter Ansprechpartner-Fehler
Seit Charge 5 gleiche ich jeden Namen gegen das Impressum ab, nicht nur die auffälligen.
Das hat sich sofort ausgezahlt:

- **Köhler Elektrotechnik.** Die Liste nennt "Horst Wetzel". Das Impressum nennt
  **Manfred Köhler** als Inhaber. Die Website erzählt dazu die Geschichte: Gerhard Köhler
  war Innungs- und Landesinnungsmeister und hat 2003 übergeben.
- **Mainstadt Maler.** Die Liste nennt "Patrick Kartsten". Die Website nennt **Patrick
  Steidle** und Burim Lushaj, beide Geschäftsführer und Malermeister.

Dazu kamen fünf Namen, die nach Parsing-Müll aussahen und die ich deshalb einzeln geprüft
habe. Vier davon waren echt, der Müll war jeweils der Anfang des nächsten Satzes:
**Sam Moe** (Zimmerei Holzwurm, im Impressum "Geschäftsführer Sam Moe" gefolgt von "Trotz
sorgfältiger inhaltlicher Kontrolle"), **Max Mayer** (Sperber, gefolgt von
"Registereintrag"), **Holger Marold** (gefolgt von "Eingetragen am") und **Christoph
Belschner** (gefolgt von der Straße). Bei Dobslaff stimmte **Andrea Schindler** und ist
die siebte Geschäftsführerin unter den 72 Mails.

Lehre daraus: Ein Name, der merkwürdig aussieht, ist nicht automatisch falsch. Erst das
Impressum entscheidet, und das kostet pro Betrieb unter einer Minute.

## Die stärksten Aufhänger dieser Charge
- **Elektro Raimund Pfeiffer** schreibt auf der eigenen Website, dass der letzte
  Auszubildende 2015 freigesprochen wurde. Das ist zehn Jahre her und steht da offen.
  Vierzig Jahre Erfahrung liegen bei denen, die sie aufgebaut haben, und seit zehn Jahren
  wächst niemand mehr hinein.
- **Köhler Elektrotechnik** hat über 80 Jahre Betriebsgeschichte, einen
  Landesinnungsmeister in der Familie und Mitarbeiter mit 30 Jahren Betriebszugehörigkeit.
- **Elektro Meister** betreibt neben der Elektroinstallation den Kundendienst für Braun,
  Jura und Saeco. Das sind faktisch zwei Betriebe mit zwei getrennten Wissensbeständen.
- **Christoph Belschner** besteht seit 1882, also 143 Jahre.
- **Garten Lindner** macht Baumkontrolle, und das ist die Erfüllung einer
  Verkehrssicherungspflicht mit Nachweisbedarf über Jahre, nicht einfach Gartenarbeit.
- **Altmann & Dinkel** hat Werner und Marco Altmann zugleich im Betrieb, die Übergabe
  läuft also bereits.

## Zurückgestellt: Marold
Sanitätshaus, Orthopädietechnik, Orthopädie-Schuhtechnik und Rehatechnik, 1972 gegründet,
seit 2002 von Holger Marold geführt. Die Liste führt den Betrieb unter Heizung und
Sanitär, **weil die Rubrik Sanitär mit Sanitätshaus verwechselt**. Orthopädietechnik ist
echtes Handwerk, und ein Company Brain passt dort, aber die Handwerker-Argumente greifen
daneben, und bei der Fachsoftware gilt dieselbe Grenze wie bei Praxen und Pflegediensten.

## Verify
- 72 Mails gesamt, keine mit Gedankenstrich, Sternchen oder Platzhalter.
- 0 doppelte Betreffzeilen, 0 doppelte Empfänger, 0 ohne Telefonnummer.
- 0 Dateien mit Ersatzzeichen, also kein Zeichensatzfehler.
- Alle 15 neuen Empfängerdomains haben einen MX-Eintrag.
- Alle 72 Anreden gegen das Impressum geprüft, 7 davon weiblich.
- Übersicht gegengerechnet: 72 plus 11 plus 43 plus 10 ergibt 136 geprüfte Betriebe,
  Chargen-Summen und Gesamtzeile stimmen überein.
- Mails zwischen 348 und 378 Wörtern.
- `python3 scripts/verify.py` grün.

## Gelernt
**Rubriken in gekauften Listen sind Wortfilter, keine Klassifikation.** Marold steht unter
Heizung und Sanitär, weil "Sanitätshaus" das Wort Sanitär enthält. Lademann Rent stand
unter Maler. Heller Stahlservice unter Elektro. Wer sich auf die Gewerkespalte verlässt,
schreibt an die Falschen. Nur die Website entscheidet.

**Ein Betrieb mit vielen Standbeinen ist der beste Kandidat, nicht der schlechteste.**
Elektro Meister mit Installation plus Markengeräte-Service, Weierich mit fünf Bereichen,
Dobslaff mit Zimmerei plus Schreinerei: Je mehr getrennte Wissensbestände unter einem
Dach liegen, desto größer der Nutzen. Das ist für künftige Chargen das beste Suchsignal.

## Offen
- Versand macht Yasin selbst, bisher ist keine der 72 Mails verschickt.
- Prio A ist durch. Prio B hätte 359 Betriebe, meist ohne Ansprechpartner, also höheren
  Aufwand pro Mail. Vorher sollten die Antworten auf die 72 fertigen Mails abgewartet
  werden, um zu sehen, welche Aufhänger ziehen.
- Sechs Betriebe warten auf eine Fassung für Industriezulieferer, zwei auf eine für
  Planungsbüros, einer auf eine für das Gesundheitshandwerk.
