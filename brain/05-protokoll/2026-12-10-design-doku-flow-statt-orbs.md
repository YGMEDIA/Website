# 2026-12-10 · Doku-Abgleich: Flow statt Orbs (design)

## Was
Zwei Stellen der Projektdokumentation beschrieben einen Hintergrund, den es seit dem 20.09.2026 nicht mehr gibt.

1. **CLAUDE.md §A1** listete als unantastbare DNA jeder Seite: „Canvas-Hintergrund, Orbs, Grid, Grain, Glass-Cards".
   Canvas, Orbs und Grid wurden mit Constitution v1.8 vom Flow abgeloest.
2. **YG-CONSTITUTION §A1** beschrieb den Flow korrekt, nannte aber **drei** Farbfelder. Gebaut sind **vier**.

Keine Zeile Seiten-Code geaendert. Nur die Beschreibung zieht auf den gebauten Stand nach.

## Wie
- CLAUDE.md §A1 nennt jetzt den Flow mit seinen Kennwerten (`.flow`, vier blaue Felder auf `--bg #020C12`,
  `mix-blend-mode: screen`, `blur(52px)`), das Grain und die Glass-Cards. Dazu ausdruecklich das Verbot:
  keine Orbs, kein Raster, keine Canvas-Partikel, mit Datum und Quelle der Ablösung.
  Ergaenzt um den Hinweis, dass verify.py `class="flow"` auf jeder DNA-Seite prueft (scripts/verify.py:137).
- Constitution §A1: „drei weichen blauen Farbfeldern" → „**vier** weichen blauen Farbfeldern (`.flow-a` bis `.flow-d`,
  `mix-blend-mode: screen`, `filter: blur(52px)`)", Grain-Quelle (`body::after`, feTurbulence) benannt.
- Constitution auf **v2.2** gehoben, Eintrag in der Gesetzes-Historie.

## Warum so
**Warum ueberhaupt:** CLAUDE.md ist die Datei, die jede neue Session zuerst liest. Stand dort „Orbs",
baut die naechste Session Orbs nach oder haelt den Flow fuer einen Verstoss. Eine Regel, die etwas
verlangt, das verify.py gar nicht mehr zulaesst, ist schlimmer als keine Regel.

**Warum die Zahl zaehlen statt schaetzen:** `grep -o 'class="flow-[a-d]"'` auf allen acht DNA-Seiten,
ueberall 4. Die Constitution sagte drei. Vermutlich wurde beim Schreiben das vierte Feld (`.flow-d`,
das einzige, das sich verschiebt statt zu rotieren) uebersehen.

**Warum die Historie unangetastet bleibt:** Protokolle, Specs und die aelteren Changelog-Zeilen nennen
weiter Orbs, Canvas und Grid. Das ist dort richtig, weil sie den damaligen Stand beschreiben.
Eine Historie, die man rueckwirkend glaettet, ist keine mehr. Korrigiert wird nur, was als
**geltende Regel** gelesen wird: CLAUDE.md und die Constitution.

## Verify
- `python3 scripts/verify.py` → GRUEN, 9 Seiten + 2 Weiterleitungen, 0 Fehler, 0 Warnungen.
- `grep -o 'class="flow-[a-d]"' | wc -l` auf index.html, en/index.html, impressum, datenschutz,
  nutzungsbedingungen, en/legal-notice, en/privacy-policy, en/terms-of-use → jeweils **4**.
- `grep -rn "Orb" CLAUDE.md` → **0 Treffer**.
- Werte gegen index.html geprueft: `--bg #020C12`, `rgba(16,118,174,0.46)`, `rgba(10,88,146,0.42)`,
  `rgba(22,142,192,0.24)`, `rgba(8,70,118,0.38)`, `blur(52px)`, `mix-blend-mode: screen`, feTurbulence-Grain.

## Gelernt
**Der Fund kam von aussen.** Aufgefallen ist der Widerspruch nicht im Repo, sondern beim Bau einer
Unterlage in einem anderen Ordner: die DNA wurde aus CLAUDE.md nachgebaut, und das Ergebnis sah
falsch aus, weil CLAUDE.md falsch war. Wer Design aus der Doku nachbaut statt aus dem Code,
findet genau solche Luecken.

**Regel fuer kuenftige Design-Beschluesse:** Aendert sich ein DNA-Merkmal, ist die Arbeit erst fertig,
wenn **drei** Stellen stimmen: der Code, die Constitution **und** die Kurzform in CLAUDE.md.
Am 20.09. wurden nur die ersten beiden nachgezogen; die Kurzfassung blieb 81 Tage lang falsch stehen.

**Rueckfluss:** keine neue Regel noetig, aber die Pruefung „CLAUDE.md gegen Constitution" gehoert
in den Blick, wenn §A1 das naechste Mal angefasst wird.
