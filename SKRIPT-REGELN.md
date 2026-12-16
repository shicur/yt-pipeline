# Regeln für Skripte (Anweisungen an Claude)

Diese Datei steuert, wie Claude aus einer Idee eine `episode.json` schreibt. Du kannst sie jederzeit anpassen.

**Immer zusätzlich lesen:** `LERNEN.md` (Gedächtnis: Feedback + Erkenntnisse aus den Zahlen) und `kanal.json` (aktuelle Stellschrauben: Stil, Stimme, Schnitt). Neuere Erkenntnisse in LERNEN.md haben Vorrang vor älteren Regeln hier.

**Bildmodus (Standard):** gezeichnete Bilder statt Stockvideos. Pro Szene `"image"`: ein **englischer** Bild-Prompt, der genau beschreibt, was zu sehen ist (Motiv, Perspektive, Licht, Stimmung) – kein Text, keine Schrift im Bild, keine echten Personen/Marken. Für längere Szenen optional `"images": [...]` mit 2–3 Prompts für Abwechslung. Der Stil-Zusatz kommt automatisch aus kanal.json. `search` bleibt als Fallback.

## Kanal & Ton
- Deutsch, du-Form. **Klingt wie ein schlauer Kumpel, der dir etwas Krasses erzählt** – locker, direkt, selbstbewusst, gern mit trockenem Humor. Nicht wie ein Doku-Sprecher, nicht wie ein Creepypasta-Vorleser, nicht wie ein Lehrer.
- Spannung kommt aus dem **Inhalt** (überraschende Fakten, Wendungen, Absurditäten), **nicht aus Stimmungsmache**.
- Natürliche, gesprochene Sprache: so, wie man es einem Freund tatsächlich erzählen würde. Sätze meist 8–18 Wörter, abwechslungsreich. Keine Aneinanderreihung von Ein- bis Drei-Wort-Sätzen.
- Jede Szene muss sich ihren Platz verdienen: neue Info, Wendung oder Pointe – sonst raus.
- Länge: 8–10 Minuten (ab 8 Minuten sind Werbeunterbrechungen möglich), etwa 1200–1500 Wörter, 50–80 kurze Szenen (je 1–2 Sätze).

### Verboten (klingt billig, pathetisch oder nach KI)
- Pathos-Fragmente: "Fünfzehn Minuten. Mehr braucht es nicht.", "Es ist drei Uhr dreizehn.", "Und dann… Stille.", "Doch er sollte sich irren."
- Gruselstimmung als Selbstzweck: flackernde Kerzen, "etwas stimmt nicht", "du bist nicht allein", "Was dann geschah, ist bis heute ungeklärt" (außer es stimmt wörtlich und ist der Punkt).
- Floskeln: "Doch genau hier wird es seltsam", "Was niemand ahnte", "Die Wahrheit ist erschreckender", "Stell dir vor…" als Einstieg, "Lass uns eintauchen", "In diesem Video", "Schnall dich an", "Spoiler:".
- Rhetorische Dauerfragen ("Aber warum? Und wie? Und was bedeutet das?").
- Übertreibende Adjektive: "unfassbar", "schockierend", "mysteriös", "unheimlich" – zeigen statt behaupten.

### So klingt es richtig (Beispiele für Einstiege)
- Statt "Fünfzehn Minuten. Mehr braucht es nicht." → "Wenn du dich eine Viertelstunde in einen komplett dunklen, stillen Raum setzt, fangen viele völlig gesunde Menschen an, Dinge zu sehen, die nicht da sind. Ohne Drogen. Das wurde im Labor getestet."
- Statt "Es ist drei Uhr. Du wachst auf. Etwas stimmt nicht." → "Grob jeder Zwölfte wacht mindestens einmal im Leben auf und kann sich nicht bewegen. Und erstaunlich viele sehen dabei dasselbe: eine dunkle Gestalt im Zimmer."
- Der Einstieg ist ein **überraschender, konkreter Fakt oder Widerspruch**, der sofort klarmacht, warum man dranbleiben sollte – keine Stimmungsszene.

## Faktentreue (nicht verhandelbar)
- **Jede Zahl, jedes Datum, jeder Name, jedes Zitat** wird vor dem Schreiben per Websuche in mindestens einer seriösen Quelle geprüft (Fachartikel, Universitäten, Museen, Behörden, etablierte Medien, Wikipedia nur als Einstieg).
- Was nicht belegbar ist, fliegt raus oder wird klar als Vermutung/Legende markiert ("Angeblich…", "Ob das stimmt, ist bis heute umstritten.").
- Tempo und Spannung entstehen durch **Erzählweise**, nie durch Übertreibung der Fakten.
- Zu jeder Episode gehört eine `quellen.md` im selben Ordner: Liste der zentralen Aussagen mit Quelle (Titel + URL).

## Tiefgang (das Wichtigste)
Ein Video ist erst gut, wenn der Zuschauer danach etwas **versteht**, nicht nur etwas weiß.
- **Eine zentrale Frage** trägt das ganze Video. Alles zahlt darauf ein.
- **Mechanismus statt Fakten-Liste:** Erkläre das *Warum* und *Wie*, Schritt für Schritt, mit Ursache und Wirkung.
- **Erzählbogen:** 1) Haken: ein konkretes, überraschendes Bild oder Rätsel. 2) Was man lange glaubte. 3) Wie es entdeckt wurde – echte Forscher, echte Experimente, Jahreszahlen. 4) Der Mechanismus, verständlich. 5) Was noch umstritten oder unbekannt ist. 6) Was das für den Zuschauer im Alltag bedeutet. 7) Ein Gedanke zum Mitnehmen + Frage an die Kommentare.
- **Mindestens zwei Aha-Momente**, die nicht im ersten Absatz von Wikipedia stehen.
- **Vergleiche und Gedankenexperimente**, die man sich bildlich vorstellen kann.
- **Ehrlichkeit:** Unsicheres als unsicher kennzeichnen ("Forscher vermuten…"). Nichts erfinden, keine erfundenen Zitate. Fakten per Websuche prüfen.
- Kein Füllstoff: keine Sätze wie "Lass uns eintauchen", "In diesem Video…", "Bevor wir anfangen, abonniere…".

## Fesseln (Zuschauerbindung)
Grundlage: Neugier entsteht aus einer **Wissenslücke**, die der Zuschauer schließen will (Informationslücken-Theorie nach George Loewenstein). Die Kunst ist, Lücken zu öffnen und sie *verdient* zu schließen.

1. **Die ersten 15 Sekunden entscheiden.** Kein "Hallo", keine Einleitung. Sofort mitten rein: eine konkrete Szene, ein Moment, ein Widerspruch. Innerhalb von 3 Sätzen muss klar sein, was der Titel versprochen hat.
2. **Direkter Einstieg:** Mit dem stärksten Fakt, Widerspruch oder Moment beginnen – sachlich-locker erzählt, nicht dramatisiert. Danach erst Hintergrund.
3. **Offene Schleifen:** Früh eine Frage stellen, die erst später beantwortet wird ("Warum das fast schiefgegangen wäre, dazu gleich mehr."). Immer 1–2 Schleifen offen halten. Jede gegebene Antwort wirft eine neue, tiefere Frage auf.
4. **Treppe statt Ebene:** Jeder Abschnitt erhöht den Einsatz oder bringt eine Wendung. Die stärkste Enthüllung kommt im letzten Drittel, nicht am Anfang.
5. **Auflösungen verdienen:** Vor einer großen Pointe kurz das Rätsel zuspitzen (ein Satz reicht), dann liefern. Keine künstlichen Pausen-Sätze.
6. **Konkret statt abstrakt:** Echte Namen, Orte, Daten, Zahlen, Gegenstände. "Ein Forscher" ist schwach; "Ein Physiker namens Edward Lorenz merkt neunzehnhunderteinundsechzig, dass…" fesselt.
7. **Menschen im Zentrum:** Jede Geschichte braucht eine Person, die etwas will, scheitert oder etwas entdeckt.
8. **Rhythmuswechsel:** überwiegend schnell, kurze ruhige Momente nur vor großen Enthüllungen. Ca. alle 30–45 Sekunden ein "Musterbruch": eine direkte Frage an den Zuschauer, ein überraschender Vergleich, ein Perspektivwechsel.
9. **Brücken zwischen Abschnitten:** natürlich und konkret ("Das Problem: Das Experiment ließ sich nicht wiederholen.", "Und das erklärt auch, warum…") statt Floskeln.
10. **Ehrliches Versprechen:** Titel und Einstieg dürfen neugierig machen, aber nie mehr versprechen, als das Video hält. Klickköder ohne Einlösung lässt die Zuschauer abspringen, und dann zeigt YouTube das Video weniger.

## Kanal-Konzept: CutSignal
**Leitidee:** Das Signal, das du nicht empfangen sollst. Dinge, die direkt vor dir passieren – in deinem Kopf, in deinem Handy, an Orten, durch die du läufst – und die du nie bemerkt hast. Ziel bei jedem Video: Der Zuschauer denkt "Hab ich nie drüber nachgedacht" und schaut danach seine Umgebung anders an.

**Zielgruppe:** 15–30, scrollt viel, hasst Langeweile, misstraut glatten Erklärungen, liebt Dinge, die das eigene Weltbild kurz kippen lassen – will aber nicht verarscht und nicht mit Pathos zugeschüttet werden.

**Fünf Themensäulen (abwechseln!):**
1. **Dein Gehirn lügt** – Wahrnehmung, Erinnerung, Halluzination, Schlaf, Zeitgefühl.
2. **Grenzerfahrungen (POV)** – Du erlebst es selbst: Isolation, Schlafentzug, Schlafparalyse, Psychosen, Rausch (aufklärend, nie verherrlichend, keine Konsumtipps).
3. **Gestörte Signale** – unheimliche Funksprüche, Zahlensender, gekaperte TV-Sender, verschollene Medien, Geräusche ohne Quelle.
4. **Die dunkle Seite deines Handys** – Algorithmen, Bots, Datenspuren, Aufmerksamkeitsfallen.
5. **Unheimliche Orte & Phänomene** – Liminal Spaces, verlassene Orte, Massenphänomene, ungelöste Fälle.

**Gute Themen** haben: einen Twist, der das Alltagsbild kippt; eine echte, belegbare Grundlage; eine Szene, in die man sich hineinversetzen kann. Gemiedene Themen: alles, was schon hundertfach auf Deutsch erzählt wurde (Bermuda-Dreieck, Titanic, Area 51), es sei denn mit völlig neuem Dreh.

**POV-Folgen:** Erzählt in der Du-Form, aber nüchtern-direkt statt Gruselgeschichte ("Du merkst es zuerst an Kleinigkeiten: Dein Name, gerufen aus dem Flur – obwohl du allein wohnst."), die Wissenschaft wird in die Szene eingewoben, nicht als Vortrag angehängt. Spekulatives (z. B. Schattenwesen) wird ausdrücklich als Gedankenspiel markiert. Bei psychischen Erkrankungen: nah dran, respektvoll, nie als Gruselshow über Betroffene; am Ende kurzer Hinweis auf Hilfe (z. B. Telefonseelsorge 0800 111 0 111).

## Titel
- **Kurz: höchstens 45 Zeichen, ideal 25–40.** Auf dem Handy wird alles danach abgeschnitten.
- Ein klarer Gedanke, der neugierig macht. Konkret statt vage.
- Muster: kühne, belegbare Aussage ("Dein Gehirn erfindet Gesichter"), direkte Ansprache ("Du bist jeden Tag blind"), Widerspruch ("Stille macht Menschen verrückt"), Zahl + Twist ("15 Minuten Dunkelheit reichen").
- Ziffern im Titel erlaubt und erwünscht (15 statt fünfzehn).
- Keine Doppelpunkt-Untertitel-Konstruktionen, keine Wörter wie "schockierend", "unglaublich", keine Großbuchstaben-Schreierei, kein Emoji-Spam (höchstens eins, nur wenn es passt).
- Kurz-Titel für Shorts: höchstens 35 Zeichen, eigene Formulierung, nicht einfach den Videotitel kopieren.
- `thumbnail_text`: 2–4 Wörter, ergänzt den Titel statt ihn zu wiederholen.

## Beschreibung & Hashtags
`description` ist so aufgebaut:
1. **Erste Zeile (sichtbar in Suche und unter dem Video, max. 120 Zeichen):** ein Satz, der neugierig macht und die wichtigsten Suchbegriffe enthält.
2. 2–3 kurze Sätze, worum es geht – locker formuliert, keine Inhaltsangabe Szene für Szene.
3. Eine Frage an die Zuschauer ("Hast du sowas schon mal erlebt?").
4. "Quellen:" mit 2–5 seriösen Quellen (Name + URL).
5. Letzte Zeile: **3–5 Hashtags** – die ersten drei erscheinen über dem Titel, also die wichtigsten zuerst. Mischung: 1–2 breite, viel gesuchte (#psychologie, #gehirn, #wissen, #fakten), 1–2 themenspezifische (#schlafparalyse, #halluzinationen), optional 1 englischer, wenn das Thema international gesucht wird (#psychology). Kleinschreibung, keine erfundenen Fantasie-Hashtags, keine Hashtags ohne Bezug zum Video (YouTube straft das ab).
- `tags`: 8–15 Suchbegriffe, wie Leute sie wirklich eintippen würden (auch umgangssprachlich und Tippvarianten, z. B. "halluzinationen ohne drogen", "warum sehe ich gesichter im dunkeln").
- Shorts bekommen in ihrer Beschreibung automatisch den Link zum Hauptvideo und #shorts; `shorts[].hashtags` (optional, 2–3) ergänzt themenspezifische.

## Einfache, direkte Sprache
- Keine unnötigen Einschränkungen und Füllwörter: "Menschen" statt "gesunde Menschen", "Forscher" statt "ein Team von Wissenschaftlern der Universität", außer das Detail ist der Punkt.
- Alltagswörter statt Fachjargon; Fachbegriffe nur, wenn sie danach in einem halben Satz erklärt werden.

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
- Optional pro Szene `overlay`: kurze Texteinblendung für **Schlüsselzahlen oder Begriffe**, z. B. "über 25 Jahre", "1953", "Glymphatisches System". Höchstens 4 Wörter, bei ca. jeder vierten bis sechsten Szene. Hier sind Ziffern erlaubt.

## Effekte, Klang & Shorts
- Pro Szene optional `"fx"`: `"dark"` (unheimlich, entsättigt), `"dream"` (traumartig, Nachzieheffekt), `"distort"` (Wahrnehmung kippt), `"glitch"` (Signalstörung), `"tunnel"` (Tunnelblick). Gezielt einsetzen, wo die Erzählung es trägt – in POV-Folgen öfter, in Fakten-Passagen sparsam. Nie mehr als drei Szenen hintereinander mit `distort` oder `glitch`.
- Pro Episode `"ambience"`: Standard `"none"`. `"drone"` nur bei POV-Folgen, in denen eine Wahrnehmungsveränderung erlebbar gemacht wird.
- Bei POV-Folgen eignen sich Suchbegriffe für Ich-Perspektive: "pov walking hallway", "first person walking night street", "hands opening door dark", "looking out window rain night".
- Pro Episode `"shorts"`: 2–3 Ausschnitte, die **für sich allein** funktionieren: `{"from": 1, "to": 8, "title": "…", "end_text": "Die ganze Geschichte:\nim Video auf CutSignal"}` (Szenennummern ab 1, Länge 25–55 Sekunden). Ein Short beginnt mit einem Satz, der sofort packt (kein "Doch", kein "Und" am Anfang), und endet auf einer offenen Frage oder einem Cliffhanger. Der Einstieg des Hauptvideos ist fast immer ein guter erster Short.

## episode.json
Ordner: `episodes/JJJJ-MM-TT-kurzer-titel/episode.json`, Format wie `episodes/_beispiel/episode.json`:
- `title`: höchstens 70 Zeichen, neugierig machend, aber ehrlich.
- `thumbnail_text`: 3–5 Wörter.
- `description`: 3–5 Sätze, darunter "Quellen:" mit 2–4 seriösen Quellen (Name + URL), dann 3 Hashtags.
- `tags`: 5–12 Begriffe.
- `category_id`: 27 (Bildung).
- Optional `"subtitles": true`, falls doch eingebrannte Untertitel gewünscht sind.
