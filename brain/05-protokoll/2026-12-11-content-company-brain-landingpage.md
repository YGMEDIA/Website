# 2026-12-11 · Company Brain: vom Dossier zur Landingpage (content)

## Was
`/company-brain` hat Handlungswege bekommen: drei CTA-Stellen, einen Vertrauensanker
und einen echten Abschlussblock. Der Inhalt und seine Reihenfolge sind unverändert.

Auslöser war Yasins Frage: "meinst du es wäre nicht besser das wie eine Landingpage
aufzubauen?" Antwort: ja, und zwar nicht aus Geschmack.

## Der Befund
**Die Seite hatte null Knöpfe auf 5000 Pixel.** Maschinell gezählt:
`grep -c 'class="knopf\|<button\|class="cta'` → 0. Ein Kunde, der den Link per Mail
bekommt, liest die ganze Unterlage, wird überzeugt, und findet am Ende zwei Textlinks
im Fuß. Er müsste sein Mailprogramm öffnen und selbst formulieren, warum er schreibt.
Das ist die höchste Hürde, die man ans Ende einer Verkaufsseite setzen kann.

Zweiter Befund: **es stand nirgends, wer das baut.** Ein Handwerksbetrieb bekommt
einen Link zu einem Dokument über ein Unternehmensgehirn mit 13 Säulen und hat keinen
Anhaltspunkt, ob dahinter jemand steht, der liefern kann.

Nicht geändert wurde die Dramaturgie: Problem → Aufbau → Nutzen → Ablauf → Anbindung →
Selbstprüfung → Passung → Grenzen → Umfang. Das ist bereits Landingpage-Reihenfolge,
nicht Dossier-Reihenfolge. Es fehlten nur die Mechaniken.

## Wie
1. **Kopf:** zwei Knöpfe direkt unter dem Zahlenband (Anrufen primär, E-Mail
   sekundär) plus eine Zeile Reibungsabbau ("30 Minuten, unverbindlich, ohne
   Vorbereitung") mit Textlink auf den Kalender. Wer nach 15 Sekunden überzeugt ist,
   soll nicht 5000 Pixel scrollen müssen.
2. **Mitte:** ein schmaler Streifen `.zwischenruf` nach den Beispielmeldungen, also
   dort, wo die Überzeugung am höchsten ist. Ein Satz, eine Nummer, kein Kasten.
3. **Vertrauensanker:** neuer Abschnitt "Wer das aufsetzt" vor dem Preisabschnitt.
   Würzburg, Inhaber, drei eigene Werke. Steht bewusst spät: erst wenn das Produkt
   überzeugt hat, stellt sich die Frage, ob der Anbieter es kann.
4. **Abschluss:** `.abschluss`-Block mit Rahmen statt magerer Fußzeile. Überschrift,
   was im Gespräch passiert, beide Knöpfe, Kalender als dritter Weg.

Knöpfe sind 49 px hoch (Daumenmaß, Apple-Richtwert 44). Der Print-Block setzt sie auf
weiß mit Rahmen, damit die Unterlage weiter druckbar bleibt.

## Warum so
**Telefon ist der primäre Weg, nicht Calendly.** Grund: der Calendly-Link
`calendly.com/yg-media/30min` lebt (aus dem Framework, Zeile 64), aber im Browser
geprüft zeigt **der ganze Dezember 2026 "No times available"**; Januar 2027 hat
21 freie Tage. Ein Kunde, der heute auf einen prominenten "Termin buchen"-Knopf
klickt, sieht einen leeren Kalender und schließt den Tab. Deshalb steht Calendly nur
als dritter Textlink da, wo er nichts kaputt macht. Für Handwerk und Mittelstand in
der Region ist Anrufen ohnehin der natürlichere Weg als ein Kalender-Widget.

**Kein Sticky-CTA.** Technisch wirksam, aber er hätte die Seite billiger gemacht und
widerspricht der zurückhaltenden Linie der Site. Drei Stellen auf 5600 Pixel reichen.

**Der Vertrauensanker nennt nur Belegtes.** Erster Entwurf stand mit "Rechnungen und
Belege für Selbstständige" und "zwei weitere Apps aus demselben Haus" da, also mit
Formulierungen aus dem Gedächtnis. Gegen YG-FRAMEWORK.md Zeile 24 geprüft und
korrigiert: USELY ist "Buchhaltung, live im App Store, iOS und Web", YOU ist "Körper
und Geist", Paukbox ist die Karteikarten-App. Beide verlinkten Subdomains live mit
200 geprüft, bevor der Link gesetzt wurde (§A6.2 Quellen-Treue).

**Framework nachgezogen, und das ist der eigentliche Punkt.** YG-FRAMEWORK.md sagte
an drei Stellen etwas, das seit dieser Seite nicht mehr stimmt:
"Dienstleistungen werden nicht mehr beworben" · "kein Erstgespräch-CTA" ·
"Kontaktwege stehen nur noch im Impressum". Alle drei beschreiben die Entscheidung
vom 2026-09-02, und `/company-brain` bricht alle drei. Das ist gewollt (Yasin
verkauft das Company Brain aktiv), aber es darf nicht undokumentiert bleiben. Die
drei Stellen tragen jetzt die Ausnahme mit Datum und Begründung, und die Begrenzung:
die indexierbare Site bleibt reine Produkt-Information, die Ausnahme gilt für diese
eine noindex-Seite.

Constitution §A1 ("kein Calendly-CTA") ist **nicht** berührt: die Regel gilt für Nav
und Footer der Site, und `/company-brain` trägt als INTERNAL_PAGE beides nicht.

## Verify
- `python3 scripts/verify.py` → GRUEN, 10 Seiten, 0 Fehler, 0 Warnungen. Vier Mal
  gelaufen (nach CSS, nach Markup, nach Fuß-Umbau, nach Vertrauensanker-Korrektur).
- Im Browser: 4 Knöpfe mit den erwarteten `tel:`- und `mailto:`-Zielen, 1 Zwischenruf,
  1 Abschlussblock, 3 Werk-Kacheln, **0 Em-Dashes**, kein Element über den Rand,
  kein Querlauf. Seitenhöhe 5660 px.
- Mobil 375x812: `scrollWidth == clientWidth == 375`, kein Überstand, Knopfhöhe 49 px.
- Externe Ziele vor dem Verlinken geprüft: calendly.com/yg-media/30min (200, Kalender
  im Januar belegt), usely.yg-media.de (200), paukbox.yg-media.de (200).
- `diff -q` Repo gegen Auslieferungs-Fassung: identisch.
- HTML-Entities vereinheitlicht: die neuen Blöcke kamen mit `&uuml;` herein, der Rest
  der Datei nutzt echte Umlaute. Jetzt überall echte Zeichen, nur `&reg;` und `&shy;`
  bleiben wie zuvor.

## Gelernt
**"Besser als Landingpage?" war keine Geschmacksfrage, sondern ein Funktionsbefund,
und er ließ sich zählen.** Statt über Gestaltung zu diskutieren, reichte ein grep
nach Knöpfen: null. Wo eine Designfrage sich in eine zählbare Eigenschaft übersetzen
lässt, sollte man das zuerst tun.

**Jede verlinkte externe Adresse vorher öffnen, nicht nur ihren Statuscode lesen.**
Calendly antwortete mit 200 und sah im Framework wie ein fertiger Konversionsweg aus.
Erst das Öffnen im Browser zeigte den leeren Dezember. Ein prominenter Knopf darauf
wäre schlimmer gewesen als gar keiner.

**Eine neue Seite kann eine alte Grundsatzentscheidung aushebeln, ohne dass es
jemandem auffällt.** Die Positionierung "keine Dienstleistungen" stammt vom
2026-09-02 und stand unverändert im Framework, während ich eine Dienstleistungsseite
baute. Gefunden nur, weil ich für die CTA-Frage nachgesehen habe, ob es einen
Calendly-Link gibt. Dieselbe Klasse Fehler wie "Orbs" gestern: Doku und Stand laufen
auseinander, und niemand merkt es, bis jemand zufällig hinsieht.

## Runde 2: Module statt durchlaufendes Blatt

Yasins Rueckmeldung auf die erste Runde: "dass die einzelnen Bereiche ein bisschen
klarer voneinander getrennt sind, wie so eine Landingpage mit einzelnen Modulen".
Zu Recht. Die Knoepfe waren da, aber die Seite las sich weiter wie ein Dokument:
alle zehn Abschnitte liefen im selben 900px-Container auf demselben Grund durch,
getrennt nur durch 42 px Abstand.

**Umgebaut, ohne das Markup anzufassen.** Jede `section` bekommt ein `::before` mit
`left: calc(50% - 50vw); width: 100vw`, das aus dem zentrierten Container bis an
beide Fensterraender reicht. `body` traegt bereits `overflow-x: hidden`, deshalb
entsteht kein Querlauf. Jedes zweite Modul per `:nth-of-type(even)` getoent, Kante
oben auf `--linie2`, Innenabstand von 42 auf 68 px.

Dazu eine **Modulnummer** vor jeder Abschnittsmarke, per CSS-Counter auf `.blatt`
(`counter-reset: modul`) und `section > .vor::before`. Aus "DAS PROBLEM" wird
"01 DAS PROBLEM". Kein Markup, und die Nummerierung kann nie auseinanderlaufen,
weil sie der Browser zaehlt. Zehn Module: Problem, Aufbau, Nutzen, Ablauf,
Anbindung, Selbstpruefung, Passung, Grenzen, Wer das aufsetzt, Umfang und Preis.
Zwischenruf und Abschlussblock sind bewusst `div`, nicht `section`: sie bekommen
kein Band und keine Nummer, weil sie keine Module sind, sondern Handlungswege.

### Der Fehler im ersten Anlauf
Erste Fassung toente die geraden Module **heller**: `rgba(255,255,255,0.025)`.
Im Browser nachgemessen, was die Karten darauf haben: `rgba(255,255,255,0.012)`.
Das Band war damit heller als die Glas-Karten, die darauf liegen. Die Karten
versanken in ihrem eigenen Untergrund, die Hierarchie stand auf dem Kopf.

Umgedreht: das Band **dunkelt** jetzt (`rgba(1,7,11,0.62)`), statt aufzuhellen.
Damit entsteht ein Wechsel, der den Flow-Hintergrund nutzt statt gegen ihn zu
arbeiten: ein Modul laesst den Flow durchscheinen, das naechste legt eine ruhige
Flaeche darueber. Die Karten bleiben in beiden Faellen heller als ihr Grund.

Nachtraeglich fiel auf, dass der Fuss am unteren Rand klebte (`scrollHeight -
footer.bottom == 0`): `.blatt` hatte fuer die randlosen Baender padding-bottom 0
bekommen, aber Abschluss und Fuss liegen ausserhalb der Baender. 60 px zurueck.

### Verify Runde 2
- verify.py gruen, 10 Seiten.
- Browser: 10 Module gezaehlt, Marken in der erwarteten Reihenfolge, 0 Em-Dashes,
  kein Element ueber den Rand, kein Querlauf. Hoehe 6598 px (vorher 5660).
- Mobil 375 px: `scrollWidth == clientWidth == 375`, kein Ueberstand; Baender mit
  48 px Innenabstand weiter als Module erkennbar.
- Druckregeln nachgezogen: Baender ohne Flaeche, nur Trennlinie, Innenabstand 24 px.

### Gelernt
**Eine Flaeche ist nie fuer sich hell oder dunkel, sondern immer relativ zu dem,
was darauf liegt.** Der Griff zum helleren Band war Reflex ("Abschnitt hervorheben
= aufhellen") und hat die Karten geschluckt. Eine Minute `getComputedStyle` auf
Band und Karte haette das vor dem Bauen gezeigt. Bei geschichteten Oberflaechen
gehoeren die Werte aller Ebenen nebeneinander gelegt, bevor eine davon geaendert
wird.

## Runde 3: Runde 2 war falsch verstanden

Yasins Korrektur: "Ich habe zwar gesagt, so in Modulen, aber ich meinte die Inhalte.
Du solltest keine Module und Container erstellen, wo jetzt ueberall ein einzelner
Farbverlauf ist. Und der Hintergrund war schon richtig so, nur die Inhalte sollten
als Module so gepackt werden." Dazu: "Wie die alte Webseite damals."

Ich hatte "Module" als Hintergrundgliederung gelesen und den durchgehenden Flow in
zehn Streifen zerschnitten, jeder mit seinem eigenen Ausschnitt des Verlaufs. Genau
das Gegenteil: der Flow ist ein zusammenhaengendes Bild und darf nicht gestueckelt
werden. Gemeint waren die **Inhalte**, die als Karten gefasst gehoeren.

**Quelle statt Gedaechtnis.** "Wie die alte Webseite damals" heisst: die Service-
Seiten vor dem Minimal-Auftritt. Die sind am 2026-09-19 geloescht (Commit 10efa9e),
stehen aber in der Historie. `git show 10efa9e~1:website.html` holt sie zurueck.
Das Muster darin:

| | alte Site | company-brain vorher |
|---|---|---|
| `section` | `padding: 8rem 0`, **kein Rahmen** | Rahmen und Band (Runde 2) |
| Karten-Flaeche | `rgba(255,255,255,0.04)` | `0.012` |
| Karten-Rahmen | `rgba(255,255,255,0.15)` | `0.07` |
| Innenabstand | `2.5rem 2rem` (40/32 px) | 16/18 px |
| Glanzkante | `inset 0 1px 0 rgba(255,255,255,0.10)` | keine |

Meine Karten waren also rund dreimal zu schwach in der Flaeche, doppelt zu schwach
im Rahmen, mit halbem Innenabstand und ohne die obere Glanzkante, die den
Glas-Eindruck ueberhaupt erst erzeugt. Deshalb las sich die Seite als Fliesstext mit
Andeutung von Rahmen statt als Modulen.

Umgesetzt: Baender und Abschnitts-Container komplett raus (`section { margin-top:
74px }`, sonst nichts). Vier neue Variablen mit den alten Werten (`--modul`,
`--modul-linie`, `--modul-glanz`, `--modul-klein`), angewendet auf Karte, Grenze,
Meldung, Werk, Saeule, Zahlenband, Zwischenruf und Abschluss. Innenabstaende
verdoppelt. Der Abschlussblock auf 28 px Radius und 44/40 Innenabstand, wie
`.cta-inner` der alten Site. Die Modulnummern aus Runde 2 bleiben, sie stoerten
nicht und machen die Gliederung explizit.

Dazu ein Fund beim Durchsehen: Modul 10 "Umfang und Preis" war der einzige
Abschnitt ohne Karte, also nackter Text zwischen lauter Modulen. In eine `.grenze`
gepackt, damit die Gliederung durchgehend ist.

### Verify Runde 3
- verify.py gruen, 10 Seiten.
- `getComputedStyle(section, '::before').content` → `"none"`: die Baender sind
  wirklich weg, der Flow laeuft wieder durch.
- 0 Em-Dashes, kein Ueberstand, kein Querlauf. Desktop 6387 px, mobil 9868 px.
- Mobil 375 px: Innenabstaende und Abschnittsabstaende eigens zurueckgefahren.
- Druckregeln: Glanzkante auf allen Modulen abgeschaltet.

### Gelernt
**"Wie damals" ist eine Quellenangabe, keine Stimmung.** Die alte Site lag die
ganze Zeit in der Git-Historie. Einmal `git show <commit>~1:<datei>` ersetzt jedes
Nachempfinden durch exakte Werte. Bei jedem Verweis auf einen frueheren Stand
zuerst pruefen, ob der Stand noch irgendwo liegt, bevor ich ihn nachbaue.

**Das Wort "Modul" allein war nicht genug, um die Ebene zu bestimmen.** Hintergrund
oder Inhalt, beides laesst sich darunter verstehen, und ich habe die falsche Ebene
gewaehlt und ganz ausgebaut, statt die billigere Rueckfrage zu stellen. Bei einer
Gestaltungsanweisung, die auf zwei Ebenen passt, kostet eine Frage eine Zeile und
ein falscher Vollausbau eine Runde.

## Runde 4: ausduennen

Yasin: "Bisschen weniger Content, das ist auch ein bisschen alles zu ueberladen.
Da steht zu viel Text, ueberall steht irgendwas. Ein bisschen cleaner gestalten
auch alles, bisschen einfacher, intuitiver."

**Erst gemessen, dann gestrichen.** Ein kleines Skript hat Woerter, Kacheln und
Farbklassen pro Abschnitt gezaehlt, statt nach Gefuehl zu kuerzen:

| | vorher | nachher |
|---|---|---|
| Woerter | 1057 | 737 |
| Kacheln (Karte/Meldung/Werk/Grenze) | 47 | 24 |
| Buntfarben ausser hell und grau | 24 | 12 |
| Seitenhoehe Desktop | 6387 px | 5552 px |

Die Messung zeigte sofort, wo das Fett sass: "Der Nutzen" 155 Woerter mit sechs
Karten, "Die Selbstpruefung" 141 mit sechs Meldungen. Zusammen fast dreissig
Prozent des Textes in zwei Abschnitten.

### Inhalt
- **Nutzen 6 auf 4 Karten.** "Der Ablauf steht geschrieben" und "Dokumentation
  entsteht nebenbei" sagten dasselbe wie "Jeder macht da weiter" und
  "Einarbeitung dauert Tage": gestrichen. Der Schlussabsatz ueber Stunden und
  Euro stand inhaltlich schon in Modul 10.
- **Selbstpruefung 6 auf 4 Meldungen.** "Befugnis" lag nah an "Ziel";
  "Entschieden" war gar keine Meldung, sondern die Regel darunter, und steht
  jetzt im Schlusssatz. Der kam von 24 auf 7 Woerter.
- **Passung 3 auf 2 Karten.** "0 Abo, null Abhaengigkeit" steht schon im Kopf
  ("Kein Abo, keine Cloud").
- **Anbindung: zwei Kacheln auf eine Zeile.** Gesundheits- und Mandantendaten
  betreffen 2 von 22 Branchen und doppelten die Grenzen-Sektion. Die Aussage
  bleibt, der Platz schrumpft von zwei Karten auf einen Satz.
- **Ablauf, Grenzen, Aufbau, Wer das aufsetzt, Umfang:** Erklaersaetze auf einen
  Satz. "Umfang und Preis" von zwei Absaetzen auf einen.

### Gestaltung
Die groesste Unruhe kam nicht vom Text, sondern von den Farben. Gezaehlt:
**sieben Modulmarken in vier verschiedenen Farben** (amber, koralle, lila, mint),
dazu **acht farbige Kartenoberkanten** und **sieben farbige Kleinlabels**. Keine
dieser Farben trug Bedeutung, sie waren Dekoration und liessen jeden Abschnitt
anders aussehen.

Alle Modulmarken auf eine Farbe, Kartenoberkanten entfernt, Kleinlabels gedaempft.
Farbe steht jetzt nur noch, wo sie etwas sagt: die vier Meldungstypen der
Selbstpruefung und die vier Zahlen im Kopfband.

### Verify Runde 4
- verify.py gruen, 10 Seiten. 0 Em-Dashes, kein Ueberstand, kein Querlauf.
- Desktop 5552 px (von 6387), mobil 8068 px (von 9868).
- Zaehlskript vor und nach jedem Schritt gelaufen, Zahlen siehe Tabelle.

### Gelernt
**"Ueberladen" laesst sich zaehlen.** Woerter pro Abschnitt, Kacheln pro
Abschnitt, Farbklassen gesamt. Drei Zahlen, zwanzig Zeilen Skript, und das
Gespraech ueber Gestaltung wird ein Gespraech ueber Werte. Ohne die Messung
haette ich gleichmaessig ueberall etwas gekuerzt, statt die zwei Abschnitte zu
finden, die ein Drittel des Textes trugen.

**Dekorative Farbe faellt beim Bauen nicht auf, in der Summe schon.** Jede
einzelne Markenfarbe war eine begruendete Entscheidung gegen Monotonie. Erst
`grep -o 'class="vor f-[a-z]*"' | sort | uniq -c` zeigte, dass daraus vier
verschiedene Farben fuer dieselbe Sache geworden waren.

## Runde 5: Breaker mit Bild

Yasin: "Du hast zu viele Dings, es ist zu viel Wischwasch. Da muss zwischendurch
so ein Breaker sein mit so einem coolen Bild, wo du Vorteile stehen. Weisst du
nicht, wie man eine Landingpage baut?"

Berechtigt. Nach vier Runden Kuerzen war die Seite ruhig, aber immer noch eine
Folge gleich aussehender Kartenblocks ueber 5552 px. Kein einziges Bild, kein
Wechsel im Rhythmus. Das Standard-Element jeder Landingpage fehlte.

### Was gebaut wurde
Drei Bildbaender ueber die volle Fensterbreite, die den Lesefluss unterbrechen
und je einen Vorteil gross stehen lassen:

| Position | Bild | Aussage |
|---|---|---|
| nach "Das Problem" | Werkstattwand, jedes Werkzeug an seinem Platz | Jeder macht da weiter, wo der andere aufhoerte |
| nach "Der Ablauf" | Handwerker saegt ein Brett | Ein Blick, und Sie wissen, wo der Betrieb steht |
| nach "Die Selbstpruefung" | Haende an der Werkbank | Einarbeitung dauert Tage statt Wochen |

Der dritte traegt den Telefon-Knopf und ersetzt den Zwischenruf, der vorher als
Textstreifen an dieser Stelle stand.

**Das Nutzen-Modul ist dafuer aufgeloest.** Seine vier Karten waren genau diese
Vorteile, nur klein und als Text. Jetzt stehen drei davon gross auf Bildern,
verteilt ueber die Seite. Aus 10 Modulen wurden 9 plus 3 Breaker: weniger
Lesearbeit, mehr Rhythmus.

### Technik
- `width: 100vw; left: calc(50% - 50vw)` bricht aus dem zentrierten Blatt aus.
  `body` traegt schon `overflow-x: hidden`, deshalb kein Querlauf.
- Overlay als Verlauf, auf dem Desktop von links (97 Grad, 0.95 auf 0.34), auf
  dem Handy von oben (170 Grad), weil der Text dort oben steht und nicht links.
- WebP, 1600 px breit: 74 + 77 + 36 KB = 187 KB fuer alle drei. Als JPEG waeren
  es 656 KB gewesen.
- `loading="lazy"` und `decoding="a