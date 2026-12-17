# 2026-12-17 · Betrieb · Deploy scheiterte an 70-MB-Artefakt

## Was
Der Deploy des Breaker-Commits (03a8cd6) schlug fehl, danach auch ein frisch
angestossener Lauf. Ursache gefunden und behoben: vier tote Assets von zusammen
52 MB aus `assets/` entfernt. Artefakt von 70 MB auf ~18 MB.

## Wie diagnostiziert
1. `gh run view --log-failed`: `deploy-pages@v4` meldet **"Found 0 artifact(s)"**,
   obwohl `upload-pages-artifact@v3` im selben Job gruen war.
2. Die Regel vom 2026-12-10 angewandt (nie `rerun`, immer `gh workflow run`) —
   **half diesmal nicht**, der neue Lauf scheiterte identisch.
3. Die Fehlermeldung selbst fragt nach githubstatus.com. Geprueft:
   `All Systems Operational`, 0 offene Vorfaelle. Also kein Ausfall.
4. `gh api .../actions/artifacts`: das Artefakt **existiert**, `expired=false`,
   **70.320.611 Bytes**. Der Deploy-Schritt fragte 2,6 Sekunden nach dem Upload ab.
   Also eine Wettlaufsituation, die mit der Artefaktgroesse waechst.
5. `du -sh assets/` → **64 MB**. 40 Dateien, davon laut
   `grep -rhoE 'assets/[A-Za-z0-9._@-]+'` nur **10 referenziert**.

## Was entfernt wurde
| Datei | Groesse | zuletzt verlinkt |
|---|---|---|
| Adidas-Virtuell-Reality-App-1.png | 19,6 MB | nie in einer HTML |
| AI-Automation-Video.mp4 | 18,0 MB | d0e7a4c, Mai 2026 |
| lila-1.jpg | 12,1 MB | 604c885 "Version 2.0", Mai 2026 |
| derma-1.jpg | 2,3 MB | 604c885 "Version 2.0", Mai 2026 |

Altlasten der alten Service-Seiten, die am 2026-09-19 geloescht wurden. Die Bilder
blieben liegen und wurden seither bei **jedem** Deploy mit hochgeladen.

Die restlichen 26 ungenutzten Dateien (Logos wie Felgen-Brillant.png, usely-1.png,
Paukbox-Logo.png, YG-Founder.png) bleiben vorerst liegen: zusammen nur wenige MB,
und sie koennten extern per direkter URL verlinkt sein, etwa in einem Pitch Deck
oder einer Mail. Das ist eine eigene Aufraeumrunde mit Yasin.

## Verify
- verify.py gruen, 10 Seiten.
- `assets/` von 64 MB auf 12 MB.
- Deploy nach dem Aufraeumen gruen, Seite live geprueft.

## Gelernt
**Die Regel vom 2026-12-10 war unvollstaendig.** Sie sagte: bei gescheitertem
Pages-Deploy nie `rerun`, immer `gh workflow run`. Das stimmt weiter fuer das
Doppel-Artefakt-Problem, behandelte hier aber nur das Symptom. Am 10.12. klappte
der neue Lauf zufaellig, weil die Wettlaufsituation mal so und mal so ausgeht.

**Richtige Reihenfolge jetzt:** bei "Found 0 artifact(s)" zuerst
`gh api repos/.../actions/artifacts` — existiert das Artefakt und wie gross ist es?
Ab etwa 50 MB ist die Groesse die Ursache, nicht GitHub. Erst dann `gh workflow run`.

**Ein Deploy-Gate prueft Inhalt, nicht Gewicht.** verify.py war bei 70 MB genauso
gruen wie bei 18 MB. Niemand faellt auf, dass jeder Deploy 52 MB tote Bilder durchs
Netz schiebt, solange er durchgeht. Kandidat fuer eine neue verify-Regel: warnen,
wenn eine Datei in `assets/` von keiner HTML referenziert wird.
