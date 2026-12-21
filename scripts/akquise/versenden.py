#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verschickt die versandfertigen Akquise-Mails ueber Apple Mail vom Rechner aus.

Warum ueber Mail.app und nicht ueber eine Versand-API: Die Mails sind
Einzelansprachen aus dem eigenen Postfach. Eine API-Zustellung traegt die
Signatur eines Massenversands und landet entsprechend. Ausserdem ist
yg-media.de bei keinem Versanddienst eingerichtet.

Aufruf:
    python3 versenden.py --test              eine Testmail an sich selbst
    python3 versenden.py --trocken           zeigt nur, was gesendet wuerde
    python3 versenden.py --von 61 --bis 75   sendet diese Nummern
    python3 versenden.py --alle              sendet alles noch nicht Gesendete

Gesendete Mails werden in gesendet.txt protokolliert und nie zweimal
verschickt.
"""
import argparse, io, glob, os, random, re, subprocess, sys, tempfile, time
from datetime import datetime

HIER = os.path.dirname(os.path.abspath(__file__))
MAILS = os.path.join(HIER, "..", "..", "brain", "07-material", "mails-prio-a")
PROTOKOLL = os.path.join(HIER, "gesendet.txt")
KONTO = "YG MEDIA"
ABSENDER = "info@yg-media.de"


def lesen(pfad):
    """Zerlegt eine Mail-Datei in Empfaenger, Betreff und Text."""
    roh = io.open(pfad, encoding="utf-8").read()
    m = re.match(r"An:\s*(\S+)\s*\nBetreff:\s*(.+?)\s*\n\s*\n(.*)$", roh, re.S)
    if not m:
        raise ValueError("Kopfzeilen fehlen oder stehen anders: %s" % os.path.basename(pfad))
    an, betreff, text = m.group(1), m.group(2), m.group(3).strip()
    if "@" not in an or an.count("@") != 1:
        raise ValueError("Empfaenger unplausibel: %s in %s" % (an, os.path.basename(pfad)))
    if not text:
        raise ValueError("kein Text: %s" % os.path.basename(pfad))
    return an, betreff, text


def as_escape(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def senden(an, betreff, text, konto=KONTO, absender=ABSENDER):
    """Legt die Mail in Apple Mail an und schickt sie ueber das genannte Konto."""
    skript = u'''tell application "Mail"
	set neueMail to make new outgoing message with properties {{subject:"{betreff}", content:"{text}", visible:false}}
	tell neueMail
		make new to recipient at end of to recipients with properties {{address:"{an}"}}
		set sender to "{absender}"
	end tell
	send neueMail
	return "ok"
end tell'''.format(betreff=as_escape(betreff), text=as_escape(text),
                   an=as_escape(an), absender=as_escape(absender))
    fd, tmp = tempfile.mkstemp(suffix=".applescript")
    try:
        with io.open(fd, "w", encoding="utf-8") as f:
            f.write(skript)
        r = subprocess.run(["osascript", tmp], capture_output=True, text=True, timeout=120)
        if r.returncode != 0:
            raise RuntimeError((r.stderr or r.stdout).strip()[:300])
        return r.stdout.strip()
    finally:
        os.unlink(tmp)


def schon_gesendet():
    """Gesendete und unklare Faelle. Unklare werden nicht blind wiederholt."""
    namen = set()
    for datei in (PROTOKOLL, os.path.join(HIER, "unklar.txt")):
        if not os.path.exists(datei):
            continue
        for l in io.open(datei, encoding="utf-8"):
            if l.strip() and not l.startswith("#"):
                namen.add(l.split("\t")[0])
    return namen


def vermerken(datei, an, betreff):
    neu = not os.path.exists(PROTOKOLL)
    with io.open(PROTOKOLL, "a", encoding="utf-8") as f:
        if neu:
            f.write(u"# Gesendete Akquise-Mails. Datei\tZeitpunkt\tEmpfaenger\tBetreff\n")
        f.write(u"%s\t%s\t%s\t%s\n" % (datei, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), an, betreff))
        f.flush(); os.fsync(f.fileno())


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--test", action="store_true", help="Testmail an die eigene Adresse")
    p.add_argument("--trocken", action="store_true", help="nur anzeigen, nichts senden")
    p.add_argument("--alle", action="store_true", help="alles noch nicht Gesendete")
    p.add_argument("--von", type=int, default=0)
    p.add_argument("--bis", type=int, default=99)
    p.add_argument("--pause", type=int, nargs=2, default=(180, 260),
                   help="zufaellige Pause zwischen zwei Mails, in Sekunden")
    p.add_argument("--grenze", type=int, default=40,
                   help="hoechstens so viele Mails pro Lauf, gegen Provider-Drosselung")
    a = p.parse_args()

    dateien = sorted(glob.glob(os.path.join(MAILS, "[0-9][0-9]-*.txt")))
    if not dateien:
        print("keine Mails gefunden unter %s" % MAILS); return 1

    if a.test:
        an, betreff, text = lesen(dateien[0])
        probe = (u"Das ist eine Testmail an dich selbst, nicht an einen Kunden.\n"
                 u"Darunter steht die erste Mail genau so, wie sie rausgehen wuerde.\n"
                 u"Pruefe Umlaute, Zeilenumbrueche, Absender und den Link.\n"
                 u"Der echte Empfaenger waere gewesen: %s\n\n"
                 u"----------------------------------------------------------\n\n%s" % (an, text))
        print("Testmail an %s, Betreff: %s" % (ABSENDER, betreff))
        if a.trocken:
            print(probe[:400]); return 0
        senden(ABSENDER, u"TEST: " + betreff, probe)
        print("Testmail gesendet.")
        return 0

    fertig = schon_gesendet()
    todo = []
    for d in dateien:
        name = os.path.basename(d)
        nr = int(name[:2])
        if not (a.von <= nr <= a.bis):
            continue
        if name in fertig:
            continue
        todo.append(d)

    if len(todo) > a.grenze:
        print("%d Mails offen, dieser Lauf nimmt die ersten %d (Grenze gegen Drosselung)"
              % (len(todo), a.grenze))
        todo = todo[:a.grenze]
    print("%d Mails zu senden (%d bereits gesendet, werden uebersprungen)" % (len(todo), len(fertig)))
    # Erst alles einlesen und pruefen, dann senden. Ein Formatfehler soll
    # auffallen, bevor die erste Mail raus ist.
    geprueft = []
    for d in todo:
        try:
            geprueft.append((d,) + lesen(d))
        except ValueError as e:
            print("  ABBRUCH, Datei fehlerhaft: %s" % e); return 1
    adressen = [g[1] for g in geprueft]
    if len(set(adressen)) != len(adressen):
        print("  ABBRUCH: doppelte Empfaenger in der Auswahl"); return 1
    print("  alle %d Dateien formal in Ordnung, keine doppelten Empfaenger" % len(geprueft))

    if a.trocken:
        for d, an, betreff, text in geprueft:
            print("  %-34s -> %-34s %s" % (os.path.basename(d), an, betreff[:40]))
        return 0

    for i, (d, an, betreff, text) in enumerate(geprueft, 1):
        name = os.path.basename(d)
        try:
            senden(an, betreff, text)
        except Exception as e:
            unklar = "timed out" in str(e) or "-1712" in str(e)
            print("  FEHLER bei %s: %s" % (name, str(e)[:160]))
            if unklar:
                # Mail.app hat nicht geantwortet. Ob die Mail raus ist, weiss nur
                # der Gesendet-Ordner. Als unklar vermerken, damit kein zweiter
                # Lauf sie blind noch einmal verschickt.
                with io.open(os.path.join(HIER, "unklar.txt"), "a", encoding="utf-8") as f:
                    f.write(u"%s\t%s\t%s\tZeitueberschreitung, im Gesendet-Ordner pruefen\n"
                            % (name, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), an))
                print("  -> als unklar vermerkt in unklar.txt, bitte im Gesendet-Ordner pruefen")
                print("  Wahrscheinliche Ursache: der Mailserver hat gedrosselt.")
                print("  Mail.app einmal neu starten, dann diesen Aufruf wiederholen.")
            print("  Abbruch. %d von %d in diesem Lauf gesendet." % (i - 1, len(geprueft)))
            return 1
        vermerken(name, an, betreff)
        print("  %2d/%d  %-32s -> %s" % (i, len(geprueft), name, an), flush=True)
        if i < len(geprueft):
            time.sleep(random.randint(*a.pause))
    print("fertig: %d Mails gesendet" % len(geprueft))
    return 0


if __name__ == "__main__":
    sys.exit(main())
