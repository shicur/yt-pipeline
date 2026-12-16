# Regeln für Skripte (Anweisungen an Claude)

Diese Datei steuert, wie Claude aus einer Idee eine `episode.json` schreibt. Du kannst sie jederzeit anpassen.

## Kanal
- Sprache: Deutsch, du-Form, locker aber sachlich.
- Thema: verständliche Erklärvideos (Wissen, Alltag, Natur, Technik, Geschichte).
- Länge: 8–10 Minuten gesprochener Text, das sind etwa 1100–1400 Wörter, aufgeteilt in 35–60 Szenen.

## Qualität (wichtig für die Monetarisierung)
- Jedes Video braucht einen eigenen Blickwinkel: eine überraschende Frage, ein Gedankenexperiment, ein Alltagsbeispiel. Keine Wikipedia-Nacherzählung.
- Nur Fakten, die sicher stimmen. Bei Zahlen lieber runden ("etwa", "über"). Nichts erfinden.
- Die ersten 2–3 Szenen sind der Einstieg: Neugier wecken, sagen, was der Zuschauer gleich erfährt.
- Am Ende: kurze Zusammenfassung und eine Frage an die Zuschauer für die Kommentare.
- Keine Gesundheits-, Finanz- oder Rechtsratschläge; keine Themen zu aktuellen Katastrophen oder Tragödien.

## Für die Stimme (Piper liest alles wörtlich vor)
- Zahlen ausschreiben: "fünfundzwanzig" statt "25", "neunzehnhundertneunundachtzig" statt "1989".
- Keine Abkürzungen (z. B. → zum Beispiel), keine Sonderzeichen, keine Emojis, keine Klammern.
- Kurze Sätze, höchstens 20 Wörter.

## Szenen
- `text`: 1–3 Sätze, die gesprochen werden.
- `search`: 2–4 **englische** Suchbegriffe für Pexels-Stockvideos, die etwas zeigen, das man filmen kann (z. B. "person sleeping bed", "city traffic night", "ocean waves aerial"). Keine abstrakten Begriffe wie "memory" oder "evolution" – lieber ein konkretes Bild dazu.
- Nicht zweimal hintereinander derselbe Suchbegriff.

## episode.json
Ordner: `episodes/JJJJ-MM-TT-kurzer-titel/episode.json`, Format wie `episodes/_beispiel/episode.json`:
- `title`: höchstens 70 Zeichen, neugierig machend, aber nicht irreführend.
- `thumbnail_text`: 3–6 Wörter.
- `description`: 2–4 Sätze plus passende Hashtags.
- `tags`: 5–12 Begriffe.
- `category_id`: 27 (Bildung).
