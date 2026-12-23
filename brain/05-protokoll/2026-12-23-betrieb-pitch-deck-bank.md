# Pitch-Deck-Bank: Bank-Fassung des Pitch Decks Felgen Brillant

**Was:** Neue Seite `pitch-deck-bank.html` (www.yg-media.de/pitch-deck-bank). `felgen-brillant.html` (Investor-Fassung) bleibt unverändert.
**Wie:** Im Felgen-Brillant-Brain gebaut (`Pitch-Deck/bau/build_bank.py` auf Basis v8) und 1:1 übernommen. In `scripts/verify.py` als INTERNAL_PAGE eingetragen.
**Warum so:** Auftrag Yasin 23.12.2026: zweite Variante für die Bank, Investor und Anteile raus, nur Kredit, Investitionssumme bleibt. Eigene Datei, damit beide Links nebeneinander gelten. noindex, nicht in der Sitemap, wie bei der Investor-Fassung.
**Verify:** `python3 scripts/verify.py` grün. Im Browser geprüft: 23 Folien, am Handy kein Überlauf, Konsole ohne Fehler.
**Gelernt:** Neue eigenständige noindex-Seiten müssen in `INTERNAL_PAGES` stehen, sonst prüft verify.py sie nicht.

**Nachtrag 23.12.2026:** Folie 07 „Proof of Concept 2026“ mit Zahlen vom 23.12. (Google, Meta, Shop, Partnervideo) aktualisiert, Datei erneut übernommen, verify.py grün.

**Nachtrag 23.12.2026 (2):** Folie 07: Google-Umsatz auf 18 Verkäufe mit 30.386 € ergänzt (Zuordnung Yasin), Datei erneut übernommen, verify.py grün. Der Deploy davor scheiterte einmal an GitHub (Artefakt nicht gefunden), ein erneuter Lauf half.
