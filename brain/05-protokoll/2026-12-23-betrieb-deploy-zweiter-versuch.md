# 2026-12-23 · Betrieb · Deploy wiederholt sich bei Fehlschlag einmal selbst

**Was:** `.github/workflows/deploy.yml`: Scheitert `deploy-pages`, wartet der Lauf 30 Sekunden und versucht es ein zweites Mal. Erst wenn auch das scheitert, wird der Lauf rot. Freigabe Yasin im Chat ("Ja, einbauen").
**Warum so:** Heute scheiterten zwei Deploys (2108d1d, 21a488e) mit "Found 0 artifact(s)", obwohl der Upload im selben Job gruen war. Gleiche Wettlaufsituation wie am 17.12., diesmal nach dem Aufraeumen. Der erneute Lauf half beide Male. Rechte und Ausschluesse (brain/, scripts/) unveraendert.
**Verify:** verify.py gruen. Der Lauf dieses Commits prueft die neue Datei, Ergebnis siehe Actions. Der Fehlerfall selbst laesst sich nicht gezielt ausloesen.
**Gelernt:** Ein gescheiterter Deploy laesst still die alte Fassung online. Nach jedem Push die Live-Datei mit der lokalen vergleichen. `gh run rerun` funktionierte heute zweimal, entgegen der Regel vom 10.12.
**Rueckweg:** diesen Commit zuruecknehmen.
