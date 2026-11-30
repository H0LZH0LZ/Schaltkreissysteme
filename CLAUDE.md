# Schaltkreissysteme SIMATIC C1, C2 – Katalog ST 11 · 1981

Ziel: Den Siemens-Katalog ST 11 (1981) vollständig als zweisprachige Webseite (DE/EN) nachbauen.
Text und Tabellen als HTML, Schaltungen, Diagramme, Kennlinien und Maßbilder als neu gezeichnete SVGs.
Fotos bleiben Rasterbilder (zugeschnitten, als JPEG in `bilder/`).

## Verbindliche Vorgaben
- Gestaltung und Technik: `docs/STIL.md` (Stil-Prompt). Akzentfarbe `#009999` (hell und dunkel), Schrift auf Akzentflächen (`--accfg`) schwarz.
- Muster für Aufbau, CSS-Klassen, SVG-Klassen (`svg.sch`, `.ln`, `.bx`, `.blk`, `.gt`, `.ds`, `.dd`, `.bub`, `.sig`, `.hi`),
  Funktionsdiagramme (Daten in `TD`, Zeiten 0…100 aus dem Scan abgegriffen), Zoom-Ansicht und „Ausprobieren“:
  die fertige Pilotseite 3/18–3/19. Neue Seiten sehen genauso aus und verwenden dieselben Bausteine.
- Originaltext wörtlich übernehmen, Rechtschreibung von 1981 bleibt (daß, Erdschluß). Englisch ist eine Übersetzung.
- Negationen mit Überstrich (`<span class="ov">Q</span>`, im SVG Linie über dem Buchstaben). Nie weglassen.
- Keine Links zu anderen Projekten von Christian Holz (z. B. Oscilloscope Clock, Mini CPU). Diese Seiten sind nur
  Stilvorbilder in `docs/STIL.md`. „Links & Dokumente“ enthält nur Themenbezogenes (Siemens-Quellen, dieses Repo).
- Reihenfolge auf jeder Seite: Einstieg, „Links & Dokumente“, „Zur Digitalisierung“, dann die Katalogkapitel,
  am Ende „Original-Scan“. Im Menü dieselbe Reihenfolge.
- Bildnummern der Vorlage (z. B. 32139a) als Bildunterschrift übernehmen.
- Unleserliche Stellen nicht raten: im Text `<span class="unklar">[?]</span>` und in `fortschritt.json` unter `offen` notieren.

## Dateien
- `index.html` – Übersicht und (vorerst) Kapitel 3. Sobald ein zweites Kapitel dazukommt:
  je Kapitel eine Datei `kapitel-N.html`, `index.html` wird zur Übersicht mit Kacheln zu den Kapiteln.
  Gemeinsames CSS/JS bleibt inline (Stilvorgabe: eine Datei je Seite).
- `scans/` – verkleinerte Scans der bearbeiteten Doppelseiten (JPEG, ca. 150 dpi, Graustufen) für die Ansicht „Original-Scan“.
- `quelle/` – die Original-PDFs (Katalog und Betriebsanleitung).
- `fortschritt.json` – welche PDF-Seiten fertig sind und was als Nächstes kommt.

## Ablauf je Arbeitsrunde (geplante Aufgabe)
1. `fortschritt.json` lesen, die nächsten **2–3 Katalogseiten** (≈ 1–2 PDF-Seiten, meist A3-Doppelseiten) nehmen.
2. Seite mit `pdftoppm -r 300 -gray -f N -l N` rendern und jeden Bereich in Ausschnitten genau lesen.
3. Inhalt im Stil der Pilotseite einbauen (DE und EN, Menü-Einträge, Anker `#sKK-SS` / `#sKK-SS-en`).
4. Prüfen: Seite headless rendern (Chrome/Playwright), hell/dunkel, 390 px und 1400 px, keine Konsolenfehler.
   Jede Zeichnung gegen den Scan vergleichen: Stiftnummern, Belastungswerte, Negationen, Werte, Einheiten.
5. `fortschritt.json` aktualisieren, Commit „Katalog: Seiten X–Y“ und auf `main` pushen.
6. Kurz melden: welche Seiten fertig sind, was offen ist.

Nicht mehr als 3 Katalogseiten pro Runde, damit eine Runde wenig Nutzung verbraucht.
