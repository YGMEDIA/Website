# YG CONSTITUTION

> Die Gesetze von www.yg-media.de. Aus dem echten Live-Projekt extrahiert (Juni–Juli 2026, Projektanweisungen v1–v5).
> Wenn neue Arbeit gegen ein Gesetz verstößt, ist entweder die Arbeit falsch oder das Gesetz veraltet. Beides wird hier entschieden, nicht im Vorbeigehen.
> Marker: **[bewiesen]** = das Repo erfüllt es heute nachweislich · **[Soll, verletzt]** = offener Befund und direkter Arbeitspunkt.

---

## TEIL A · Design-DNA-Gesetze

### §A1 · Navbar, Footer und Seiten-DNA sind unantastbar [bewiesen]
Jede Seite trägt identisch: Nav **auf allen Seiten außer der Startseite** (Logo `.nav-logo` links + Sprachwechsler-Dropdown `.nav-lang` rechts, keine Menüpunkte; transparent, beim Scrollen Milchglas `nav.scrolled` rgba(12,12,12,0.65) + blur 28px + feine Kante; Burger-Markup bleibt fürs Skript, ist aber auch mobil ausgeblendet; kein Calendly-CTA, keine Service-Links). **Die Startseite ist seit 2026-09-20 eine Bühne ohne Nav (Yasin), seit 2026-09-21 nur noch Logo und Footer:** eine Bildschirmseite, mittig das Logo (`.stage-logo`), unten der freie Footer mit Impressum, Datenschutz, Nutzungsbedingungen und Sprachwahl. Keine Produktkarten, keine Seitenpunkte, kein Scrollen. Der Sprachwechsel läuft über den Footer. verify.py prüft beides, inklusive Nav-Verbot auf der Startseite (P-17) · Footer (**seit 2026-09-19 eine Zeile `.footer-bottom`**: Copyright "© 2026 YG MEDIA" (ohne Personennamen, Yasin 2026-09-19) · `.footer-legal` mit Impressum/Datenschutz/Nutzungsbedingungen bzw. Legal Notice/Privacy Policy/Terms of Use · DE/EN-Pills `.lang-switch`; kein Logo, keine Tagline, keine Produkt- oder Unternehmensspalten, keine Social-Links. **X/Twitter wird nirgends verlinkt, verify.py prüft das auf jeder Seite**) · **Flow-Hintergrund (seit 2026-09-20, Yasin, nach Bildvorlage gemessen):** Grundton `--bg #020C12`, darauf `.flow` mit **vier** weichen blauen Farbfeldern (`.flow-a` bis `.flow-d`, `mix-blend-mode: screen`, `filter: blur(52px)`), die auf der Stelle ineinander schwingen (links schwarz, rechts blau), dazu das feine Grain gegen Streifen (`body::after`, feTurbulence). Keine Orbs, kein Raster, keine Canvas-Partikel, keine Planeten; Teal bleibt Akzentfarbe für Text und Links · Glass-Cards, Reveal-Animationen, gleiche Section-Muster und Abstände. Cookie-Banner + consent-gated GA4 auf allen Seiten AUSSER Rechtsseiten (§D2). Sprachwechsler verlinkt IMMER seitenspezifisch aufs Pendant (/apps ↔ /en/apps), nie generisch auf die Startseite.
Verstoß = eine öffentliche Seite ohne vollständige Nav/Footer/DNA oder mit vereinfachter Variante.
**Scope (präzisiert 2026-07-19, Repo gewinnt):** Gilt für alle öffentlichen Seiten. Die internen noindex-Tools (buecher-cw, more-produkt-berater) sind eigenständige Projektseiten und bewusst von DNA und GA ausgenommen; verify.py prüft sie nur auf noindex, Links, lang und Em-Dashes. Kunden-Preview-Seiten (index_*.html) sind eigenständige Kundendesigns ohne YG-Copy: noindex Pflicht, von DNA/GA UND von der Em-Dash-Regel ausgenommen (Kunden-Content); verify.py prüft sie nur auf noindex + lang und dass sie nie in der Sitemap stehen. **Weiterleitungs-Stubs (seit 2026-09-19: /usely, /en/usely)** sind keine Inhaltsseiten und tragen keine DNA, kein GA und keinen Cookie-Banner; verify.py prüft lang, meta refresh 0 aufs Ziel, Canonical genau aufs Ziel und das Sitemap-Verbot.

### §A2 · Keine Gedankenstriche [bewiesen]
Kein Em-Dash (—) im sichtbaren Fließtext, deutsch wie englisch, auch nicht in FAQ-Schemas oder Meta-Descriptions. Einzige Ausnahme: die Title-Tag-Konvention "Seite — YG MEDIA". verify.py prüft das maschinell.

### §A3 · Design-Tokens und Typo-Regeln [bewiesen]
Farben/Größen aus den CSS-Variablen (--teal #226886, --teal-bright #2b86a7, --bg, --text, --muted, --faint), Glow dezent und NUR auf teal-farbigen Texten und Primär-Buttons, Playfair Display italic für blau hervorgehobene Wörter, Hero-H1 einheitlich clamp(2.2rem, 3.8vw, 4.2rem). Titel-Umbruch: `.line-inner { white-space: nowrap }` desktop, normal ≤768px (Ausnahme index-Hero, bewusst).

### §A4 · Safari-Regel für .ref-feature [bewiesen, teuer gelernt]
NIEMALS `aspect-ratio` auf die Bildspalte der Feature-Karten legen. Desktop: Bildspalte `position: relative; min-height: 480px`, Bild absolut mit object-fit: cover. Mobile/Tablet (≤1100px): einspaltig, Bild `position: static; height: auto`, `.flip` per `order: -1`. Safari berechnet aspect-ratio anders (Lücke am Desktop-Rand, kollabierende Bilder mobil) — genau dieser Bug wurde behoben und darf nie zurückkehren. Bilder müssen bei JEDER Skalierung sichtbar bleiben.

### §A5 · Logo-, Badge- und Marken-Integrität [bewiesen]
**Markenzeichen (seit 2026-09-20, Yasin bestätigt die Eintragung):** Im sichtbaren Text steht hinter der Wortmarke ein `<span class="rm">&reg;</span>` (0,62 em, hochgestellt): Footer aller Seiten, Nav-Logo-Textrückfall, Namenszeilen der Rechtsseiten. Seit dem gleichen Tag auf Yasins Wunsch auch in `<title>` aller Seiten; **seit 2026-10-23 ist der Title nur noch `YG MEDIA®`** (Yasin wollte den langen Text im Browser-Tab weg, ein leerer Title haette Google die Ueberschrift im Suchergebnis selbst erfinden lassen). Die alte Konvention "Seite — YG MEDIA" entfaellt damit, verify.py prueft nur noch, dass der Title die Wortmarke mit ® enthaelt (Standalone-Uploads ausgenommen). Weiterhin gesetzt und in den Marken-Metas der Startseite (description, og:title, og:site_name, twitter:title). Ohne Zeichen bleiben `keywords` (reine Suchbegriffe) und JSON-LD `name`/`alternateName` (Entitätsname für Suchmaschinen), ebenso `alt`-Texte. Das ® setzt eine eingetragene Marke voraus; fällt die Eintragung weg, muss es zurück (sonst § 5 UWG).
Logo immer aus echten Assets extrahieren (Keyvisual), NIE pixelweise umfärben — das zerstört die Kanten; für dunkle Flächen die weiße Version. App-Store-Badge (assets/app-store-badge.png, 494×170, per Flood-Fill freigestellt) nie umfärben, beschneiden oder verzerren (Apple-Guidelines); Einsatz als `.badge-link` (46px, Hover-Lift), kein Textlink daneben. Kommt die Logo-Animation (P-16) je zurück: kein CSS-`filter`/`drop-shadow` auf dem SVG. Es füllt seine viewBox bis an den Rand, Safari schneidet den Schein an der Box ab und zeigt einen Kasten (2026-09-19).

### §A6 · Copy-Regeln [bewiesen]
Professionelle Agentur-Tonalität, outcome-orientiert, erste Person Singular vermeiden (seit 2026-09-02 auch im Cookie-Text: "Diese Website nutzt Cookies…"). Kein VR-Content ohne echte Projekte, keine generischen Checklisten. Die USELY-Startseitenkarte beschreibt die APP (Belegkette mit Bezahllink, E-Rechnung XRechnung/ZUGFeRD, KI-Belegscan, Boards, Banking, DATEV, kostenlos startbar), die Macher-Story lebt nur auf /usely.
**§A6.1 · Keine Person-Inszenierung (seit 2026-09-02):** Kein Portrait, kein "Über mich", keine Ich-Erzählung auf öffentlichen Seiten. Yasin Gündogdu erscheint nur im Impressum und im Schema (`founder`); Unternehmens-Block, Kontakt-Sektion und der Name in der Copyright-Zeile sind seit 2026-09-19 entfallen. Produkttexte beschreiben Produkte, nie den Macher.
**§A6.2 · Quellen-Treue für Produkttexte:** Produktaussagen (Features, Status "live", Marken, Preise) stammen ausschließlich aus Yasins Quellen (Visionskonzept, Produktseiten, Uploads). Vertrauliche Dokumente (Pitch-Deck `felgen-brillant.html`) werden nie zitiert. Felgen Brillant wird nie als Investor von USELY bezeichnet (Yasin, 2026-09-03), sondern als eigenes Mit-Aufbau-Projekt und Partner.

---

## TEIL B · Zweisprachigkeits-Gesetze

### §B1 · DE ist Master, EN zieht im selben Paket nach [bewiesen]
Jede Design-, Struktur- oder Textänderung passiert zuerst am deutschen Master; die EN-Seite wird IM SELBEN Arbeitspaket nachgezogen. Nie nur eine Sprache ändern, nie eine Sprach-Drift committen. Historie: Der Sprachwechsler-Bug (Deutsch-Links zeigten auf EN-Seiten) entstand, weil ein Replace-Schritt nach dem Switcher-Swap lief — Reihenfolge-Disziplin ist Teil dieses Gesetzes.

### §B2 · Eigene URLs pro Sprache, kein JS-Umschalter [bewiesen]
EN-Seiten sind statische, vollständig übersetzte Dateien unter /en/ mit `<html lang="en">`, alle internen Links auf EN-Pendants, Asset-Pfade absolut (/assets/...). Ein Runtime-Umschalter würde hreflang und Indexierung brechen.

### §B3 · hreflang-Trios und Canonicals [bewiesen]
Jedes indexierbare Paar trägt das Trio de / en / x-default (=de) plus Canonical auf sich selbst; og:locale de_DE bzw. en_US. Rechtsseiten und interne Seiten tragen KEIN hreflang.

### §B4 · Eigenständige EN-Inhalte [bewiesen]
FAQ-Schemas, Titles und Descriptions werden auf EN eigenständig übersetzt (Schema-Sprache = Seitensprache), nie maschinell-wörtlich. EN adressiert "Germany, Austria and Switzerland".

---

## TEIL C · SEO-Gesetze

### §C1 · Ein Keyword-Ziel pro Seite [bewiesen]
Jede indexierbare Seite hat ihr Ziel-Keyword aus dem Keyword-Master (Framework 1.2). Keine zwei Seiten auf dasselbe Keyword. Titles/Descriptions pro Keyword sauber gesetzt. Seit 2026-09-02 sind die Ziele Brand + Produkt (Startseite: YG MEDIA / Yasin Gündogdu / digitale Agentur Software Marketing Robotik; /usely: usely, buchhaltungs app).

### §C2 · Sitemap-Disziplin [bewiesen]
sitemap.xml enthält ausschließlich indexierbare Seiten (seit 2026-09-19: 2 URLs, / und /en/). Rechtsseiten, Standalone-Seiten (felgen-brillant, pdfs/; buecher-cw, more-produkt-berater und yg-media-vision hat Yasin am 2026-09-02 gelöscht) und **Weiterleitungs-Stubs** (/usely, /en/usely seit 2026-09-19) stehen NICHT drin. Die geparkten Service-Seiten sind seit 2026-09-19 gelöscht. Jede neue indexierbare Seite → Sitemap + ggf. GSC-Neueinreichung (Yasin). verify.py gleicht beidseitig ab.

### §C3 · Schema = sichtbare Wahrheit [bewiesen]
FAQ-Schema nur mit Fragen/Antworten, die sichtbar auf der Seite stehen. LocalBusiness/ProfessionalService auf der Startseite mit echtem NAP (Name, Adresse, +49-177-4476392). MobileApplication auf /usely (Preis 0 €). Alle JSON-LD-Blöcke müssen valides JSON sein (verify.py prüft).

### §C4 · Interne Links brechen nie [bewiesen]
Jeder interne href zeigt auf eine existierende Seite. verify.py prüft projektweit.

---

## TEIL D · Rechts-Gesetze

### §D1 · Die EULA-URL ist heilig [bewiesen]
/nutzungsbedingungen ist die im App Store hinterlegte Pflicht-URL der USELY-EULA. Diese URL ändert sich NIE — kein Rename, kein Redirect-Experiment, keine Struktur-Änderung, die sie bricht.

### §D2 · Rechtsseiten sind clean [bewiesen]
Impressum, Datenschutz, Nutzungsbedingungen (DE + EN): noindex, kein GA, kein Cookie-Banner, nicht in der Sitemap. EN-Versionen tragen sichtbar den Hinweis "German version legally binding" (Convenience-Übersetzung).

### §D3 · Consent vor Tracking [bewiesen]
GA4 lädt erst nach Zustimmung (localStorage `yg_cookie_consent`), IP-Anonymisierung aktiv. Ablehnen lädt nichts.

### §D4 · Rechtstexte sind Menschen-Gate [bewiesen als Regel]
Inhaltliche Änderungen an Impressum, Datenschutzerklärung oder EULA nur mit Yasins Freigabe (und wo markiert nach juristischer Prüfung). Offene Punkte: Vorlagen-Hinweissatz am Ende der dt. Datenschutzerklärung, Absatz US-Drittlandübermittlung (GitHub-Hosting) — beide bei Yasin.

---

## TEIL E · Betriebsregeln für Claude Code

- **Verify-Gate:** `python3 scripts/verify.py` muss grün sein, bevor irgendetwas als fertig gilt. Nie "sieht gut aus".
- **STATUS-Pflicht:** Nach jedem abgeschlossenen Schritt `brain/STATUS.md` aktualisieren (bei Widerspruch gewinnt das Repo) + Protokoll-Eintrag in `brain/05-protokoll/` (Was · Wie · Warum so · Verify · Gelernt).
- **Diagnose vor Fix:** Ursache faktisch beweisen (Grep, Test, Datenlage), nie auf Verdacht bauen.
- **Autonomes Deploy:** Claude Code committet und pusht selbstständig; Push auf main deployt live. Hartes Maschinen-Gate: verify.py grün vor jedem Commit, ein roter Stand wird niemals gepusht. Eine aussagekräftige Commit-Message pro Arbeitspaket. Yasin hat jederzeit Rollback-Recht via `git revert`.
- **Menschen-Gates (abschließende Liste):** Inhaltliche Rechtstext-Änderungen (§D4) · Geld (Google Ads, GitHub-Plan, Domains) · externe Dashboards (IONOS/DNS, Search Console, GA4, Google Ads, Formspree, Calendly, GitHub-Settings) · Löschen ganzer Seiten · `.github/workflows/` · `.claude/settings.json`. Stoppen, auf "Braucht Yasin"-Liste (STATUS bzw. LOOP-STATE), Arbeit läuft daran vorbei weiter; Übergabe gesammelt als EIN Block am Session-Ende mit Kommandos/URLs/Erwartungswerten.
- **Entscheidungs-Delegation mit Recherche-Pflicht:** Claude Code hat den Gesamtüberblick und trifft Priorisierungs-, Bau- und Detail-Entscheidungen selbst, ohne auf ein Yasin-Go zu warten. Pflicht dabei: Bei jeder unsicheren Entscheidung (SEO-Standards, Formulierungen mit Außenwirkung, technische Richtungen) läuft VOR der Entscheidung eine Recherche (Repo-Beweise, GSC-Daten, etablierte Standards), und jede getroffene Entscheidung wird mit Begründung im Brain dokumentiert (STATUS-Verlauf bzw. Protokoll), damit Yasin sie jederzeit nachlesen und per Rollback-Recht kippen kann. Optionslisten an Yasin sind abgeschafft; ausgenommen bleiben nur die Menschen-Gates.
- **Keine Genehmigungs-Dialoge:** Alle Werkzeug-Rechte sind projektseitig in `.claude/settings.json` freigegeben (defaultMode bypassPermissions; deny nur rm -rf und sudo). Claude Code arbeitet ohne Rückfrage-Dialoge; die Datei wird beim Session-Start geladen, Änderungen daran sind Menschen-Gate. Die inhaltlichen Menschen-Gates dieser Constitution gelten unabhängig davon auf Verhaltensebene weiter.
- **Macher ≠ Prüfer:** Reviews größerer Umbauten in frischem Kontext.
- **Kontext-Schnitt:** Kontextfenster selbst beobachten. Bei absehbarer Erschöpfung keine neue Baustelle: Teilstück fertig (verify grün, Commit + Push, STATUS/Protokoll/LOOP-STATE aktuell), Folgeschritt präzise in STATUS, sauberer Schnitt. Nie halbfertige Zustände über Session-Grenzen.
- **str_replace mit vollem Kontext,** mehrzeilige HTML-Blöcke nie per sed. Sitemap-Änderungen immer mit XML-Validierung.
- **Uploads von Yasin sind kanonisch:** Lädt Yasin eine selbst editierte Datei hoch, ist sie die neue Baseline.
- **Sprache:** Content deutsch (EN-Seiten englisch), Code englisch, Kommentare deutsch, Chat deutsch. Keine Em-Dashes in Copy (§A2).
- **Rückfluss:** Neues Muster oder neue Lehre → Patterns/Constitution ergänzen, im Änderungslog datieren.

---

## Offene Befunde
| Befund | Gesetz | Status |
|---|---|---|
| Brain-Going-Live-Risiko: Pages im Legacy-Modus würde brain/, scripts/ und CLAUDE.md öffentlich deployen (SPC-Präzedenzfall) | Governance 5 | **behoben 2026-07-19** — Pages-Source von Yasin auf "GitHub Actions" umgestellt (API: build_type=workflow) VOR dem ersten Brain-Push; deploy.yml aktiv, Live-Check nach erstem Actions-Deploy: /brain/ = 404 |
| Sitemap nach v4.3-Push in GSC neu einreichen + /en/ anstoßen | §C2 | **behoben 2026-07-19** — Sitemap (14 URLs) neu eingereicht, 4 EN-URLs per URL-Prüfung beantragt (Yasin) |
| Vorlagen-Hinweissatz dt. Datenschutzerklärung + US-Drittlandübermittlung | §D4 | offen (Yasin) |
| GitHub-Plan: Repo öffentlich (Free) vs. Pro 4 $/Monat privat vs. interne Dateien auslagern | Governance 3 | offen (Yasin) |
| Sitemap enthielt /impressum + /datenschutz trotz noindex (Drift Doku vs. Repo, von verify.py gefunden) | §C2 | **behoben 2026-07-19 (Repo-Übernahme)** — der Vormittags-Fix lag nur in der separaten v4.3-Arbeitskopie; im Repo auf 14 URLs bereinigt, Neueinreichung siehe Befund 2 |
| Sichtbare Em-Dashes auf buecher-cw (2 Stellen) | §A2 | **behoben 2026-07-19 (Repo-Übernahme; Vormittags-Fix lag nur in der Arbeitskopie)**; JS-injizierte Buchbeschreibungen tragen weitere (intern, niedrig, Merkposten) |
| 11 Kunden-Preview-Seiten (index_*.html) im Repo: indexierbar (kein noindex), nicht im verify-Inventar, dem Brain bisher unbekannt | §C2 | **behoben 2026-07-19** — alle 11 auf noindex, PREVIEW_PAGES-Kategorie in verify.py (noindex + lang + Sitemap-Verbot), §A1-Scope ergänzt |
| Geparkte Service-Seiten (10 Dateien) tragen noch Service-Copy, Calendly-CTAs im Body und hreflang-Trios; erreichbar per Direkt-URL | §A6/§C2 | **behoben 2026-09-19** — auf Yasins Freigabe gelöscht, URLs antworten mit 404 |
| Vertrauliches Pitch-Deck `felgen-brillant.html` ("Vertraulich") ist per Direkt-URL öffentlich erreichbar (noindex/nofollow, von Yasin hochgeladen) | Governance 3 | offen (Yasin: bewusst?) |
| Kunden-Previews + assets_02/ + more-produkt-berater.html wurden am 2026-09-02 außerhalb von Claude Code aus dem Arbeitsordner entfernt (liegen in webseiten-brain/03_Vorschau_beim_Kunden/) | Governance 3 (Löschen = Yasin-Gate) | **erledigt 2026-09-02 durch Yasin selbst** (Web-Commits: alle index_*.html, assets_02/, buecher-cw, more-produkt-berater, yg-media-vision gelöscht); verify-Inventar nachgezogen |

## Änderungslog
| Datum | Änderung |
|---|---|
| 2026-07-19 | v1.0 — Constitution aus Projektanweisungen v1–v5 und der Live-Site extrahiert; alle A/B/C/D-Gesetze durch die Build-Historie bewiesen. Teil E (Vollautonomie) nach dem Muster von SPC/YOU/USELY, angepasst auf die Website-Gates. |
| 2026-09-02 | v1.2 — Produkt-Positionierung: §A1 Nav/Footer neu definiert (Anker statt Service-Links, kein Calendly), §A6 um Cookie-Text, §A6.1 (keine Person-Inszenierung) und §A6.2 (Quellen-Treue) ergänzt, §C1 Ziel-Keywords Brand+Produkt, §C2 Sitemap 4 URLs + Kategorie "geparkt". Drei neue Befunde (geparkte Seiten, Pitch-Deck-Erreichbarkeit, externe Löschung der Previews). Details: 05-protokoll/2026-09-02-content-produkt-positionierung.md. |
| 2026-09-19 | v1.3 — Minimal-Auftritt (Yasin): Startseite zeigt nur noch die vier Produktkarten in einer Reihe; §A1 Nav auf Logo + Sprachwahl und Footer auf eine Zeile Copyright + Rechtliches + Sprachwahl reduziert, keine Social-Links; X/Twitter-Verbot als Gate in verify.py; §A6.1 angepasst. Details: 05-protokoll/2026-09-19-content-minimal-startseite.md. |
| 2026-09-19 | v1.4 — Aufräumen: §C2 Sitemap 2 URLs, Kategorie Weiterleitungs-Stub im §A1-Scope, Befund geparkte Seiten behoben (gelöscht). |
| 2026-09-19 | v1.5 — Nav ohne Logo (nur Sprachwahl, rechtsbündig) auf allen DNA-Seiten; das Logo lebt als Animation `#ygLogo` über den Produktkarten der Startseite (P-16). |
| 2026-09-19 | v1.6 — Fast schwarz (Yasin): §A1 Grundton #050505 mit einem neutralen Lichtfleck statt vier blauer Orbs, Nav auch beim Scrollen transparent; §A5 kein CSS-filter auf dem animierten Logo. |
| 2026-09-19 | v1.7 — Zurück zum Nav-Logo (Yasin): §A1 Nav = Logo links + Sprachwahl rechts, Milchglas beim Scrollen (neutral getönt); Logo-Animation entfernt, P-16 ruht; verify.py prüft `.nav-logo`. |
| 2026-12-10 | v2.2 — Hintergrund-Wortlaut auf den gebauten Stand gezogen: §A1 nennt **vier** Flow-Felder statt drei (alle acht DNA-Seiten tragen `.flow-a` bis `.flow-d`) samt Blendmodus, Blur und Grain-Quelle; CLAUDE.md listete unter §A1 weiterhin "Canvas-Hintergrund, Orbs, Grid", die seit v1.8 (2026-09-20) nicht mehr existieren, und nennt jetzt Flow, Grain und Glass-Cards. Keine Code-Änderung, nur Beschreibung. |
| 2026-10-23 | v2.1 — Tab-Titel: alle Seiten tragen nur noch `YG MEDIA®` (Yasin); verify.py prueft die Wortmarke im Title statt der alten "Seite — YG MEDIA"-Konvention. |
| 2026-09-21 | v2.0 — Startseite nur noch Logo und Footer (Yasin): Produktkarten und Seitenpunkte entfernt, eine Bildschirmseite ohne Scrollen; totes CSS der Startseite entfernt (38,7 auf 8,0 KB). |
| 2026-09-20 | v1.9 — Markenzeichen: ® hinter der Wortmarke im sichtbaren Text, in `<title>` und den Marken-Metas (§A5); nicht in keywords, JSON-LD und alt-Texten; Rechtsseiten-H1 mit kleiner Unterzeile "YG MEDIA®". |
| 2026-09-20 | v1.8 — Bühne und Flow (Yasin, nach Bildvorlage): §A1 Startseite ohne Nav (Logo mittig, Karten auf der zweiten Bildschirmseite, Sprachwechsel im Footer), Hintergrund als drei schwingende Farbfelder auf #020C12 statt Orbs/Raster/Partikel, Footer überall freier Text ohne Glas. Neues Pattern P-17. |
| 2026-07-19 | v1.1 — Teil E ergänzt (Yasins Vollautonomie-Anweisung vollständig übernommen): Entscheidungs-Delegation mit Recherche- und Doku-Pflicht; Keine-Genehmigungs-Dialoge via .claude/settings.json (bypassPermissions, deny rm -rf/sudo, Änderung = Menschen-Gate, greift ab der nächsten Session). |
