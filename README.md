# yt-pipeline – automatische Erklärvideos für YouTube

**Du lieferst Ideen und gibst frei, den Rest erledigt die Pipeline. Kostenlos.**

```
ideen.md ──► Claude schreibt Skript ──► GitHub baut Video ──► YouTube (privat) ──► du gibst frei
 (iPhone)      (täglich, automatisch)    (Pixabay + Piper-Stimme)                 (YouTube-App)
```

## Täglicher Ablauf
1. **Idee eintragen:** In der GitHub-App `ideen.md` öffnen → Stift → neue Zeile `- [ ] Dein Thema` → speichern.
2. **Abwarten:** Claude schreibt einmal am Tag das Skript zur obersten offenen Idee. Etwa 1,5 Stunden später sind Video und Shorts fertig.
3. **Freigeben:** YouTube-App → Profil → Deine Videos → das neue (private) Video ansehen → ✏️ → Sichtbarkeit **Öffentlich**.
   Gefällt es dir nicht: löschen und Claude im Chat sagen, was besser werden soll.

Wenn du ein Skript vor dem Bauen selbst prüfen oder ändern willst: Die Datei liegt unter `episodes/<datum-titel>/episode.json`.

---

## Einmalige Einrichtung (am besten in Safari)

### 1. Pixabay-Schlüssel (Stockvideos)
1. pixabay.com öffnen → kostenlos registrieren (oben „Beitreten“) und E-Mail bestätigen.
2. Angemeldet **pixabay.com/api/docs/** öffnen → etwas runterscrollen bis „Parameters“.
3. Bei **key (required)** steht dein Schlüssel (grün hinterlegt) → kopieren.

### 2. YouTube-Zugang (Google Cloud, kostenlos)
1. **console.cloud.google.com** öffnen, mit dem Google-Konto deines YouTube-Kanals anmelden.
2. Oben „Projekt auswählen“ → **Neues Projekt** → Name `yt-pipeline` → Erstellen.
3. Suchfeld: **YouTube Data API v3** → **Aktivieren**.
4. Menü → **Google Auth Platform** (bzw. „OAuth-Zustimmungsbildschirm“) → Erste Schritte:
   App-Name `yt-pipeline`, deine E-Mail, Zielgruppe **Extern** → Erstellen.
5. Dort unter **Zielgruppe** → **App veröffentlichen** (auf „In Produktion“).
   *Wichtig: Im Test-Modus läuft der Zugang nach 7 Tagen ab.*
6. **Clients** → **Client erstellen** → Typ **Webanwendung** →
   bei „Autorisierte Weiterleitungs-URIs“ eintragen: `https://developers.google.com/oauthplayground` → Erstellen.
7. **Client-ID** und **Clientschlüssel** kopieren und sicher notieren.

### 3. Refresh-Token holen
1. **developers.google.com/oauthplayground** öffnen.
2. Zahnrad ⚙️ oben rechts → Haken bei **Use your own OAuth credentials** → Client-ID und Clientschlüssel einfügen.
3. Links bei „Input your own scopes“ eintragen: `https://www.googleapis.com/auth/youtube.upload` → **Authorize APIs**.
4. Google-Konto bzw. **den Kanal** wählen. Bei „Google hat diese App nicht überprüft“ → **Erweitert** → **Weiter zu yt-pipeline** → Zulassen.
   (Das ist deine eigene App, das ist hier in Ordnung.)
5. **Exchange authorization code for tokens** → den **Refresh token** kopieren.

### 4. Schlüssel in GitHub hinterlegen
Safari → `github.com/shicur/yt-pipeline/settings/secrets/actions` (ggf. unten auf „Desktop-Version“ umschalten) →
**New repository secret**, viermal:

| Name | Inhalt |
|---|---|
| `PIXABAY_API_KEY` | Pixabay-Schlüssel |
| `YT_CLIENT_ID` | Client-ID |
| `YT_CLIENT_SECRET` | Clientschlüssel |
| `YT_REFRESH_TOKEN` | Refresh token |

Secrets sind auch in einem öffentlichen Repository **nicht** sichtbar.

### 5. Testlauf
`github.com/shicur/yt-pipeline/actions` → **Video bauen und hochladen** → **Run workflow**.
Läuft alles, ist der Haken grün. Bei Fehlern: Screenshot an Claude schicken.

---

## Gut zu wissen
- **Stimme:** Immer dieselbe – Chatterbox (Open Source, MIT-Lizenz), nachgebildet aus der verschlüsselten Vorlage `voice/reference.wav.enc` (Variante "intensiv": exaggeration 0.85, cfg 0.3, fester Seed). Der Schlüssel liegt im GitHub-Secret `VOICE_KEY`. Ein Video braucht dadurch ca. 1,5 Stunden Rechenzeit.
- **Monetarisierung:** YouTube zahlt nur für Videos mit echtem Mehrwert. Deine Freigabe ist die Qualitätskontrolle, also nicht alles durchwinken. Die Skript-Regeln stehen in `SKRIPT-REGELN.md` und lassen sich jederzeit anpassen.
- **KI-Kennzeichnung:** Die Pipeline markiert Videos automatisch als „enthält synthetische Inhalte“ (KI-Stimme).
- **Thumbnails:** Eigene Thumbnails gehen erst, wenn dein Kanal per Telefonnummer verifiziert ist (youtube.com/verify).
- **Grenzen:** Ca. 6 Uploads pro Tag (YouTube-Kontingent), 100 Pixabay-Suchen pro Minute – beides reicht locker.
- **Falls der Upload scheitert:** Das fertige Video liegt 7 Tage lang unter Actions → Lauf → „Artifacts“ zum Download.
