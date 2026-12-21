# 2026-12-20 · Vertrieb: Erste neun Mails an Prio-A-Betriebe

## Was
Aus der Betriebsliste die 16 nächstgelegenen Prio-A-Betriebe geprüft und daraus
**neun versandfertige Mails** gebaut, je eine Datei in
`brain/07-material/mails-prio-a/`, dazu `00-UEBERSICHT.md` mit Qualifikation und
Begründungen. **Sieben Betriebe aussortiert.**

## Wie
Je Betrieb die Website abgerufen (Startseite plus bis zu vier Unterseiten wie Über
uns, Leistungen, Team, Karriere), Text extrahiert und nach verwertbaren Signalen
durchsucht: Mitarbeiterzahl, Gründungsjahr, Generation, Ausbildung, Standorte,
Zertifikate, eigener Maschinenpark. Aus diesen Signalen entstand je ein eigener
Einstieg und ein eigener dritter Alltagspunkt.

## Warum so
**Der Aufhänger der Muster-Mail trägt hier nicht.** `mail-muster-handwerk.txt` beginnt
mit "seit wir Ihre Website gebaut haben". Diese Betriebe stammen aus
Branchenverzeichnissen und sind **keine Bestandskunden**. Ersetzt wurde der Satz durch
eine konkrete Beobachtung aus dem Betrieb selbst, aus der das Problem folgt, zum
Beispiel bei Faul + Bethäuser: seit 1913, rund 40 Mitarbeiter, fünf Sparten plus
Gerätevermietung, und in jeder Sparte Wissen zwischen Büro, Polier und Baustelle.

**Qualifikation vor dem Schreiben, nicht danach.** Der wichtigste Befund des Tages:
Die Branchenrubriken der Verzeichnisse sind unzuverlässig. Unter Prio A standen eine
**Versicherungsagentur** (AXA), ein **Wildkamera-App-Anbieter** (Modernhunter), ein
**Windpark-Projektierer** (Clean Invest), ein **Gebrauchtmaschinenhändler** (Ochmann),
eine **Bäckerei mit 650 Mitarbeitern** (Rösner), ein **Industrieanlagenbauer mit
Standort Riga** (Kablitz) und ein **Explosionsschutz-Zulieferer** (Exepd). Ohne den
Website-Durchgang wäre an eine Versicherung eine Handwerkermail gegangen.

**Kablitz und Exepd wurden als Grenzfälle markiert statt verworfen.** Beides sind
echte Betriebe am Ort, die ein Company Brain brauchen könnten. Sie bekommen nur keine
Handwerker-Mail, weil Nachkalkulation, Monteure und Azubis bei ihnen danebengreifen.
Eine eigene Fassung für Industriezulieferer wurde Yasin angeboten.

**Mail 09 trägt eine Warnung im Kopf.** Bei Esse-RS steht Viktor Esse als
Geschäftsführer im Impressum, die gefundene Adresse lautet aber `a.messmer@esse-rs.de`.
Statt stillschweigend Herrn Esse anzuschreiben, steht der Konflikt sichtbar in der
Datei und muss vor dem Versand geklärt werden.

## Verify
- Neun Dateien, 316 bis 367 Wörter, **0 Gedankenstriche, 0 Sternchen, 0 Platzhalter**.
- Kein Preis, keine Terminzahl, kein Calendly-Link, keine Behauptung über bestehende
  KI-Nutzung in allen neun geprüft.
- Jede Mail hat einen eigenen Betreff, Einstieg und dritten Alltagspunkt; keine ist
  eine Kopie einer anderen.
- Anrede je Person geprüft, bei Marion Rudorfer entsprechend "Sehr geehrte Frau".
- Dubletten gleicher Anschrift vor der Auswahl zusammengefasst (Pfeuffer stand zweimal
  mit verschiedenen Firmierungen).
- `python3 scripts/verify.py` grün.

## Gelernt
**Eine Verzeichnisrubrik ist keine Qualifikation.** Die Trefferquote echter
Handwerksbetriebe unter Prio A liegt bei 9 von 16, also gut 56 Prozent. Hochgerechnet
auf die 166 Prio-A-Betriebe wären das etwa 90 bis 95 brauchbare Adressen. Jede weitere
Charge braucht denselben Website-Durchgang vor dem Schreiben. Die Zeit dafür ist gut
angelegt: Sie liefert gleichzeitig die Qualifikation und den Aufhänger.

**Bei Kaltakquise ersetzt Beobachtung die Beziehung.** Wo kein gemeinsames Projekt
existiert, muss der erste Satz beweisen, dass man den konkreten Betrieb angesehen hat.
Gründungsjahr, Generation, Mitarbeiterzahl und Sparten stehen auf fast jeder
Handwerkerseite und reichen dafür aus.

## Offen
- Versand macht Yasin selbst.
- Esse-RS: Empfänger klären.
- Kablitz und Exepd: eigene Fassung für Industriezulieferer, falls gewünscht.
- Nächste Charge: Prio A ab Rang 17, gleiche Vorgehensweise.

---

# Nachtrag: Betriebsgröße als Ausschlusskriterium

## Was
Yasin hat Faul + Bethäuser (rund 40 Mitarbeiter) und Boller-Bau (56 Mitarbeiter) aus
der Versandliste genommen und die Frage gestellt, ob ein Company Brain bei 30- bis
40-Mann-Betrieben überhaupt etwas bringt. **Esse-RS (35 Mann) wurde mit
zurückgestellt**, weil es unter dasselbe Kriterium fällt, auch wenn Yasin es nicht
genannt hat. Damit bleiben **sechs** versandfertige Mails. Die drei liegen vollständig
in `07-material/mails-prio-a/zurueckgestellt-zu-gross/`.

## Betriebsgröße: die fachliche Einschätzung

**Der Nutzen sinkt bei 40 Mann nicht, er steigt.** Wissensverlust, doppelte Wahrheiten
und Zuständigkeitslücken wachsen mit der Kopfzahl. Ein Fünf-Mann-Betrieb hat das
Problem kaum, weil der Chef alles weiß. Die Begründung "bringt nichts" trägt also
nicht.

**Was bei 40 Mann tatsächlich sinkt, ist die Verkaufbarkeit und die Lieferbarkeit:**

1. **Mehrere Entscheider.** Ab etwa 25 bis 30 Beschäftigten gibt es eine kaufmännische
   Leitung oder eine Bürokraft, die für Software zuständig ist. Die muss mitziehen,
   sonst passiert nichts. Aus einem Telefonat werden drei Termine.
2. **Bestehende Strukturen.** Diese Betriebe haben oft schon ein ERP oder eine
   ausgebaute Bausoftware, in der ein Teil dessen steht, was das Brain abbildet. Die
   Abgrenzung muss erklärt werden, statt dass das Brain eine leere Fläche füllt.
3. **Höhere Erwartung.** Schnittstellen, Rechteverwaltung, Ansprechpartner bei
   Störungen. Alles Dinge, die eine Ein-Mann-Agentur zusagen können muss.
4. **Mehr Aufwand beim Aufsetzen.** Mehr Bereiche, mehr Leute zu befragen, mehr
   Abstimmung, ohne dass der Preis automatisch mitwächst.

**Zielkorridor ab jetzt: 8 bis 25 Beschäftigte.**

- unter 8: kein Leidensdruck, zahlt nicht
- 8 bis 25: Wissen passt nicht mehr in einen Kopf, aber einer entscheidet allein
- 25 bis 50: Nutzen hoch, Zyklus lang, später interessant
- über 50: nicht dieser Markt

## Warum so
Yasins Instinkt führt zur richtigen Entscheidung, auch wenn die Begründung eine andere
ist. Für den Start einer Ein-Mann-Agentur zählt nicht, wo der Nutzen am größten ist,
sondern wo **ein Ja schnell fällt und die Lieferung in Tagen statt Wochen steht**. Das
ist der Korridor 8 bis 25. Die größeren Betriebe sind nicht für immer verloren,
sondern der zweite Schritt, wenn zwei oder drei Referenzen stehen.

## Was das praktisch heißt
**Die Mitarbeiterzahl steht in keiner öffentlichen Quelle** (kein Handelsregister,
kein Branchenverzeichnis, keine Handwerkskammer-Liste). Sie lässt sich nur mitnehmen,
wenn der Betrieb sie selbst auf die Website schreibt. Die Excel kann die Spalte daher
nicht führen. Folge: **Der Website-Durchgang vor jeder Mail bleibt Pflicht**, und die
Mitarbeiterzahl wird dabei mit erfasst. Das Prüfskript sucht sie bereits
(`Mitarbeiter`-Signal in `sammeln`-Auswertung).

Brauchbarer Nebenbefund: Wer 30 oder mehr Leute hat, schreibt die Zahl meist hin. Bei
den sechs verbliebenen Betrieben nennt keine Website eine Zahl, was eher dafür
spricht, dass sie im Korridor liegen.

## Verify (Nachtrag)
- Versandliste: 6 Dateien, zurückgestellt: 3 plus WARUM.md.
- Alle drei Zurückstellungen mit belegter Mitarbeiterzahl und Quelle dokumentiert.
- `python3 scripts/verify.py` grün.
