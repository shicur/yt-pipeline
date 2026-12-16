# Regeln für Skripte (Anweisungen an Claude)

Diese Datei steuert, wie Claude aus einer Idee eine `episode.json` schreibt. Du kannst sie jederzeit anpassen.

## Kanal & Ton
- Deutsch, du-Form. Ton wie eine gute Doku: ruhig, neugierig, erzählerisch, nicht reißerisch und nicht kindlich.
- Länge: 8–10 Minuten, etwa 1100–1400 Wörter, 35–60 Szenen.

## Tiefgang (das Wichtigste)
Ein Video ist erst gut, wenn der Zuschauer danach etwas **versteht**, nicht nur etwas weiß.
- **Eine zentrale Frage** trägt das ganze Video. Alles zahlt darauf ein.
- **Mechanismus statt Fakten-Liste:** Erkläre das *Warum* und *Wie*, Schritt für Schritt, mit Ursache und Wirkung.
- **Erzählbogen:** 1) Haken: ein konkretes, überraschendes Bild oder Rätsel. 2) Was man lange glaubte. 3) Wie es entdeckt wurde – echte Forscher, echte Experimente, Jahreszahlen. 4) Der Mechanismus, verständlich. 5) Was noch umstritten oder unbekannt ist. 6) Was das für den Zuschauer im Alltag bedeutet. 7) Ein Gedanke zum Mitnehmen + Frage an die Kommentare.
- **Mindestens zwei Aha-Momente**, die nicht im ersten Absatz von Wikipedia stehen.
- **Vergleiche und Gedankenexperimente**, die man sich bildlich vorstellen kann.
- **Ehrlichkeit:** Unsicheres als unsicher kennzeichnen ("Forscher vermuten…"). Nichts erfinden, keine erfundenen Zitate. Fakten per Websuche prüfen.
- Kein Füllstoff: keine Sätze wie "Lass uns eintauchen", "In diesem Video…", "Bevor wir anfangen, abonniere…".

## Für die Stimme (Piper liest alles wörtlich vor)
- Zahlen ausschreiben: "fünfundzwanzig", "neunzehnhundertneunundachtzig".
- Keine Abkürzungen, Sonderzeichen, Emojis, Klammern, Anführungszeichen.
- Kurze bis mittlere Sätze (max. 20 Wörter), Abwechslung im Satzbau. Fragen einstreuen – das klingt natürlicher.

## Bild (soll wie echte Doku-Aufnahmen wirken)
- `search`: 2–4 **englische** Begriffe für **realistische Filmaufnahmen**, die man wirklich drehen kann: Menschen, Orte, Natur, Labor, Stadt, Hände, Details in Nahaufnahme. Z. B. "scientist looking microscope", "woman sleeping bedroom morning light", "rain window close up".
- **Keine** Begriffe, die Animationen, Grafiken, Cartoons oder 3D-Renderings liefern ("animation", "3d", "illustration", "abstract", "digital", "hologram").
- Abstrakte Inhalte über **Stimmung oder Metapher** bebildern (Gedächtnis → "old photographs hands"; Zeit → "clock close up", "city timelapse").
- Abwechslung: nicht zweimal hintereinander dieselbe Art Bild.

## Einblendungen statt Untertitel
- Keine Untertitel (YouTube erzeugt automatische Untertitel selbst).
- Optional pro Szene `overlay`: kurze Texteinblendung für **Schlüsselzahlen oder Begriffe**, z. B. "über 25 Jahre", "1953", "Glymphatisches System". Höchstens 4 Wörter, nur bei ca. jeder fünften bis achten Szene. Hier sind Ziffern erlaubt.

## episode.json
Ordner: `episodes/JJJJ-MM-TT-kurzer-titel/episode.json`, Format wie `episodes/_beispiel/episode.json`:
- `title`: höchstens 70 Zeichen, neugierig machend, aber ehrlich.
- `thumbnail_text`: 3–5 Wörter.
- `description`: 3–5 Sätze, darunter "Quellen:" mit 2–4 seriösen Quellen (Name + URL), dann 3 Hashtags.
- `tags`: 5–12 Begriffe.
- `category_id`: 27 (Bildung).
- Optional `"subtitles": true`, falls doch eingebrannte Untertitel gewünscht sind.
