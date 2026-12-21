# Clip-Regeln (Momente aussuchen, Hook, Text, Hashtags, Posting)

Gilt für jeden Clip-Auftrag unter `clips/`. Stand 16.12.2026, aus Recherche zu Clipping-Guides
(Quellen unten; das meiste sind Erfahrungswerte von Tool-Anbietern, keine offiziellen Plattform-Zahlen).
Neue Erkenntnisse aus echten Zahlen (Aufrufe, Haltequote) gehen vor und werden hier nachgetragen.

## 1. Momente finden und bewerten
Mitschrift komplett lesen. Kandidaten markieren, dann jeden mit 0–2 Punkten in 5 Tests bewerten:

| Test | 2 Punkte, wenn … |
|---|---|
| **Steht für sich** (wichtigster Test) | jemand, der das Video nie gesehen hat, sofort versteht, worum es geht |
| **Erster Satz** | in den ersten 3 Sekunden eine Behauptung, Zahl oder Frage kommt, die zum Stoppen bringt |
| **Gefühl/Reibung** | man zustimmt, widerspricht, lacht oder zusammenzuckt |
| **Auflösung** | es mit einem fertigen Gedanken endet: Pointe, Antwort, Story-Ende. Nie mitten im Satz |
| **Länge** | die ganze Idee in 20–60 Sekunden passt |

**8–10 Punkte posten, 6–7 nur wenn sonst nichts da ist, darunter weglassen.**

Was am besten läuft: steile Thesen und Widerspruch, lustige oder peinliche Momente, überraschende
Zahlen und Fakten, Geschichten mit Ende, starke Reaktionen. Aus einer Stunde Material sind 5–15
Kandidaten normal, etwa die Hälfte übersteht die Bewertung.

Tabu: Füllwörter-Einstiege („Also, ja, ich…“), Momente, die Vorwissen brauchen, Enden mitten im Satz,
Stellen, die den Sprecher bloßstellen oder aus dem Zusammenhang verdrehen.

## 2. Einstieg (die ersten 3 Sekunden)
- Clip dort anfangen lassen, wo der starke Satz beginnt, nicht davor.
- Kommt die stärkste Zeile erst später: als **Teaser nach vorne** ziehen (`parts`, siehe unten),
  1–3 Sekunden, dann der Clip von Anfang an.
- **Hook-Zeile** oben (läuft die ersten 4,5 s): max. ca. 6 Wörter, macht neugierig, verrät die Auflösung nicht.
  Muster: Behauptung („Er hat alles verkauft“), Frage („Warum macht das keiner?“), Zahl („3 Jahre derselbe Fehler“),
  Konflikt („Er widerspricht dem Gast komplett“). Keine Clickbait-Lügen: die Hook muss im Clip eingelöst werden.

## 3. Länge
TikTok und YouTube Shorts 30–60 s, Instagram Reels 15–45 s. Ein Clip mit 30–45 s passt überall.
Kampagnen-Vorgaben (Mindest-/Höchstlänge) gehen immer vor.

## 4. Text und Hashtags
- Beschreibung: 1 Satz, der neugierig macht oder eine Frage an die Zuschauer stellt (Kommentare!).
  Suchbegriffe einbauen, nach denen Leute suchen würden (Name des Creators, Thema).
- **3–5 Hashtags**: 1 großer (Themenfeld), 2 mittlere, 1–2 kleine/spezielle (Creator, Format).
  Nicht `#fyp`/`#viral`/`#foryou`: bringt nach allen Guides nichts.
- YouTube Shorts: Hashtags wichtig sind hier v. a. Titel-Stichwörter; 2–3 Hashtags reichen.
- **Pflicht-Hashtags, Erwähnungen und Links der Kampagne immer übernehmen**, sonst wird nicht bezahlt.

## 5. Originalität
- Auf einer Plattform nie denselben Clip zweimal. Pro Konto eigene Momente.
- TikTok nimmt laut eigenen Regeln „unoriginal or reused material without anything new“ aus der Für-dich-Seite;
  Instagram empfiehlt bei Dopplungen nur das Original. Rahmen, Filter, Tempo-Änderungen machen nichts original;
  eigene Auswahl, eigener Schnitt, Hook und Untertitel sind der Mehrwert.

## 6. Posten
- Erste Woche nach dem Aufwärmen: **1 Clip pro Tag und Plattform**, danach **2–3 pro Tag**, über den Tag verteilt.
  Mehr bringt laut Anbieter-Daten deutlich weniger Aufrufe pro Clip.
- Immer dasselbe Handy, kein VPN, Profil vollständig (Bild, Name, Bio passend zur Nische).
- YouTube-Kanal hat ein Upload-Tageslimit: lieber verteilen als bündeln.

## clips.json (Format)
```json
{"credit": "Original: @creator (Link)",
 "clips": [{"start": 812.4, "end": 851.0,
            "parts": [[848.2, 850.9], [812.4, 851.0]],
            "hook": "Er hat ALLES verkauft",
            "title": "…", "caption": "…", "hashtags": ["#…"],
            "score": 9, "warum": "steile These + Auflösung am Ende"}]}
```
`parts` ist optional (Teaser vorne). `score`/`warum` dienen der Nachvollziehbarkeit.

## Quellen
- Videotto, How to Find the Most Viral Clips in a Podcast: https://www.videotto.com/blog/how-to-find-the-most-viral-clips-in-a-podcast
- Klap, Account Warm-Up 2026: https://klap.app/blog/account-warm-up
- Clyper, Multiple Clip Accounts: https://www.clyper.io/guides/how-to-run-multiple-clip-accounts
- ShortSync, Hashtag Strategy 2026: https://www.shortsync.app/guides/hashtag-strategy-short-form-video

## 7. Gelernt vom Betreiber (16.12.2026, Trollheim-Gameplay-Clips)
- **Jeder Clip erzählt eine Mini-Geschichte, die Sinn ergibt.** Text und Bild müssen zusammenpassen.
  Schlecht: „ran for my life just to do this“ + Schnitt auf zufälliges Laufen. Gut: Troll-Auftritt → Flucht →
  absurde Pointe („…just to make DINNER on my roof“).
- **Zweistufiger Text** (Setup „…“ / Pointe „…“), umgeschaltet genau am Schnitt – sehr gut angekommen.
- **POV nur, wenn es Sinn ergibt:** bei Entdecken/Identität („POV: you just found THE game“,
  „POV: you're a FANTASY nerd and this is your DREAM life“). Bei Ich-Geschichten und Zeig-Clips ohne POV.
- **Zielgruppe direkt ansprechen** (z. B. Fantasy-Fans), damit sich die Nische gemeint fühlt.
- **Einzelne Wörter in GROSSBUCHSTABEN betonen** (BRO, THE, LIFE, DINNER, GLIDE, ZIPLINE) – typischer TikTok-Stil.
- **Action reinbringen:** stärkste Momente zuerst, schnelle Schnitte, mehrere Mechaniken kombinieren
  (Gleiten + Zipline), leicht beschleunigen (1,15x), langsames Ranzoomen bei großen Momenten.
- **Trailer-Gefühl kommt gut an:** 4 schnelle Schnitte (je ~1,4 s), dann der große Moment.
- **Cozy-Clips:** warme Farben, ruhige Szenen (Baumhaus, Kerzen, Lagerfeuer) – „Cozy Fantasy Life“ als Gefühl verkaufen.
- **Dunkles Spielmaterial immer aufhellen** (Gamma ~1,3), sonst sieht man auf dem Handy nichts.
- Spiel-UI-Popups und Dialog-Untertitel im Bild möglichst vermeiden.

## 8. Was erfolgreiche Clip-Accounts gerade machen (Recherche 17.12.2026)
Umgesetzt in `pipeline/clip_edit.py` (Cold Open, Beat-Schnitte, Punch-Zoom + Lichtblitz, Zweistufen-Text, End-Karte).
- **Cold Open:** die Auflösung/den stärksten Moment ~1 s ganz vorne zeigen, dann die Geschichte von vorn.
  Laut Volume-Auswertung (15.12.2026) im Schnitt ~15x mehr Reichweite als sonst bei den Accounts.
- **Spielnamen erst am Ende zeigen** (End-Karte), Gameplay spricht zuerst – ~10x.
- **Ernster Aufbau → trockene, absurde Pointe** – ~35x (unser „RAN for my LIFE… just to make DINNER“).
- **Schnitte auf den Beat** (Tempo per Spektral-Flux bestimmen), an jedem Schnitt kurzer Punch-Zoom (107 % → 100 % in 0,25 s)
  und ein dezenter Lichtblitz (~30 % Helligkeit, 2–3 Frames). Keine vollweißen Blitze im Sekundentakt (Augen/Epilepsie).
- **Hooks im Stil:** Großbuchstaben-Behauptung („MAGIC SHOULDN'T BE THIS COOL“), „nobody tell … about this“, „Did you know“.
- **Gemütliche Clips:** keine Blitze, sanfte Zooms, warme Farben.
- **Sound-Kampagnen:** offizieller Sound wird in der App gewählt, Originalton auf 0 → Szenen mit sichtbarem Singen kurz halten.
Quellen: https://tryvolume.app/working/gaming · https://scripthooks.ai/blog/weekly-trends-april-5-2026 ·
https://www.hookmafia.io/blog/hypnotic-loop-gameplay-tiktoks-how-to-film-them-in-2026

## 9. Einreichen (Content Rewards)
- **Clips müssen innerhalb von 30 Minuten nach dem Posten eingereicht werden.** Danach: „Kann nicht eingereicht werden“.
- Ablauf: posten → sofort Link kopieren → sofort bei Content Rewards einreichen → erst dann Kommentar/Rest.
- Lehrgeld 18.12.: TikTok + Instagram Trailer zu spät eingereicht.

## 10. vidIQ-Outlier-Analyse 19.12. (Trollheim + GTA 6, TikTok/IG, letzte 30 Tage)
- Trollheim-Gewinner: „Play this game with your LOTR/fantasy obsessed friend“ (168K, 109x), „POV: you just found the game where you fight giants as a tiny gnome“ (148K in 10 s, 210x), „POV: A dark fantasy co-op game where giant trolls hunt you in the woods“ (155K/197K), „Valheim meets Grounded at 10 cm tall“ (91K), „Imagine Lord of the Rings, but you're tiny gnomes“ (112K).
- Muster: statischer Text über ganze Länge reicht; Größenkontrast Gnom vs. Troll im ersten Bild; LOTR/Valheim-Vergleich; Freund-markieren-Captions („we should play this game bro“, „sending this to the group chat“).
- GTA-6-Gewinner: Figuren Jason & Lucia, Mini-Story oder Ästhetik-Edit auf den Beat, kleine Schrift lowercase.

## 11. Szenen-Ledger & Qualitaet
- clips/defs/szenen_ledger.jsonl: jede genutzte Quell-Sekunde pro Clip. Regel: Szene max. in 2 Clips, nie in zwei Posts hintereinander.
- Render v4.1: hqdn3d -> Crop/Lanczos -> Grade -> CAS 0.6 -> Korn 4, x264 slow CRF 15.
- Posting-Reihenfolge Trollheim (Abstaende!): 8, 7, 3, 9, 6, 4, 2, 5.

## 12. Letterbox-Format (Wunsch 19.12.)
- Querformat-Material NICHT beschneiden: ganzes Bild 1080x608, schwarz oben/unten, Bild leicht über Mitte.
- Text klein (≤54 px, Montserrat 800, CAPS gelb) direkt ÜBER dem Bild im Schwarz; End-Karte im Schwarz UNTER dem Bild.
- Ausnahme: 9-min-B-roll hat Spiel-HUD → nur 20 % Rand-Zoom, damit Hotbar/Tasten verschwinden.
- 3-min-B-roll (sauber, kein HUD) bevorzugen. Beste Szenen dort: 86–101 Pilze + Troll taucht hinter Gnom auf (99.6–101.5), 104–124 Blatt-Sprung/Gleiten, 130.5–132.5 Troll mit Fackel, 139–148 Dorf, 8–43 Nacht-Wald (Mond).
- Troll-Silhouette am Horizont: 9-min 413.4–417.5 (Nacht, Mond) – Nutzung ab jetzt nur noch in lb3.

## 13. Neustart 19.12. (Feedback User) – gilt ab jetzt
- KEINE Weiß-Blitze, KEIN Punch-Zoom/Bildwackeln, kein Push-in. Ruhige, stehende Bilder.
- Längere Szenen (2–4 s), Clips 15–20 s. Jede Szene so lang, dass man versteht, was passiert.
- Werbung fürs Spiel machen: Features zeigen (Bauen, Open World, Gleiten, Dörfer, Co-op bis 8, Trolle). Text beschreibt in Stufen, was gerade zu sehen ist (Text ↔ Bild logisch).
- Vorbild-Formate (vidIQ-Outlier): „if you like … games“, „pov: you found a cozy co-op game…“, „imagine Lord of the Rings… but you're a gnome“, „in this game you can…“.
- User-Liebling: cozy co-op Clip (lb4) → Stil beibehalten.
- Alte Clips (v1–v3, lb1–lb5) verworfen. Aktuelles Set: p1_build, p2_open_world, p3_lotr_trolls, p4_cozy_coop, p5_if_you_like, weeknd_C_one_call_lb.
- Material: 9-min B-roll (HUD), 3-min B-roll (sauber), Treehouse-Timelapse 4K (sauber, dunkel → gamma 1.55). Baumhaus-Bau: 9-min 160–182 (Leiter am Stamm), 361–366 (Wand-Platzierung, weißer Geist → meiden), 369–377 (Balkon/Innen).

## 14. Fokus (19.12.)
- GTA/Weeknd-Kampagne pausiert, nur Trollheim. 2 Trollheim-Posts/Tag (Mittag + Abend).

## 15. Encounter/Chase-Szenen (9-min)
- 316–351: Schleichen am Troll-Lagerfeuer → Troll bemerkt Gnom (320–325) → Treffer, roter Rand (326–328) → Flucht durch Nachtwald (329–340) → Troll jagt mit Fackel (341–347) → Ankunft Dorf (348–351). Genutzt in c1.
- 494–518: Blumen → Feen-Giftwolke (498–503) → Gleitflucht (504–508) → Fee springt hinterher (510–514) → Giftwolke (515–518). Genutzt in c2.

## 16. Text-Stil (User-Vorgabe 19.12.)
- Wie TikTok „Classic“: DM Sans 600, 46 px, rein weiß, keine Kontur, kein Gelb, keine Animation, Emoji farbig. Direkt über dem Bild.
- Mehrere kurze Texte nacheinander (z. B. c1: „this troll told me to leave…“ / „so I hit him..“ / „BIG mistake 💀“ / „NEVER doing that again“).

## 17. Ton (19.12.)
- Kampagnenmaterial hat Spielmusik eingemischt (nicht trennbar). TikTok: Originalton ~20 %, damit Kampagnen-Sound vorne, Spielsound noch hörbar (Pflicht). SFX-only nur nach OK der Kampagne.

## 18. Footage b70 (19.12.)
- v5/b70.mp4: 69,6 s, 1080p (schärfer als 9-min 720p). Inhalt = Ausschnitt 9-min ca. 264–334: 0–9 Gnom mit Fackel am Bäumchen, Troll tritt von hinten heran (6–9); 10–51 Nachtwald/goldener Busch (20); 52–61 Troll am Lagerfeuer (= 9-min 316–325); 61–69 Angriff/Flucht.
- Für Troll-Szenen ab jetzt b70 statt 9-min nehmen (Qualität).

## 19. Streamer-Material der Kampagne (Ordner „Game content“, 19.12.)
- Kampagne stellt Streamer-Videos + Hook-Dokumente bereit → zum Clippen gedacht. Regeln dort: TikTok Classic 2, KEINE Co-op-Hashtags (Solo-Footage): #indiegames #fantasygame #trolls #gnomes #game #steamgames #trollheim. Troll/Wesen muss wirklich im Bild sein.
- Force Gaming (YouTube nelBuNZmEvw, 22 min), Momente laut Transkript:
  - 2:39–2:58 „skyscraper tall“ Troll läuft vorbei, Gnom unter Blatt (BEST)
  - 4:30–5:10 klettert Redwood, fast Absturz
  - 12:52–13:12 springt vom Baum, überlebt dank Moos
  - 16:23–17:30 Gruppe, „murder“, „I just said this game is peaceful“ → „slapped across the moon“
  - 17:30–18:20 baut Mini-Haus
  - 18:36–19:10 springt ins Wasser, erfriert („nobody told me it was winter“)
  - 21:16–22:05 will Hallo sagen im Baumhaus → wird angegriffen
- ProRogueBear (YouTube diBwFqClw7Q, 2h13m), laut Transkript: 55:50–56:30 Wesen greift an (Pilze gepflückt); 1:07:15–1:08:10 Land der Riesen; 1:09:25–1:10:15 Knurren direkt hinter ihm, Kampf im Dunkeln; 1:20:35–1:21:05 Feldführer: Trolle tagsüber friedlich, nachts jagen sie; 1:27:20–1:27:40 kann nicht weglaufen; 37:00–37:20 fast ertrunken; 9:40–10:35 Riesenpilze/riesige Bäume.
- Weg: Betreiber macht Bildschirmaufnahmen (1080p, quer). YouTube-Download aus Umgebung gesperrt.

## 20. Hashtags mit Logik (Befehl 19.12.)
- Nur Hashtags, die zum Inhalt DIESES Clips passen. #coopgames nur, wenn wirklich mehrere Spieler zu sehen sind (NPC-Gnome zählen nicht).
- Creepy/Chase → #horrorgames (ggf. #scarygames); Troll im Bild → #trolls; Bauen → #basebuilding #survivalcraft; Cozy → #cozygames; Erkunden → #openworld; immer #trollheim, dazu #fantasygame #indiegames #gnomes je nach Inhalt. 3–5 Stück.
- Streamer-Solo-Material: nie Co-op-Tags.

## 21. Vergleichs-Captions mit bekannten Spielen (Idee Betreiber 19.12.)
- Bekannte Spielnamen als Aufhänger in Caption/Text: „Valheim meets Grounded“, „The Forest but you're 3 inches tall“, „Grounded but fantasy“, „LOTR but you're a gnome“, „Stardew Valley but trolls want you dead“ (cozy), „Don't Starve but 3D“.
- Vergleich muss zum Clip passen (Survival/Erkunden → Valheim/The Forest/Grounded; Cozy → Stardew/Animal Crossing; Fantasy/Troll → LOTR/Skyrim).
- Spielnamen im TEXT/der Caption nutzen, nicht als Hashtag (fremde Spiel-Hashtags = Tag-Missbrauch-Risiko). Höchstens 1 passender Vergleichs-Hashtag (#valheim) testen.
- Als Variante „Hook: Vergleich“ testen und messen.

## 21. Vergleichs-Captions mit bekannten Spielen (Idee Betreiber 19.12.)
- Bekannte Spielnamen als Aufhänger in Caption/Text: „Valheim meets Grounded“, „The Forest but you're 3 inches tall“, „Grounded but fantasy“, „LOTR but you're a gnome“, „Stardew Valley but trolls want you dead“ (cozy), „Don't Starve but 3D“.
- Vergleich muss zum Clip passen (Survival/Erkunden → Valheim/The Forest/Grounded; Cozy → Stardew/Animal Crossing; Fantasy/Troll → LOTR/Skyrim).
- Spielnamen im TEXT/der Caption nutzen, nicht als Hashtag (fremde Spiel-Hashtags = Tag-Missbrauch-Risiko). Höchstens 1 passender Vergleichs-Hashtag testen.
- Als Variante „Hook: Vergleich“ testen und messen.

## 21. Vergleichs-Captions (Wunsch 19.12.)
- Bekannte Spiele/Filme/Genres als Vergleich in Caption oder Text („X meets Y“, „imagine X but …“). Belegt: „Valheim meets Grounded“ 91K, „Imagine Lord of the Rings, but you're tiny gnomes“ 112K.
- Passend zum Clip wählen: Creepy/Troll → The Forest, Sons of the Forest, Don't Starve; klein in großer Welt → Grounded, Arrietty/The Borrowers, Honey I Shrunk the Kids; Bauen/Survival → Valheim, Minecraft; Cozy → Stardew Valley, Ghibli; Fantasy/Trolle → Lord of the Rings, The Hobbit; Feen → Pan's Labyrinth.
- Nur als Vergleich formulieren, nie so tun, als wäre es offiziell verwandt. Fremde Spielnamen NICHT als Hashtag (wirkt wie Spam/irreführend), nur im Text.

## 22. Texte & Captions: nicht nach Werbung, nicht generisch (19.12, Befehl)
- Schreiben wie ein Spieler, der einem Kumpel was zeigt – nicht wie ein Werbespot. Verboten als Haupttext: „this game is amazing/way too good“, „you NEED to try“, „explore a giant open world“.
- Konkreter Moment statt Adjektiv: was passiert genau, was ist absurd/witzig („the troll waited for me to finish building“).
- Feste Kanal-Stimme: trockener Humor, kleine Selbstironie, lowercase, wenig Emojis (max. 1–2).
- Kein Spielname im ersten Text; der Name kommt über Endkarte/Caption. Endkarte „on Steam“ nicht bei jedem Clip (abwechseln, loggen).
- Caption = Gesprächsstarter statt Slogan: echte Frage oder Meinung („who's carrying in this duo?“, „be honest, would you have run?“).
- Vor jedem Clip Check: Könnte dieser Text von 50 anderen Clip-Accounts stammen? Wenn ja → neu schreiben.
- Ergänzung 19.12 (User): Titel/Texte klingen wie echte Leute posten – nicht überspitzt, keine Emoji-Ketten, keine Dauer-CAPS, kein Clickbait-Geschrei. Maßstab = wie normale erfolgreiche Creator in der Nische schreiben (vorher 2–3 echte Beispiele ansehen). Meist 0–1 Emoji, Caps höchstens ein Wort.
- Ergänzung 19.12 (User): EIN Emoji als Pointe/Ironie, passend zur Wendung im Video – z. B. 😭 (Wasserfall-Tränen) bei „i just wanted to say hi 😭“, wenn im Clip danach Angriff/Verfolgung kommt. Titel = harmloses Setup + Emoji verrät „es ging schief“, das Video liefert die Auflösung. Emoji muss zum Inhalt passen, nie Deko.
- Ergänzung 19.12 (User): Gezwungene Interaktions-Fragen („would you have run?“, „comment below…“) standardmäßig WEGLASSEN – wirkt anbiedernd. Höchstens selten als Test, geloggt. Stattdessen lockere Sprache wie unter Freunden: „bro“, „nah“, „lowkey“, „ngl“ – sparsam, natürlich.

## 23. Trollheim-Briefing (Screenshots 19.12 22:15) – WICHTIG
- Länge 8–60 s. Text + Caption Englisch. Text muss zum Clip passen. Echtes Gameplay, „one idea per video“.
- **Engagement ≥ 0,8 % = (Likes + Kommentare) / Views × 100** – sonst abgelehnt! c1 lag am 19.12 bei ~0,6 % (Kanal gesamt 13 Likes / 2.024). → Pointen/Payoff, die Likes holen; echte Kommentare beantworten (zählen mit); KEIN Fake/Boost.
- Mind. 2.000 gültige Views pro Clip für Auszahlung ($4 Minimum, YouTube $2).
- Posts müssen **während der Prüfung öffentlich** bleiben (keine Pflicht darüber hinaus) – trotzdem nicht löschen.
- Profil: Gaming/Entertainment- oder Trollheim-Seite **mit Profilbild + kurzer Bio „clips/fan page“** → bei Umbenennung beachten!
- **Keine KI-/Klon-Stimmen**, außer der Videotyp im Guidelines-Doc erlaubt es → Stimm-Idee für Trollheim gestrichen (nur bei anderen Kampagnen prüfen). Spielton gut hörbar.
- **Alle Texte in TikToks Schrift „Classic 2“**, Position wie in Beispielvideos → unsere eingebrannten Texte (DM Sans) für IG/YouTube sind ein Ablehnungsrisiko! Lösung prüfen (Mo): Texte nur in TikTok setzen und das Video für IG/YouTube aus TikTok sichern, oder Font angleichen.
- Instagram: ≥40 % Views aus USA/CA/AU/UK + Bildschirmaufnahme der Reel-Statistik ins Instagram-Formular hochladen.
- Instagram: NIE aus TikTok gespeicherte Videos (Wasserzeichen) posten – c1-Reel bekam dadurch 1 View. Immer die eigene Datei mit Text.
- KORREKTUR 21.12: Im Trollheim-Briefing (Screenshots 19.12 22:15) steht KEINE Pflicht für Kampagnen-Sounds – weder unter „Requirements“ noch unter „What gets your video rejected“. Pflicht ist nur: „Keep the game sounds easy to hear.“ → Kampagnen-Sounds sind Vorschläge. Originalton 100 % ist erlaubt; Vorschlags-Sound höchstens leise darunter.
