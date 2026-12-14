# Schaltkreissysteme SIMATIC C1, C2 – Katalog ST 11 · 1981

Ziel: Den Siemens-Katalog ST 11 (1981) vollständig als Webseite nachbauen – **nur Deutsch** (keine englische Fassung,
keine `data-l="en"`-Elemente, keine Sprachauswahl) und **Seite für Seite im Layout des Originals** (A4-Blätter).
Text und Tabellen als HTML, Schaltungen, Diagramme, Kennlinien und Maßbilder als neu gezeichnete SVGs.
Fotos bleiben Rasterbilder (zugeschnitten, als WebP in `bilder/`, nur das Titelfoto als JPEG). Original-Scans werden **nicht** veröffentlicht.

**Stand: vollständig** (187 von 187 Katalogseiten, Deckblatt und Kapitel 1–9). Die nächtliche geplante Aufgabe ist beendet und gelöscht;
Änderungen erfolgen nur noch auf Anfrage. Der Ablauf unten gilt sinngemäß für Korrekturen.

## Verbindliche Vorgaben
- Gestaltung und Technik: `docs/STIL.md` (Stil-Prompt). Akzentfarbe `#009999` (hell und dunkel), Schrift auf Akzentflächen (`--accfg`) weiß.
- Muster für Aufbau, CSS-Klassen, SVG-Klassen (`svg.sch`, `.ln`, `.bx`, `.blk`, `.gt`, `.ds`, `.dd`, `.bub`, `.sig`, `.hi`),
  Funktionsdiagramme (Daten in `TD`, Zeiten 0…100 aus dem Scan abgegriffen), Zoom-Ansicht:
  Kapitel 3 in `index.html` (Seiten 3/18–3/19). Neue Inhalte sehen genauso aus und verwenden dieselben Bausteine.
  Wiederkehrende Zeichnungsteile als kleine JS-Generatoren mit Daten (wie die Schaltung 6EC1 230), nicht jedes Mal neu von Hand.
- Originaltext wörtlich übernehmen, aber in **heutiger Rechtschreibung** (dass, Erdschluss, Kurzschluss, muss, lässt, Prozess).
- Netzspannung heutig angeben: überall (Text, Tabellen, Überschriften, Grafiken) **230 V** statt 220 V (z. B. „230 V~“, „230-V-Signale“).
  Bestellnummern wie 6EC2 220-0B bleiben unverändert.
- „SIMATIC&nbsp;C1“ usw. mit geschütztem Leerzeichen (`&nbsp;`), damit der Name nie umbricht (auch in Tabellen) – nur im HTML-Text, nicht in `<title>` oder JS-Zeichenketten. Seitentitel (Tab): „Schaltkreissysteme SIMATIC“. Keine Versionsnummer (Katalog vollständig, es folgen keine weiteren Versionen).
- Negationen mit Überstrich (`<span class="ov">Q</span>`, im SVG Linie über dem Buchstaben). Nie weglassen.
- Bildnummern der Vorlage (z. B. 32139a) als Bildunterschrift übernehmen.
- Kein „Ausprobieren“ (keine Schalter-Tests oder Simulationen) – nirgends erstellen.
- Keine Links zu anderen Projekten von Christian Holz (z. B. Oscilloscope Clock, Mini CPU). Diese Seiten sind nur
  Stilvorbilder in `docs/STIL.md`. „Links & Dokumente“ enthält nur Themenbezogenes: Siemens-Katalog ST 11 (ID 43713687), Betriebsanleitung C1, C2 bei Siemens (ID 43713943), dieses Repo.
- Externe Links öffnen in einem neuen Tab: `target="_blank" rel="noopener"`.
- Unleserliche Stellen nicht raten: im Text `<span class="unklar">[?]</span>` und in `fortschritt.json` unter `offen` notieren.

## Dateien
- `index.html` – **die ganze Webseite auf einer Seite** (wie die Stilvorbilder in `docs/STIL.md`), keine eigenen Kapitelseiten.
  Abschnitte (`.grp`, aufklappbar, h2) in dieser Reihenfolge: „Projekt“ (`#start` mit dem Projektblatt), „Ergänzungen“ (`#ergaenzungen`, nicht im Katalog), „Deckblatt“ (`#vorspann`: Blätter Umschlag, U2 mit Katalogübersicht,
  Titelblatt mit anklickbarem Register 1–9, Seite 2), dann die Kapitel „1 Systembeschreibung“ … „9 …“
  (`#kap1` … `#kap9`).
  Im Kapitel: Einträge des Katalog-Inhalts bzw. Produktgruppen als `h3.mod` (Anker `#kapN-M`), darunter `h4.sub`, dann `h5`.
  Datenblätter (Kap. 3–5) als `h3.mod` wie 3/18 (Anker `#sKKSS`).
- **Seitenansicht (Pflicht):** Die `<section>` eines Kapitels hat die Klasse `card doc sheets`. Jede Katalogseite ist ein
  eigenes Blatt in Katalog-Reihenfolge:
  ```html
  <article class="sheet" id="p2-7" data-page="2/7">
  <div class="sh-head"><div class="sh-kap">Projektierungshinweise</div><div class="sh-tit">Thema 1<br>Thema 2</div></div>
  <div class="sh-body">[<div class="sh-toc">… nur auf der ersten Seite eines Kapitels: Tabelle „Inhalt“ …</div>]
    <div class="sh-cols"> … Fließtext-Seite, zwei Spalten wie im Katalog … </div>   <!-- oder -->
    <div class="sh-full"> … Datenblatt-Seite (Raster unten) … </div>
  </div>
  <div class="sh-foot"><span class="sh-pn">2/8</span><span class="sh-src">Siemens ST 11 · 1981</span></div>
  </article>
  ```
  Kopfzeile wie im Original: links Kapitel bzw. bei Datenblättern „Produktgruppe, Bauform“ (z. B. „Zeitglieder, Blöcke,
  Großblöcke“), rechts die Themen bzw. „SIMATIC&nbsp;C1: 6EC1 110“ (eine Zeile je Bestellnummer). Fußzeile: Seitenzahl
  bei geraden Seiten links, bei ungeraden rechts. Inhalt einer Seite = genau das, was im Katalog auf dieser Seite steht
  (Absätze, die im Druck umbrechen, ganz auf die Seite, auf der sie beginnen). Fließtextseiten `sh-cols`, Datenblattseiten
  `sh-full`; reine Bildseiten wie „Betriebsarten“ (3/7) dürfen `sh-cols` sein.
  **Spaltenumbruch:** Absätze werden nie über den Spaltenumbruch geteilt (CSS hält sie zusammen; passt ein Absatz nicht mehr,
  beginnt er ganz in der nächsten Spalte), eine Überschrift steht nie allein am Spaltenende.
  Spaltenaufteilung wie im Original: beginnt im Katalog ein Abschnitt oben in der rechten Spalte, bekommt seine Überschrift
  die Klasse `colbr` (Spaltenumbruch); Überschriften, die im Original über beide Spalten laufen, die Klasse `span`.
  Kleine Zeichnungen im Maßstab der übrigen anzeigen: `figure.fig` mit `data-scale="0.9"` (Faktor auf die viewBox-Breite),
  mehrere kleine nebeneinander in `div.figrow.fsmall`.
  **A4 ist fest** (960 × 1358 px), die **Schrift ist auf allen Blättern gleich groß** (CSS `.sheet …`, nicht ändern).
  Passt eine Seite nicht, verkleinert das Skript `fitSheets()` automatisch nur die Abbildungen (die größten zuerst).
  Funktionsdiagramme (erkannt an „Funktionsdiagramm“ in `aria-label` oder Bildunterschrift) haben dabei Vorrang (Faktor 1,35),
  andere wichtige Bilder bekommen `data-prio` an der `figure`. Signalzeiten und Funktionsdiagramm stehen wie im Original
  nebeneinander (`drow rb`); Bilder, die im Original in einer Spalte stehen, kommen in die Spalte (z. B. Anwendungsbeispiel
  links unter den Signalzeiten), nicht als eigene Zeile darunter – sonst bleibt Platz leer und alle Bilder werden kleiner.
  Prüfen: nach dem Rendern muss jedes Blatt `data-over="0"` haben; Bilder unter ca. 30 % (`data-fig`) deuten auf zu viel
  Inhalt für die Seite hin → Seitenzuordnung prüfen. Tabellen mit vier oder mehr Spalten laufen automatisch über beide Spalten.
  Auf dem Handy (unter 700 px) stehen die Spalten untereinander, die Blätter wachsen mit.
- **Zoom statt Ansichten** (kein Auswahlfeld): eine Skala, gespeichert in `localStorage['schaltkreissysteme.zlevel']`. Stufe 0 = Lesegröße
  (Blätter in Inhaltsbreite, höchstens 100 %, nicht weiter vergrößerbar), 1 = eine ganze Seite im Bild, n = n Seiten nebeneinander als Raster
  (`html.pv`, wie Miniaturen im PDF-Programm). Steuerung: Leiste unten rechts (−/+), Strg/⌘+Mausrad, zwei Finger
  (Browser-Zoom ist im Viewport abgeschaltet). Klick auf ein verkleinertes Blatt → Stufe 0 an dieser Seite. Ein- und Ausklappen der Abschnitte und „Alle einklappen“ funktionieren auch im Raster.
  `html.a4` (A4 fest) gilt im Raster immer, sonst ab 700 px Breite. Neue Blätter brauchen nichts Zusätzliches.
  Skaliert wird per `transform: scale()` in einem Rahmen `.shw`, den das Skript um jedes Blatt legt (kein CSS-`zoom`,
  das in Safari anders wirkt). Menü-Links springen aus dem Raster immer in die Lesegröße. Vor dem Push zusätzlich mit
  Playwright-WebKit (Safari) prüfen.
- **Projektblatt** (`#start` → `article.sheet.plain.proj#projekt`) ist das erste Blatt: Titelfoto mit Titel und Kurzbeschreibung,
  „Links & Dokumente“ (`#links`), „Bedienung“, „Zur Digitalisierung“ (`#about`: Vorlage und Vorgehen; kein Fortschrittsbalken, kein Abschnitt Schreibweisen) – einspaltig untereinander. Keine separaten Abschnitte dafür.
  Kein Druckknopf in der Kopfzeile, sondern je Abschnitt mit Blättern (Ergänzungen, Deckblatt, Kapitel 1–9) ein Druckknopf `.prbtn` in der
  Überschrift (wie im Logikatlas, links neben dem Pfeil): druckt nur dieses Kapitel (`html.printone`, `.grp.prsel`).
  Über den Browser (Strg/⌘+P) erscheinen alle Blätter, je eine Seite (`@page` 960 × 1358 px).
  Blätter ohne Kopf-/Fußzeile (Projektblatt, Umschlag, Titelblatt): `article.sheet.plain`.
  Ergänzungen, die nicht im Katalog stehen, im eigenen Abschnitt „Ergänzungen“ zwischen Projekt und Deckblatt (Blätter `#e1` … `#e3`, Anker `#erg-1` … `#erg-3`, Quellen in `quelle/QUELLEN.md`): `article.sheet.extra`
  mit Hinweis „Ergänzung En“ auf dem Blatt, eigene Bildnummern „Bild E1“ … „Bild E3“ (Nummer der Buchvorlage nur im Hinweis). Alle sind Querformat-Inhalte: Klasse `dreh`
  mit innerem `<div class="drin">` (Kopf, Körper, Fuß) – auf dem A4-Blatt um 90° gedreht (1358 × 960 px, wie im Buch), auf dem Handy ungedreht.
- **Datenblatt-Raster (Pflicht für jedes Datenblatt, wie im Original-Katalog):** nach Überschrift, „SIMATIC C1 …“ und
  Bestell-Nummern folgt
  ```html
  <div class="dbl">
    <div class="dsch"><h4>Schaltung der Baugruppe</h4> … .figrow mit Schaltung + Stromversorgung … </div>
    <div class="drow r3">            <!-- drei Spalten wie im Katalog -->
      <div><h4>Kurzbeschreibung</h4> … Stromaufnahme, ggf. <h4>Technische Daten</h4> … </div>
      <div><h4>Ein- und Ausgänge</h4> … </div>
      <div><h4>Wirkungsweise</h4> … </div>
    </div>
    <div class="warn dwide"> … Zu beachten (falls vorhanden) … </div>
    <div class="drow rb">            <!-- nur wenn vorhanden -->
      <div><h4>Signalzeiten</h4> … </div>
      <div><h4>Funktionsdiagramm</h4> … </div>
    </div>
  </div>
  ```
  Varianten: Wirkungsweise sehr lang (über ca. 1400 Zeichen) oder Ein-/Ausgänge und Wirkungsweise in einer Tabelle →
  `drow r2` (links Kurzbeschreibung [+ Ein-/Ausgänge], rechts Wirkungsweise). Signalzeiten-Tabelle mit mehreren
  Spalten oder vielen Zeilen → `drow` ohne Zusatz (Signalzeiten und Funktionsdiagramm untereinander).
  Fehlt ein Teil, entfällt seine Spalte. Weiterführende Abschnitte des Datenblatts (`h4.sub`, z. B. „Einstellen der Laufzeit“)
  stehen nach dem Raster im normalen Textfluss. Die Spaltenzahl richtet das CSS nach der Breite des Inhalts
  (Container-Abfrage): ab 820 px drei Spalten, ab 600 px zwei (Wirkungsweise darunter), sonst untereinander.
- **Seitenmenü** in derselben Reihenfolge: Projekt, Links & Dokumente, Zur Digitalisierung, Ergänzungen (mit Unterpunkten), Deckblatt, dann je Kapitel
  ein Hauptpunkt („Systembeschreibung“, **ohne Kapitelnummer** – die steht nur in der Überschrift) mit Unterpunkten (`.subnav`) = Einträge des Katalog-Inhalts. Bei Datenblatt-Kapiteln
  darunter je Datenblatt ein Punkt `<a class="subnav sub2" href="#s309"><span>Zeitglied 10 ms … 250 s</span></a>`
  (Einzahl, **ohne Anzahl der Glieder** je Baustein – also „ODER-Glied mit 3 Eingängen“ statt „3 ODER-Glieder mit je 3 Eingängen“;
  nur wenn sich Datenblätter allein durch die Anzahl unterscheiden, in Klammern „(2-fach)“).
  **Im Menü keine Seitenzahlen und keine Bestellnummern** (Übersichtlichkeit); die stehen auf den Blättern selbst.
  Das Inhaltsverzeichnis eines Kapitels steht zusätzlich auf dessen erster Seite (`.sh-toc`), wie im Katalog; jede Zeile
  verlinkt (Titel und Seitenzahl) auf den Anker `#kapN-M`.
- `bilder/` – nur Produktfotos aus dem Katalog (WebP, zugeschnitten und freigestellt; Titelfoto `titel.jpg`).
- `quelle/` – Original-PDFs und `QUELLEN.md`. Nur zum Lesen, nicht verlinken außer über die Siemens-Quelle.
  Kapitel 4: zum Gegenprüfen von Anschlüssen und Bestellnummern zusätzlich `quelle/Schaltplaene_Register_4_Eingabeglieder_C1.pdf`
  und `..._Register_5_Ausgabeglieder_C1.pdf` (Stromlaufpläne, kein Katalog-Inhalt, nicht nachbauen, nicht verlinken).
- `fortschritt.json` – Stand, nächster Abschnitt, offene Stellen.
- `.github/workflows/pages.yml` – veröffentlicht bei jedem Push auf `main` nur `*.html` und `bilder/` nach
  https://h0lzh0lz.github.io/Schaltkreissysteme/ (großes S). Alles, was die Seite braucht, muss dort liegen.

## Grafiken
Alle Abbildungen, die **keine Produktfotos** sind (Schaltungen, Schaltzeichen, Matrizen, Funktionsdiagramme, Kennlinien,
Maßbilder, Tabellenskizzen), werden **gleich beim Einbau der Seite selbst als SVG gezeichnet** – keine Bildausschnitte
aus dem Scan, keine PNGs. Bausteine und Klassen wie in Kapitel 1–3 (`svg.sch`, `.gt` für Glieder, `.ln`, `.ds`, `.dot`,
`.bub`, `.sig`/`.hi` für Signale, `.grid`, `.m` für Bildnummern), Texte nur Deutsch,
Bildnummer der Vorlage als Bildunterschrift (mehrere nebeneinanderstehende Bilder: „Bilder 32979, 32978, 32977“).
Wiederkehrendes (Glied mit Eingängen, Matrix, Diode, Funktionsdiagramm) als kleine Generatoren mit Daten.
Vor dem Commit headless rendern und jede Grafik gegen den Scan prüfen (Verbindungen, Punkte, Negationen, Beschriftung).
Lesbarkeit: Leitungen laufen nie durch Glieder/Kästen und nie über Beschriftungen oder Nummern. Wo es eng wird,
Kästen etwas schmaler zeichnen oder Leitungen in die Lücken verlegen; Beschriftungen frei stellen (notfalls mit
Hintergrund in `--card`). Negationskreise (`.bub`) und Diodendreiecke sind **nicht gefüllt** (durchsichtig); Leitungen enden an ihrer
Kontur und laufen nicht hindurch. Hohe, schmale Grafiken neben Text als `figure.fig.figfloat` (rechts freistehend, Text läuft
weiter, danach `<div class="clr"></div>`), damit keine Lücken im Text entstehen.
Außerhalb der Blätter gilt: Größe und Anordnung regelt das Skript automatisch: Zeichnungen werden höchstens 1,35 × so breit wie ihre
viewBox angezeigt (Schrift bleibt lesbar, nichts wird aufgeblasen); folgt auf ein Bild mindestens ein längerer Absatz,
steht es rechts neben genau diesem Text, sofern es schmal genug ist (höchstens 58 % der Breite; Bild + nachfolgende
Absätze werden zu `.pair` zusammengefasst). Breitere Bilder stehen mittig in natürlicher Größe – so haben alle Zeichnungen
denselben Maßstab. Direkt aufeinanderfolgende Bilder stehen nebeneinander (`.figset`), wie im Katalog.
Deshalb: jedes Bild direkt **vor** den Text setzen, der es erklärt, und die viewBox eng um die Zeichnung legen.
Tabellen brechen auf schmalen Bildschirmen um; sehr breite Tabellen scrollen seitlich mit Schattenhinweis.
**Tabellen:** keine `<br>`-Stapel in Zellen, deren Werte zu Beschriftungen in der Nachbarspalte gehören – stattdessen je
Angabe eine eigene Zeile (`<tr class="cont">` für alle Unterzeilen außer der letzten, gemeinsame Zellen mit `rowspan`).
Kurze Zahlenwerte als `td.num` (brechen nicht um), längere Werte oder Texte in Zahlenspalten als `td.num.numw`.
**Hinweiskästen** („Zu beachten“, `.warn`) im Datenblatt nicht in eine Spalte, sondern direkt nach der `drow`-Zeile
über die ganze Breite: `<div class="warn dwide">`. Bild + Tabelle nebeneinander (`.figrow` mit `.tw`) stapelt das CSS
automatisch, wenn die Tabelle zu wenig Platz hätte.
**Produktfotos** bleiben Rasterbilder, zugeschnitten und **freigestellt** (weißer Hintergrund durchsichtig):
erst den Rasterdruck des 1-Bit-Scans glätten und doppelt auflösen (`python3 tools/entrastern.py seite.png x y b h roh.png --ki EDSR_x4.pb` – KI-Hochrechnung, Modell und Voraussetzungen im Skriptkopf; ohne `--ki` einfache Glättung), Ausschnitt aus dem nativen Seitenbild von `pdfimages -png`), dann `python3 tools/freistellen.py roh.png ziel.png`; im `<img>` `width`/`height` = halbe Pixelgröße (scharf auf Retina), danach als WebP mit Alpha speichern (`bilder/sKK-SS_n.webp`, Qualität 82).
Die Einträge „Grafiken Kapitel N“ in `plan` werden zusammen mit dem Kapitel auf `"fertig"` gesetzt.

## Ablauf je Kapitel (so wurde digitalisiert; gilt sinngemäß für Korrekturen)
Arbeitseinheit ist **ein ganzes Kapitel** (Text, Tabellen und Grafiken).
1. `fortschritt.json` lesen, den ersten Eintrag in `plan` mit `"status"` ungleich `"fertig"` nehmen
   (bei `"begonnen"` ab `naechste_pdf_seite` weitermachen).
2. Je PDF-Seite: `pdftoppm -r 300 -gray -f N -l N quelle/ST11_Katalog_1981.pdf` rendern, Bereiche als Ausschnitte genau lesen.
   **Kapitel 2:** zusätzlich den schärferen Scan `quelle/Katalog_K2_Projektierungshinweise.pdf` lesen (PDF-Seite n = Katalogseite 2/n,
   `pdfimages -png -f n -l n`), vor allem für kleine Beschriftungen und Bildnummern.
   In `index.html` nur den Abschnitt des gerade bearbeiteten Kapitels (`#kapN`) und seine Menü-Einträge lesen und ändern.
3. Je Katalogseite ein `article.sheet` anlegen (Kopf-/Fußzeile, `sh-cols` oder `sh-full`), Inhalt nur auf Deutsch im Stil
   von Kapitel 3 einbauen, Menü-Einträge ergänzen (ohne Seitenzahl/Bestellnummer), Inhaltsverzeichnis auf der ersten Kapitelseite mit Seitenzahlen, Grafiken als SVG.
   **Layout gegen das Original prüfen (Pflicht, je Katalogseite):** `python3 tools/layoutpruefung.py pN-M quelle/<PDF> <PDF-Seite> [links|rechts]`
   (ST11-PDF: meist A3-Doppelseiten, gerade Katalogseite links, ungerade rechts)
   meldet Überlauf, zu kleine Bilder, geteilte Absätze und Überschriften am Spaltenende und legt in `/tmp/vergleich_pN-M.png`
   Webseite und Originalseite nebeneinander. Das Bild ansehen und angleichen: Abschnitt beginnt im Original oben rechts →
   `colbr`; Überschrift über beide Spalten → `span`; kleine Zeichnungen im Original nebeneinander → `figrow.fsmall` mit
   `data-scale`; Bildgrößen im Verhältnis wie im Original. Ohne Argumente prüft das Skript alle Blätter (Ausgabe „Layout ok“).
4. Nach **jeder** PDF-Seite committen und pushen („Katalog: Seiten X–Y“), `fortschritt.json` mitführen
   (`fertig`, `naechste_pdf_seite`, Status `"begonnen"`). So geht nichts verloren, wenn ein Lauf abbricht;
   der nächste Lauf macht dort weiter.
5. Am Kapitelende: einmal headless rendern (Chrome/Playwright, 1400 px und 412 px) hell und dunkel, keine Konsolenfehler,
   alle Blätter `data-over="0"`, `tools/layoutpruefung.py` ohne Meldungen; Stichproben
   der Werte gegen den Scan (Bestellnummern, Stiftnummern, Negationen, Zahlen, Einheiten).
6. Kurzbeschreibung im Projektblatt (welche Kapitel fertig sind) bei Bedarf aktualisieren, Eintrag in `plan` auf `"fertig"`, pushen.
7. Kurz melden: was fertig ist, was offen ist.
