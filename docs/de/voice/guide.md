**N3** Voice — Offline diktieren und Besprechungen unter Windows transkribieren

Windows 10 & 11 · x64 · MIT

Diktiere direkt in deine Apps oder durchsuche später die Mitschrift einer Besprechung. Die Spracherkennung läuft auf deinem PC.

[Für Windows herunterladen](https://github.com/DemonicPsychoII/PrivateFlow/releases/tag/v0.5.61)

## Eine Stelle im Gespräch finden

Nimm mit Einwilligung aller Beteiligten auf oder importiere eine Aufnahme. Durchsuche das Transkript, springe zu einer Zeitmarke und exportiere Text, Untertitel oder Markdown.

## In jede App diktieren

Drücke Strg + Alt + Leertaste, sprich und drücke die Tasten noch einmal. Der Text erscheint dort, wo du angefangen hast. Du kannst auf Deutsch, Englisch oder Spanisch diktieren. Eine Grafikkarte brauchst du nicht.

## Was bleibt auf meinem PC?

Der Ton bleibt auf deinem Computer. Texte kannst du ebenfalls lokal verarbeiten. Bei einem externen Dienst kann Concise das Transkript und dein Wörterbuch senden. Für Besprechungsnotizen per API können das Transkript und Anweisungen aus deiner Vorlage übertragen werden.

## Installieren

Du brauchst Windows 10 oder 11 auf x64 und etwa 0,4 GB Speicherplatz. Mit einer NVIDIA-Grafikkarte sind es etwa 6 GB, dafür bekommst du größere und schnellere Modelle.

1. Lade `PrivateFlow-win-x64.zip` von der [Release-Seite](https://github.com/DemonicPsychoII/PrivateFlow/releases/tag/v0.5.61) herunter.
2. Optional, aber empfohlen: Führe in PowerShell `Get-FileHash .\PrivateFlow-win-x64.zip` aus und vergleiche das Ergebnis mit `SHA256SUMS` auf der Release-Seite. Ob diese Liste echt ist, zeigt dir [ihre Signatur](https://github.com/DemonicPsychoII/PrivateFlow/tree/v0.5.61#code-signing-policy).
3. Entpacke das ZIP und öffne den Ordner.
4. Doppelklicke auf **Install Private Flow.cmd**. Die Installation lädt die Sprachmodelle herunter und prüft sie.
5. Schließe die Begrüßung mit **OK**. Um die Spracherkennung mit einer künstlichen Stimme zu testen, öffne **Settings → Speech recognition** und wähle **Run check**.

> N3 Voice hieß früher Private Flow. In dieser Version tragen der Download, das Installationsprogramm und der Eintrag im Startmenü noch den alten Namen. Die Oberfläche ist auf Englisch.

## Den ersten Text diktieren

1. Klicke in einer beliebigen App in das Textfeld, in dem der Text stehen soll.
2. Drücke **Strg + Alt + Leertaste** und sprich.
3. Drücke noch einmal **Strg + Alt + Leertaste**. Der Text erscheint dort, wo du angefangen hast.

Mit **Esc** verwirfst du die Aufnahme. Wechselst du das Fenster, bevor der Text fertig ist, wird er nicht eingefügt. Eine Meldung sagt dir, wo du ihn findest. Liegt er laut Meldung in der Zwischenablage, drücke **Strg + V**. Öffne sonst **Dictate** und wähle zuerst **Copy**.

Du willst die Tasten beim Sprechen lieber gedrückt halten? Wähle **Hold to talk** unter **Settings → Shortcuts**.

## Den Textstil wählen

| Textstil | Was er macht | Wohin der Text geht |
| --- | --- | --- |
| Exact | Behält die erkannten Wörter bei | Bleibt auf deinem PC |
| Clean | Entfernt Füllwörter und übernimmt Korrekturen wie „Dienstag, nein, ich meine Mittwoch“ | Bleibt auf deinem PC |
| Local polish | Formuliert mit einem Sprachmodell auf deinem PC um, zusätzlicher Download von etwa 2,5 GB | Bleibt auf deinem PC |
| Concise | Formuliert mit dem Onlinedienst um, den du einrichtest | Text und Wörterbuch gehen an diesen Dienst |

Den Stil wechselst du unter dem Text auf **Dictate** oder in **Settings → Text style**.

## Namen und Fachbegriffe beibringen

- **Names and terms** zeigen der Spracherkennung, welche Schreibweise du bevorzugst. Du trägst sie unter **Vocabulary** ein.
- **Corrections** ersetzen eine Formulierung, die immer wieder falsch erkannt wird.
- **Snippets** fügen einen längeren Text ein, wenn du eine kurze Formulierung sagst.
- **Add a term pack** ergänzt fertige Begriffe für eingebettete Systeme, Medizinprodukte oder Softwareentwicklung.

## Eine Besprechung aufnehmen

> Hol dir vor der Aufnahme die Einwilligung aller Beteiligten.

1. Öffne **Meetings** und prüfe unter dem Transkript Mikrofon, Systemton und Sprachen.
2. Wähle **Start meeting**. Der Text während der Aufnahme ist eine Vorschau.
3. Wähle **Stop and finish**. N3 Voice transkribiert die ganze Aufnahme dann noch einmal genauer.
4. Unter **History** durchsuchst du das Transkript, hörst eine Stelle über ihre Zeitmarke an oder exportierst Text, Untertitel oder Markdown.

Du hast schon eine Aufnahme? Wähle **Import recording** für WAV, MP3, M4A, MP4, WMA, FLAC oder AAC. Die Originaldatei bleibt unverändert.

## Tastenkürzel

| Aktion | Voreinstellung |
| --- | --- |
| Diktat starten und stoppen | **Strg + Alt + Leertaste** |
| Diktat verwerfen | **Esc** |
| Seiten und Einstellungen durchsuchen | **/** |
| Besprechung, Stelle markieren, Sprachnotiz, Text und WAV wechseln | Nicht belegt. Du legst sie unter **Settings → Shortcuts** fest. |

## Was deinen PC verlässt

N3 Voice sendet nie Ton. Text kann deinen PC verlassen, wenn du eines davon einschaltest:

Einen Onlinedienst für Concise oder Besprechungsnotizen per API. Die Anzeige oben im Fenster zeigt dann **API in use**.

Einen Notizordner unter **Settings → Meeting defaults → Write notes to a folder**. N3 Voice speichert dort die Notizen jeder Besprechung. Die Anzeige zeigt **Network notes** bei einem Netzwerkordner und **Notes folder** bei einem Ordner auf deinem PC. Ein Cloudprogramm, das einen Ordner auf deinem PC synchronisiert, kann die Notizen hochladen.

Nutzt du beides, zeigt die Anzeige nur **API in use**. Nutzt du nichts davon, zeigt sie **On this PC**. Außerdem lädt N3 Voice Modelle aus dem Internet und sucht nach Updates.

## Probleme lösen

| Was du siehst | Was hilft |
| --- | --- |
| Es wird nichts eingefügt | Lass **Strg** und **Alt** los und bleib im selben Fenster. Liegt der Text laut Meldung in der Zwischenablage, drücke **Strg + V**. Wähle sonst zuerst **Copy** auf der Seite **Dictate**, denn die Zwischenablage kann noch etwas anderes enthalten. Passwortfelder, die Windows erkennt, werden übersprungen. Manche Apps kennzeichnen ihre nicht. Diktiere deshalb nicht, solange ein solches Feld ausgewählt ist. |
| Kein Ton vom Mikrofon | Wähle dein Mikrofon unter **Settings → Microphone and speakers** und prüfe, ob es stummgeschaltet ist. |
| Die Visual C++-Laufzeit fehlt | Installiere sie [von Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe) und starte die Installation erneut. |
| Windows blockiert die App | Die App hat noch keine Herausgebersignatur für Windows. Smart App Control kann sie deshalb blockieren. Die blockierte Datei steht in der Ereignisanzeige unter **CodeIntegrity**. |
| Falsche Sprache | Wähle deine Sprache statt **Automatic**, wenn du nur in einer diktierst. |

## Aktualisieren oder deinstallieren

N3 Voice bietet neue Versionen selbst an. Du kannst auch unter **Settings → About and updates** nachsehen.

Beim Deinstallieren werden deine Besprechungen, Sprachmemos, WAV-Aufnahmen und gespeicherten Testclips endgültig gelöscht, ebenso alles andere in `%LOCALAPPDATA%\PrivateFlow`. Exportiere vorher die Besprechungen und kopiere die Memos und Dateien, die du behalten willst. Die Testclips liegen in `%USERPROFILE%\PrivateFlowEvaluation\dictation-clips`.

Führe dann diesen Befehl in PowerShell aus. Er listet auf, was gelöscht wird, und fragt vorher nach.

`powershell -NoProfile -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\Programs\PrivateFlow\scripts\uninstall.ps1"`

Du suchst eine bestimmte Einstellung? Die [vollständige Referenz](https://github.com/DemonicPsychoII/PrivateFlow/blob/v0.5.61/docs/GUIDE.md) auf Englisch beschreibt alle.
