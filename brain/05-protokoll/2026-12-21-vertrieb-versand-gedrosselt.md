# 2026-12-21 · Vertrieb: Versand der 72 Mails, einmal gedrosselt, dann durch

## Was
Die 72 versandfertigen Akquise-Mails gingen über Mail.app vom Rechner raus, aus dem Konto
YG MEDIA mit `info@yg-media.de`. **Alle 72 sind versendet.** Der erste Lauf brach nach 59
Mails ab, weil IONOS drosselte; der zweite Lauf mit deutlich längerer Pause brachte die
restlichen 13 ohne einen einzigen Fehler durch.

## Warum nicht über eine Versand-API
`yg-media.de` ist bei Resend gar nicht eingerichtet. Verifiziert sind dort nur
`usely.yg-media.de` (Versand aktiv) und `in.usely.yg-media.de` (nur Empfang). Über die
USELY-Domain zu senden wäre doppelt falsch gewesen: falsche Absenderadresse und ein
Reputationsrisiko für die Domain, über die ein laufendes Produkt seine
Transaktionsmails verschickt. Dazu schließen Resends Bedingungen Kaltakquise aus, und
das Konto hängt an USELY.

Der Weg über das eigene Postfach ist ohnehin der bessere: Eine Einzelansprache aus dem
echten Postfach sieht aus wie das, was sie ist. 72 identisch getaktete API-Mails tragen
die Signatur eines Massenversands.

## Die Drosselung
Gesendet wurde mit zufälliger Pause von 25 bis 55 Sekunden. **Nach 59 Mails in 39
Minuten hat IONOS die SMTP-Verbindung gekappt.** Der Befund stand nicht im Log, sondern
in der Socket-Tabelle:

```
lsof -nP -iTCP:25 -a -c Mail
TCP 192.168.178.118:51871->213.165.67.113:25 (CLOSE_WAIT)
```

**CLOSE_WAIT heißt: die Gegenseite hat geschlossen, das Programm hat es noch nicht
verarbeitet.** Mail.app wartete danach auf eine Antwort, die nicht mehr kam, und
reagierte auf gar nichts mehr, auch nicht auf AppleScript (Fehler -1712,
Zeitüberschreitung). Der Empfang lief weiter, 10 IMAP-Verbindungen standen; blockiert
war nur das Senden.

Rechnerisch waren es rund 1,5 Mails pro Minute. Das ist für ein normales
Postfach-Sendelimit zu viel. Die Taktung war also zu optimistisch, obwohl sie als
Vorsichtsmaßnahme gedacht war.

## Ein Sonderfall, der Sorgfalt braucht
Bei **Mail 63 (Belschner)** lief der Sendebefehl in die Zeitüberschreitung. Das heißt
nicht, dass die Mail nicht raus ist: Mail.app kann sie abgeschickt und nur die
Rückmeldung verschluckt haben. Solange Mail hängt, lässt sich der Gesendet-Ordner nicht
abfragen.

Deshalb gibt es jetzt `scripts/akquise/unklar.txt`. Dateien, die dort stehen, werden
**nicht** automatisch wiederholt. Erst nach dem Neustart von Mail wird im Gesendet-Ordner
nachgesehen (Betreff "Meisterbetrieb seit 1882"), dann entschieden. Eine
Kaltakquise-Mail zweimal zu schicken ist schlimmer, als sie gar nicht zu schicken.

## Was am Skript geändert wurde
`scripts/akquise/versenden.py`:
- Standardpause von 25 bis 55 Sekunden auf **180 bis 260 Sekunden** angehoben.
- Neue Grenze von **40 Mails pro Lauf**, damit kein Lauf allein in ein Tageslimit läuft.
- Zeitüberschreitungen landen in `unklar.txt` statt als Fehlschlag zu gelten.
- `schon_gesendet()` liest beide Protokolle, überspringt also auch unklare Fälle.
- Die Protokolle `gesendet.txt` und `unklar.txt` liegen bewusst im Repo: Wer wann
  angeschrieben wurde, entscheidet darüber, wann nachgefasst wird.

## Verify
- 59 Mails protokolliert mit Zeitstempel, Empfänger und Betreff.
- 1 Mail als unklar vermerkt, wird nicht automatisch wiederholt.
- 12 offen, Trockenlauf bestätigt: formal in Ordnung, keine doppelten Empfänger.
- Die drei aussortierten Betriebe (Faul und Bethäuser, Boller Bau, Esse-RS) sind
  nachweislich nicht im Versand, weder im Protokoll noch im Dateisatz.
- Testmail vorab an die eigene Adresse: angekommen, Umlaute heil, keine Ersatzzeichen,
  Link und Telefonnummer vorhanden, Absätze erhalten.

## Gelernt
**Eine Vorsichtsmaßnahme ist nur dann eine, wenn sie an der Grenze gemessen wurde.** Ich
hielt 25 bis 55 Sekunden für vorsichtig, ohne zu prüfen, welches Sendelimit das Postfach
tatsächlich hat. Vorsichtig heißt nicht "langsamer als naiv", sondern "unterhalb der
bekannten Grenze". Das Limit steht beim Provider und lässt sich nachlesen.

**Ein Timeout ist kein Fehlschlag.** Bei einem Sendevorgang ist die unbeantwortete
Anfrage der gefährlichste Fall: Beide Annahmen können falsch sein. Wer ihn als Fehler
behandelt und wiederholt, verschickt doppelt; wer ihn als Erfolg behandelt, verschickt
gar nicht. Richtig ist, ihn als dritten Zustand zu führen und von Hand zu klären.

**Der entscheidende Hinweis stand nicht im Log, sondern in der Socket-Tabelle.** Das
Systemprotokoll gab zur Drosselung nichts her. `lsof` auf Port 25 zeigte sie in einer
Zeile. Bei hängenden Netzwerkprogrammen lohnt der Blick auf die Verbindungen vor dem
Blick ins Log.

## Der zweite Lauf
Nach dem Neustart von Mail.app durch Yasin: **13 Mails mit 180 bis 260 Sekunden Pause,
alle durch, kein Fehler.** Das sind rund 0,27 Mails pro Minute gegenüber 1,5 im ersten
Lauf, also fünf- bis sechsmal langsamer. Die SMTP-Verbindung stand durchgehend auf
ESTABLISHED statt auf CLOSE_WAIT. Dauer für 13 Mails: knapp 50 Minuten.

## Belschner: die Vorsicht hat sich gelohnt
Nach dem Neustart war die Mail **weder im Gesendet-Ordner noch als Entwurf**. Der
Sendebefehl lief genau in die Drosselung, die Mail wurde nie abgeschickt. Hätte das
Skript die Zeitüberschreitung als Fehlschlag behandelt und stumpf wiederholt, wäre es
Zufall gewesen, ob daraus eine doppelte Mail wird. So ging sie regulär als erste des
zweiten Laufs raus.

## Zwanzig Entwürfe, die keine waren
Nach dem Neustart lagen 20 Akquise-Mails als Entwurf im Postfach, obwohl das Protokoll
sie als gesendet führte. Nachgeprüft: **Jede davon steht zusätzlich im Gesendet-Ordner.**
Mail.app hat beim erzwungenen Beenden Entwurfskopien angelegt. Die Empfänger haben ihre
Mail bekommen, die Entwürfe sind Artefakte und können weg.

## Abschlussprüfung je Empfänger
Für jede der 72 Mails wurde einzeln gezählt, wie oft sie mit ihrem Betreff an ihren
Empfänger im Gesendet-Ordner steht:

| | |
|---|---|
| genau einmal versendet | 71 |
| mehrfach abgelegt | 1 (Garten Lindner) |
| nicht versendet | 0 |
| nicht prüfbar | 0 |

Bei **Garten Lindner** stehen zwei Einträge, **beide mit dem Zeitstempel 14:42:08**. Ein
echter Zweitversand hätte 25 bis 55 Sekunden Abstand gehabt, das war ja die Pause. Es ist
dieselbe Sendung, vom IMAP-Abgleich doppelt abgelegt. Der Betrieb hat eine Mail bekommen.

**Korrektur vom 2026-12-22:** Hier stand zuerst „zugestellt“. Das war zu viel behauptet, denn der
Gesendet-Ordner belegt nur den Versand. Nachgeprüft in Posteingang und Spam-Ordner: Eine Mail (Nr. 27)
kam als unzustellbar zurück, bei den anderen 71 gibt es keinen Rückläufer. Gelernt: Zustellung erst
melden, wenn die Rückläufer geprüft sind.

## Offen
- Die 20 Entwurfs-Artefakte im Postfach aufräumen (nur nach Yasins Wort, es ist sein
  Postfach).
- Das tatsächliche Sendelimit des IONOS-Tarifs nachsehen, damit die Taktung beim nächsten
  Mal nicht wieder geschätzt werden muss.
- Antworten abwarten, bevor Prio B mit 359 Betrieben begonnen wird.
