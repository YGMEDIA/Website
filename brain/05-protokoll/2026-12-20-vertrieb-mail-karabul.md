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
