# 2026-12-21 · Vertrieb: Charge 4 der Prio-A-Mails

## Was
**Neun weitere versandfertige Mails (Nummern 36 bis 44), damit 41 insgesamt.**
Geprüft wurden die Prio-A-Ränge 63 bis 86, also 24 Betriebe. Dazu drei Funde im eigenen
Abrufcode und fünf Fehlerklassen in der Betriebsliste, die alle generisch behoben sind.

## Ergebnis der Qualifikation
| | |
|---|---|
| brauchbar, Mail geschrieben | 9 |
| zu groß | 2 |
| kein Handwerksbetrieb | 9 |
| zurückgestellt statt verworfen | 3 |
| Dublette derselben Firma | 1 |

**Die Quote fällt, und der Grund ist nicht die Entfernung.** Charge 3 brachte 14 von 24,
Charge 4 nur 9 von 24. In dieser Charge saßen auffällig viele Industriebetriebe, weil
Osterburken, Niederstetten und Walldürn Gewerbegebiete haben: AZO (Schüttgut-Anlagen,
weltweit), HDAO (Unternehmensgruppe, etwa 320 Beschäftigte), EP Ehrler (Messtechnik für
Automotive und Luftfahrt), Friedrich (Lohnfertiger für Blech, ISO 9001), Mix
(Maschinenhersteller), Ranft (Projektentwickler für Photovoltaik und Wasserkraft) und
Lightning (Veranstaltungsausstatter, 35 Mitarbeiter). Die frühere Annahme, die Quote
steige mit der Entfernung, war zu einfach: Sie hängt davon ab, wo Gewerbegebiete liegen.

## Drei Funde im eigenen Abrufcode
Alle drei sahen aus wie defekte Websites und waren Fehler im Werkzeug.

**1. Nicht jede Seite ist UTF-8.** Mix Fördertechnik liefert ISO-8859-15. Hart als UTF-8
gelesen wurde aus "Möglichkeit" ein Wort mit Ersatzzeichen. `zeichensatz()` wertet jetzt
Header und Meta-Tag aus und fällt bei undekodierbarem UTF-8 auf Latin-15 zurück.

**2. Favicons als Seitentext.** Der Unterseiten-Sucher sammelte PNG-Dateien ein, weil
deren Pfad ein Suchwort enthielt, und wertete die Bytes als Text aus: je rund 1700
Ersatzzeichen bei Miko und Kast. `holen()` prüft jetzt den Content-Type, und
`unterseiten()` wirft Bild-, Schrift- und Download-Endungen weg.

**3. Der gzip-Fund aus Charge 3** ist mit diesen beiden dieselbe Sorte Fehler: Der Code
nimmt an, was der Server liefert, statt zu lesen, was er sagt.

## Fünf Fehlerklassen in der Betriebsliste
`reparieren.py` fängt sie jetzt alle, der Lauf ist nach wie vor idempotent.

| Klasse | gefunden | Behandlung |
|---|---|---|
| angeklebte Impressums-Wörter | 7 | abschneiden, nicht löschen: `info@ep-e.comWebsite` wird `info@ep-e.com` |
| Ziffern vor der Adresse | 3 | abschneiden: aus `03info@...` wird `info@...` |
| Platzhalter aus Vorlagen | 1 | leeren: `max.muster@mann.de` |
| Herstelleradresse statt Autohaus | 1 | leeren: `kontakt-citroen@citroen.com` |
| Dienstleister unter der Schwelle | 3 | leeren über die Liste `NIE_BETRIEB` |
| Dubletten derselben Firma | 23 | in der Notiz-Spalte vermerken, nicht löschen |

**Die sieben angeklebten Adressen sind der wichtigste Fund.** Sie wären beim Versand
gebouncet, und `mail_gueltig()` hat sie durchgelassen, weil "deWebsite" formal eine
Buchstaben-TLD ist. Danach habe ich alle 41 fertigen Mails gegengeprüft: Jede
Empfängerdomain hat einen MX-Eintrag, keine Mail geht ins Leere.

**Was nicht funktioniert hat:** Ein Abgleich der Mail-Domain gegen den Firmennamen, um
weitere Fremdkontakte zu finden. Von 25 Verdachtsfällen waren nur 3 echte Fehler. Der
Rest waren korrekte Kürzel (`info@sh-gmbh.de` für Scheuermann + Heilig,
`info@fm-energiezentrum.de` für Fritz Mönikheim) oder Umlaut-Schreibweisen
(`emueller-bau.de`, `mix-foerdertechnik.de`), die so ein Vergleich falsch zählt. Deshalb
nur als Prüfbericht, nie als automatische Löschung.

## Warum drei Betriebe zurückgestellt wurden
Stehen mit Begründung in `07-material/mails-prio-a/zurueckgestellt-unklar/`:

- **Alfred Link Hoch und Tiefbau, Walldürn.** Nennt keine Mitarbeiterzahl, sucht aber
  mehrere Vorarbeiter und Poliere für Hochbau und Tiefbau getrennt und arbeitet mit
  eigenem Maschinenpark für Kommunen und Stadtwerke. Mehrere Kolonnen bedeuten in der
  Regel über 25 Beschäftigte. Derselbe Betrieb stand in dieser Charge zweimal (Ränge 64
  und 76, zwei Anschriften, eine Firma).
- **Anytime GmbH, Niederstetten.** Die Website trägt noch die Platzhalter der Vorlage,
  darunter die Telefonnummer 01234 / 567 890. Der Betrieb existiert, die Website ist
  halbfertig. Kein Aufhänger, keine Größe.
- **Autohaus Ries, Wertheim.** Der gesamte Text stammt aus der Vorlage der Kette 1a
  autoservice, einschließlich einer Förderangabe mit Stand 9/2016. Nichts Eigenes.

## Die stärksten Aufhänger dieser Charge
- **Dod Restaurator und Malerbetrieb** hat 12 Mitarbeiter, arbeitet in vierter
  Generation und wird von einem staatlich geprüften Restaurator im Malerhandwerk
  geführt. Restaurierungswissen lässt sich nicht standardisieren, genau deshalb lohnt
  das Aufschreiben.
- **Englert Fensterbau** besteht seit 1889 in fünfter Generation, geführt von einem
  Glasermeister mit Ingenieurabschluss.
- **Karosserie Podgorelec** schreibt selbst, dass viele frühere Azubis geblieben sind.
  Bei zehn Leuten heißt das: Der halbe Betrieb hat das Handwerk dort gelernt, und
  niemand hat je aufgeschrieben, wie es geht.
- **Kappes** führt Landtechnik und Heizung/Sanitär unter einem Dach, an zwei Standorten.
- **TF-Elektrotechnik** hat zwei Standorte, also die klassische Stelle, an der Wissen
  auseinanderläuft.

## Ein Datenfehler, der die Anrede betroffen hätte
Die Liste führte bei Karosserie Podgorelec "Michaela Schmitt" als Ansprechpartner. Das
Impressum nennt **Sascha Podgorelec** als Geschäftsführer. Die Mail ist an ihn
adressiert. Das ist nach EMüller in Charge 3 der zweite Fall, in dem der automatisch
gezogene Ansprechpartner nicht die Geschäftsführung war: Die Spalte bleibt ein Vorschlag,
kein Fakt.

## Verify
- 41 Mails gesamt, keine mit Gedankenstrich, Sternchen oder Platzhalter.
- 0 doppelte Betreffzeilen, 0 doppelte Empfänger unter allen 41.
- Alle 41 Empfängerdomains haben einen MX-Eintrag.
- `reparieren.py` zweimal hintereinander ohne Änderung, also idempotent.
- Die drei Encoding-Fälle nach dem Fix: 0 Ersatzzeichen, Umlaute korrekt.
- Übersicht gegengerechnet: 41 Mails plus 8 zu groß plus 31 kein Handwerk plus 6
  zurückgestellt ergibt 86 geprüfte Betriebe. Dabei fiel auf, dass der Titel der
  Gruppe-2-Tabelle seit Charge 3 um eins danebenlag.
- `python3 scripts/verify.py` grün.

## Gelernt
**Drei Fehler derselben Sorte an drei Tagen.** gzip, Zeichensatz und Content-Type sind
dasselbe Muster: Der Server sagt in einem Header, was er schickt, und der Code hat es
nicht gelesen. Wer HTTP selbst spricht, wertet die Header aus, bevor er die Bytes deutet.

**Eine kaputte Adresse sieht aus wie eine gültige.** `info@ep-e.comWebsite` besteht jede
Formatprüfung, weil die Regeln für TLDs zu großzügig sind. Was zählt, ist, ob die Domain
Mail annimmt. Ein MX-Lookup kostet nichts und ist ab jetzt Teil der Prüfung vor dem
Versand.

**Abschneiden ist besser als löschen.** Bei sieben Adressen war der Inhalt richtig und
nur das Ende falsch. Hätte `mail_gueltig()` sie verworfen, wären sieben brauchbare
Kontakte verloren gewesen.

**Nicht jede Regel gehört automatisiert.** Der Domain-gegen-Firmenname-Abgleich hatte
eine Trefferquote von 3 aus 25. Solche Prüfungen gehören in einen Bericht, den ein
Mensch liest, nicht in einen Lauf, der löscht.

## Offen
- Versand macht Yasin selbst, bisher ist keine der 41 Mails verschickt.
- Noch 60 ungeprüfte Prio-A-Betriebe, daraus grob 25 weitere Mails zu erwarten.
- Eigene Fassungen für Industriezulieferer (Friedrich, Kablitz, Exepd, Mix) und
  Planungsbüros (IB Metzger, Kast), falls gewünscht.
