# 2026-12-20 · Vertrieb: Anschreiben Company Brain an Dr. Karabul (Kinderarztpraxis TBB)

## Was
Erstes Kundenanschreiben für das Company Brain geschrieben. Empfängerin:
Dr. med. Nesrin Karabul, Kinderarztpraxis Tauberbischofsheim, Bestandskundin
(YG MEDIA hat ihre Website gebaut). Entwurf liegt in zwei Fassungen:
- `brain/07-material/mail-karabul-company-brain.md` (mit Begründungen)
- `brain/07-material/mail-karabul-company-brain.txt` (kopierfertig, ohne Markdown)

Yasin verschickt sie selbst aus seinem Postfach. Nicht gesendet von hier.

## Wie
Website kinderarzt-tbb.de in Chrome durchgeklickt (Startseite, Praxis, Termin
buchen, Kontakt). Befunde, die die Mail tragen:

| Fund | Verwendung |
|---|---|
| **Lehrpraxis für Pädiatrie der Universität Würzburg** | Einarbeitung ist bei ihr Auftrag, nicht Nebenthema. Trägt Vorteil 3. |
| **Zwei Ärzte** (Karabul + Dr. Matthias Hübener, Kinderpneumologie/Neonatologie) | Vertretung und Zuständigkeiten sind real. Trägt Vorteil 1. |
| **Praxisübernahme von Dr. Ebert** (Hübener dort seit 2015, Karabul Inhaberin seit 2025) | Exakt der Problembefund "niemand weiß mehr, warum man es damals so geregelt hat". |
| Eigenes Labor, drei Behandlungsräume, neun Leistungsbereiche, Notdienstregelung, Studienarbeit NETSTAP | Belege, dass viel Betrieb um die Medizin herum liegt, der ins Brain darf. |

Kontaktdaten: Würzburger Str. 1, 97941 Tauberbischofsheim, 09341 3100,
info@kinderarzt-tbb.de.

## Warum so
**Die Datenschutzgrenze steht im dritten Absatz, nicht am Ende.** Bei einer Ärztin
ist "was passiert mit meinen Patientendaten" die Frage über allem. Wer sie erst auf
Seite zwei beantwortet, wird nicht bis dahin gelesen. Formulierung nach Dossier
Abschnitt 5: PVS wird nicht angebunden, Gesundheitsdaten bleiben draußen, keine
wegklickbare Einstellung.

**Yasins Satz "wenn sie sowieso schon mit KI arbeitet, ist das ein Muss" wurde zum
Konditional.** Auf der Website ist keine KI-Nutzung zu sehen; die PraxisApp "Meine
pädiatrische Praxis" ist das Angebot des Berufsverbands und kein KI-Werkzeug. Eine
falsche Annahme im ersten Absatz kostet die Glaubwürdigkeit für die ganze Mail.
Steht jetzt als "Falls Sie schon mit KI arbeiten, merken Sie das vermutlich längst."

**Kein Calendly-Link.** Der Dezember ist dort leer (bekannter offener Punkt 0z).
Ein Klick ins Leere tötet die Mail. Stattdessen Handynummer 0177 4476392 und die
Bitte um zwei Zeitvorschläge. Deckt auch Yasins Wunsch ab, dass ein Termin zwischen
den Jahren möglich ist.

**Kein Preis.** Konsistent mit der Unterlage und Dossier Abschnitt 9.

## Verify
- Textfassung: 370 Wörter, 0 Sternchen, 0 Gedankenstriche, Umlaute korrekt (UTF-8).
- Keine Preisangabe, keine Terminzahl im Text.
- Keine Behauptung über bestehende KI-Nutzung.
- Kein Calendly-Link.
- `python3 scripts/verify.py` grün (brain/ wird nicht geprüft, Gate trotzdem gefahren).

## Gelernt
Bei Praxen, Kanzleien und Pflegediensten gehört die Datenschutzgrenze in die
**Eröffnung** des Anschreibens, nicht in die Grenzen-Sektion am Ende. Die Grenze ist
dort kein Nachteil, den man spät einräumt, sondern das stärkste Verkaufsargument:
Sie ist der Grund, warum ein Arzt überhaupt weiterliest. Kandidat für die
Patterns-Sammlung, sobald ein zweites Praxis-Anschreiben dazukommt.

---

# Nachtrag: Muster-Anschreiben Handwerksbetrieb (2026-12-20)

## Was
Yasin hat die Karabul-Mail verschickt und ein Muster für Handwerksbetriebe
angefordert, das er selbst auf mehrere Empfänger anpasst.
`07-material/mail-muster-handwerk.txt` (363 Wörter, fünf Platzhalter) plus `.md`
mit Anleitung und Gewerk-Varianten.

## Warum so
**Das Hauptargument dreht sich gegenüber der Praxis-Mail um.** Bei Dr. Karabul war
die Nicht-Anbindung der Fachsoftware das Verkaufsargument (Gesundheitsdaten). Beim
Handwerk ist die Anbindung selbst das Argument: Handwerkersoftware, Buchhaltung,
Lager und Kalender laufen zusammen, für jeden Wert ist festgelegt, welches System
führt. Wer die Praxis-Mail als Vorlage nimmt, verkauft dem Handwerker ausgerechnet
die Einschränkung. Das steht ausdrücklich in der Anleitung.

Aufhänger ist der Dossier-Satz "Was haben wir dem Kunden letztes Jahr berechnet?",
hier als Betreffzeile. Für Handwerksbetriebe der stärkste Einstieg, weil die Antwort
heute eine Suche durch vier Systeme und einen Anruf ist.

**Die Anknüpfung an die frühere Zusammenarbeit ist als wichtigster Platzhalter
markiert,** mit der Regel: Fällt einem zu einem Namen nichts ein, ist er der falsche
Empfänger für diese Runde. Das ist die Lehre aus der Karabul-Mail, wo genau dieser
erste Satz den Unterschied zu Kaltakquise macht.

**Fachsoftware nur bei Gewissheit einsetzen.** Ein falscher Produktname (pds statt
Streit) ist schlimmer als die allgemeine Formulierung, weil er zeigt, dass nicht
hingesehen wurde.

## Offene Abhängigkeit
Die Zeile "Ich zeige Ihnen das am besten an einem aufgesetzten Betrieb" deckt heute
nur die fiktive Demo "Elektro Vierstein". Vorschlag an Yasin: das Brain bei Felgen
Brillant aufsetzen, dann wird daraus ein echter Referenzbetrieb. Entscheidung offen.

## Verify
- 363 Wörter ohne Platzhalter-Hinweise, 0 Gedankenstriche, 0 Sternchen.
- Kein Preis, keine Terminzahl, kein Calendly-Link, keine KI-Nutzungs-Behauptung.
- Fünf Platzhalter, alle in der Anleitung erklärt; Prüfregel "nach [[ suchen".
