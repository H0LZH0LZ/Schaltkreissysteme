# Schaltkreissysteme SIMATIC C1, C2 – Katalog ST 11 · 1981

Ziel: Den Siemens-Katalog ST 11 (1981) vollständig als zweisprachige Webseite (DE/EN) nachbauen.
Text und Tabellen als HTML, Schaltungen, Diagramme, Kennlinien und Maßbilder als neu gezeichnete SVGs.
Fotos bleiben Rasterbilder (zugeschnitten, als JPEG in `bilder/`). Original-Scans werden **nicht** veröffentlicht.

## Verbindliche Vorgaben
- Gestaltung und Technik: `docs/STIL.md` (Stil-Prompt). Akzentfarbe `#009999` (hell und dunkel), Schrift auf Akzentflächen (`--accfg`) weiß.
- Muster für Aufbau, CSS-Klassen, SVG-Klassen (`svg.sch`, `.ln`, `.bx`, `.blk`, `.gt`, `.ds`, `.dd`, `.bub`, `.sig`, `.hi`),
  Funktionsdiagramme (Daten in `TD`, Zeiten 0…100 aus dem Scan abgegriffen), Zoom-Ansicht und „Ausprobieren“:
  `kapitel-3.html` (Seiten 3/18–3/19). Neue Seiten sehen genauso aus und verwenden dieselben Bausteine.
  Wiederkehrende Zeichnungsteile als kleine JS-Generatoren mit Daten (wie die Schaltung 6EC1 230), nicht jedes Mal neu von Hand.
- Originaltext wörtlich übernehmen, Rechtschreibung von 1981 bleibt (daß, Erdschluß). Englisch ist eine Übersetzung.
- Negationen mit Überstrich (`<span class="ov">Q</span>`, im SVG Linie über dem Buchstaben). Nie weglassen.
- Bildnummern der Vorlage (z. B. 32139a) als Bildunterschrift übernehmen.
- „Ausprobieren“ (Schalter-Test) nur, wo es das Verhalten wirklich zeigt: Speicherglieder, Zähler, Zeitglieder, Schieberegister.
- Keine Links zu anderen Projekten von Christian Holz (z. B. Oscilloscope Clock, Mini CPU). Diese Seiten sind nur
  Stilvorbilder in `docs/STIL.md`. „Links & Dokumente“ enthält nur Themenbezogenes (Siemens-Quellen, dieses Repo).
- Unleserliche Stellen nicht raten: im Text `<span class="unklar">[?]</span>` und in `fortschritt.json` unter `offen` notieren.

## Dateien
- `index.html` – Übersicht: Einstieg, „Links & Dokumente“, „Zur Digitalisierung“, „Inhalt“ (Kacheln der Kapitel 1–9).
  Im Menü dieselbe Reihenfolge. Fertige oder begonnene Kapitel als Link-Kachel, die übrigen als `.tile.off` („Folgt“).
- `kapitel-N.html` – je Kapitel eine Seite. Menü: „← Übersicht“, dann die Produktgruppen (h2, z. B. „Speicherglieder“)
  mit den Katalogseiten als Unterpunkte (`.subnav`, Anker `#sKK-SS` / `#sKK-SS-en`). CSS/JS inline wie in `kapitel-3.html`.
  Das Inhaltsverzeichnis eines Kapitels (Tabelle „Inhalt“ im Katalog) kommt **nicht** in den Text, sondern nur in die
  Seitenleiste: Hauptpunkte = Einträge des Katalog-Inhalts, rechts die Seitenzahl als `<span class="pn">1/4</span>`
  (Muster: `kapitel-1.html`).
- `bilder/` – Fotos aus dem Katalog (JPEG, zugeschnitten).
- `quelle/` – Original-PDFs und `QUELLEN.md`. Nur zum Lesen, nicht verlinken außer über die Siemens-Quelle.
- `fortschritt.json` – Stand, nächster Abschnitt, offene Stellen.
- `.github/workflows/pages.yml` – veröffentlicht bei jedem Push auf `main` nur `*.html` und `bilder/` nach
  https://h0lzh0lz.github.io/Schaltkreissysteme/ (großes S). Alles, was die Seite braucht, muss dort liegen.

## Zwei Runden
**Runde 1 – Inhalt (alle Seiten):** Text, Überschriften, Bestellnummern und Tabellen vollständig als HTML (DE und EN).
Jede Grafik vorläufig als Bildausschnitt aus dem Scan: `<figure class="fig raster" data-todo="svg">` mit
`<img src="bilder/sKK-SS_n.png">` (eng zugeschnitten, 200 dpi, mit Pillow als 1-Bit-PNG gespeichert: `im.convert("1").save(p, optimize=True)`),
Bildnummer der Vorlage als Bildunterschrift. Zoom funktioniert auch für diese Bilder.
**Runde 2 – Grafiken:** Alle `data-todo="svg"`-Abbildungen kapitelweise als SVG nachzeichnen (Bausteine wie in
`kapitel-3.html`), danach das PNG löschen und `data-todo` entfernen. „Ausprobieren“ kommt in Runde 2 dazu.
Fotos bleiben in beiden Runden Rasterbilder (`bilder/`, JPEG), ohne `data-todo`.

## Ablauf je Lauf (geplante Aufgabe, werktags nachts)
Arbeitseinheit ist **ein ganzes Kapitel** (Runde 1) bzw. die Grafiken eines ganzen Kapitels (Runde 2).
1. `fortschritt.json` lesen, den ersten Eintrag in `plan` mit `"status"` ungleich `"fertig"` nehmen
   (bei `"begonnen"` ab `naechste_pdf_seite` weitermachen).
2. Je PDF-Seite: `pdftoppm -r 300 -gray -f N -l N quelle/ST11_Katalog_1981.pdf` rendern, Bereiche als Ausschnitte genau lesen.
   Nur die gerade bearbeitete Kapiteldatei lesen und ändern.
3. Inhalt im Stil von `kapitel-3.html` einbauen (DE und EN, Menü-Einträge).
4. Nach **jeder** PDF-Seite committen und pushen („Katalog: Seiten X–Y“), `fortschritt.json` mitführen
   (`fertig`, `naechste_pdf_seite`, Status `"begonnen"`). So geht nichts verloren, wenn ein Lauf abbricht;
   der nächste Lauf macht dort weiter.
5. Am Kapitelende: einmal headless rendern (Chrome/Playwright) hell und dunkel, keine Konsolenfehler; Stichproben
   der Werte gegen den Scan (Bestellnummern, Stiftnummern, Negationen, Zahlen, Einheiten).
6. Kachel in `index.html` aktualisieren, Eintrag in `plan` auf `"fertig"`, pushen.
7. Kurz melden: was fertig ist, was offen ist.
