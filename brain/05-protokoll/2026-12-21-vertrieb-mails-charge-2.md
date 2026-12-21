# 2026-12-21 · Vertrieb: Charge 2 der Prio-A-Mails, plus Reparatur der Betriebsliste

## Was
Zwölf weitere versandfertige Mails (Nummern 10 bis 21), damit **18 insgesamt**. Vorher
musste die Betriebsliste repariert werden: **109 der 469 Mailadressen gehörten nicht
den Betrieben.**

## Der Fund, der alles andere aufhielt
Beim Laden der zweiten Charge fielen vier Betriebe mit derselben Website auf
(`sutter-local-media.de`). Die Prüfung zeigte: identische Mailadresse
`kundenservice@sutter.ruhr` und identischer "Ansprechpartner" Sandra Napierski bei
allen vieren. Die Ausweitung auf die ganze Liste ergab das volle Bild:

| Fremdkontakt | Betriebe |
|---|---|
| sellwerk.de / beratung@sellwerk.de | 49 |
| sutter-local-media.de / kundenservice@sutter.ruhr | 14 |
| ies.v4all.de | 14 |
| schluetersche.de / info@schluetersche.de | 12 |
| tvg-verlag.de / info@tvg-verlag.de | 10 |
| isotec.de (Franchise-Zentrale) | 4 |
| conzept-bad.de (Verbundgruppe) | 3 |

**Ursache:** Viele Handwerksbetriebe lassen ihre Website von Sellwerk, Sutter Local
Media, der Schlüterschen oder dem TVG-Verlag bauen. Deren Impressum steht dann mit auf
der Betriebsseite, und der Extraktor hat den erstbesten Geschäftsführer plus
Mailadresse eingesammelt, nämlich den des Dienstleisters.

Dazu 18 Adressen, die gar keine waren, sondern aus dem Quelltext geparst:
`wght@100..900` aus Google-Fonts-URLs (`family=Inter:wght@100..900`),
`splide@4.1.4`, `select2@4.1.0-rc.0`, `pwacompat@2.0.9`, `intl-segmenter@11.7.10` aus
npm-Paketnamen. Alle enthalten ein @ und wurden deshalb als Mail gelesen.

## Wie repariert
`scripts/akquise/reparieren.py`, **generisch statt per Anbieterliste**: Ein Kontakt,
den sich Betriebe an drei oder mehr verschiedenen Anschriften teilen, gehört keinem von
ihnen. Diese Regel fängt auch Anbieter, die noch niemand kennt. Dazu eine
Mail-Syntaxprüfung, die eine echte Domain mit Buchstaben-TLD verlangt.

Entfernt: 99 fremde Mails, 106 fremde Websites, 39 fremde Ansprechpartner, 18
Pseudo-Adressen. Prio neu gerechnet: **A von 181 auf 150, C von 76 auf 182.**

## Der openpyxl-Fallstrick, der zwei Läufe gekostet hat
Die Mail- und Website-Zellen tragen **Hyperlinks**. `cell.value = None` entfernt nur
den Text, der Hyperlink bleibt, und beim Speichern schreibt openpyxl dessen Ziel als
neuen Zellwert. Aus einer gelöschten Adresse wurde so `mailto:beratung@sellwerk.de`,
und der nächste Lauf fand sie gültig. Behoben mit einer Funktion `leeren()`, die Wert
und Hyperlink zusammen entfernt.

**Zweiter Fehler derselben Sorte:** Die Präfix-Normalisierung lief beim Aufbau der
Zählung, nicht beim Abgleich, deshalb passte der Schlüssel nicht und 92 Altlasten
blieben stehen. Jetzt macht `norm()` beides. Lauf 5 war ohne Änderung, die Reparatur
ist idempotent.

## Charge 2: 22 geprüft, 12 brauchbar
**Aussortiert (10):** Lurz (rund 40 Mitarbeiter, zu groß) · Dietz Wärmetechnik und
Soldron (Handel beziehungsweise Onlineshop) · Sanitärgroßhandel Edelmann (Großhandel) ·
PP-Performance (Chiptuning, Händlernetz in sieben Sprachen) · MR Service
(Maschinenring, landwirtschaftlicher Verein) · KS Solar Polska (PV-Investments) · INTACT
Bad-Service (Franchise-Zentrale) · BBP Projekt (Bauträger ohne eigene Ausführung) · VD
AluSysteme (Hersteller).

**Zwei Betriebe, bei denen die Website täuscht, beide in Ordnung:** Josef Bauer hat
einen Tippfehler im Seitentitel ("Baur"), die Firma heißt Bauer. Bei Deeg lautet der
Seitentitel "Grosch", ein nicht angepasster Vorlagenrest; der Inhalt weist eindeutig die
Bauunternehmung DEEG GmbH in Weikersheim-Nassau aus, 20 Mitarbeiter, seit 1998.

## Verify
- 18 Mails, 310 bis 370 Wörter, **0 Gedankenstriche, 0 Sternchen, 0 Platzhalter**.
- **0 doppelte Betreffzeilen** unter allen 18. Drei Betreffzeilen wurden dafür geändert,
  weil Bauunternehmen am selben Ort sonst dieselbe Mail bekommen hätten.
- Anrede je Person geprüft, bei Sibylle Frank entsprechend "Sehr geehrte Frau".
- Reparatur idempotent (Lauf 5 ohne Änderung), 0 Altlasten in allen drei Kontaktspalten.
- `python3 scripts/verify.py` grün.

## Gelernt
**Ein geteilter Kontakt ist ein fremder Kontakt.** Die wirksamste Prüfung auf
Datenqualität war nicht inhaltlich, sondern strukturell: zählen, wie viele verschiedene
Anschriften sich eine Mailadresse teilen. Das deckte in einem Schritt sieben
verschiedene Fehlerquellen auf, von denen ich sechs nicht gesucht hätte.

**Ein @ macht keine Mailadresse.** Der Extraktor hat CSS- und npm-Zeichenketten
eingesammelt, weil sein Muster nur auf @ prüfte. Jede Adresse braucht eine Domain mit
Buchstaben-TLD, sonst landet Build-Werkzeug in der Kundenliste.

**openpyxl: Wert und Hyperlink sind zwei Dinge.** Wer nur den Wert löscht, bekommt beim
Speichern das Linkziel zurück. Gehört in die Patterns.

## Offen
- Versand macht Yasin selbst.
- Noch rund 102 ungeprüfte Prio-A-Betriebe, daraus grob 48 weitere Mails zu erwarten.
- Kablitz und Exepd: eigene Fassung für Industriezulieferer, falls gewünscht.
