# 2026-12-21 · Vertrieb: Versand der 72 Mails, von IONOS gedrosselt

## Was
Die 72 versandfertigen Akquise-Mails gingen über Mail.app vom Rechner raus, aus dem Konto
YG MEDIA mit `info@yg-media.de`. **59 sind zugestellt, bei Nummer 63 brach es ab**, 12
stehen noch aus. Kein Datenverlust, keine Mail doppelt, Ursache geklärt.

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

## Offen
- Mail.app neu starten (macht Yasin, es ist sein Programm und kann Ungesehenes enthalten).
- Danach: Belschner im Gesendet-Ordner prüfen und `unklar.txt` auflösen.
- Die restlichen 12 Mails senden, sinnvollerweise am nächsten Morgen, wenn ein
  Tageslimit zurückgesetzt ist.
- Das tatsächliche Sendelimit des IONOS-Tarifs nachsehen, damit die Taktung nicht
  wieder geschätzt werden muss.
