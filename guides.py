"""Task guides. One source renders the web page and its Markdown version.

Text supports **bold**, `code`, [label](https://…) and [[Ctrl + C]] for keys.
Describe the released app. Check labels against the version in build.py.
"""

import re
from dataclasses import dataclass
from html import escape


@dataclass(frozen=True)
class Steps:
    items: tuple[str, ...]


@dataclass(frozen=True)
class Points:
    items: tuple[str, ...]


@dataclass(frozen=True)
class Table:
    head: tuple[str, ...]
    rows: tuple[tuple[str, ...], ...]


@dataclass(frozen=True)
class Note:
    text: str


Block = str | Steps | Points | Table | Note


@dataclass(frozen=True)
class Section:
    anchor: str
    title: str
    blocks: tuple[Block, ...]


@dataclass(frozen=True)
class Guide:
    title: str
    description: str
    contents: str
    sections: tuple[Section, ...]


def inline(text: str) -> str:
    html = escape(text)
    html = re.sub(r"\[\[(.+?)\]\]", lambda match: keys(match[1]), html)
    html = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html)
    html = re.sub(r"`(.+?)`", r"<code>\1</code>", html)
    return re.sub(r"\[([^\[\]]+)\]\((https://[^\s)]+|#[a-z-]+)\)", r'<a href="\2">\1</a>', html)


def keys(text: str) -> str:
    return " + ".join(f"<kbd>{key}</kbd>" for key in text.split(" + "))


def render_html(guide: Guide) -> str:
    links = "".join(
        f'<li><a href="#{section.anchor}">{inline(section.title)}</a></li>'
        for section in guide.sections
    )
    parts = [f'<nav class="contents" aria-label="{escape(guide.contents)}"><ul>{links}</ul></nav>']
    for section in guide.sections:
        parts.append(f'<section id="{section.anchor}"><h2>{inline(section.title)}</h2>')
        parts.extend(block_html(block) for block in section.blocks)
        parts.append("</section>")
    return "".join(parts)


def block_html(block: Block) -> str:
    match block:
        case Steps(items):
            return "<ol>" + "".join(f"<li>{inline(item)}</li>" for item in items) + "</ol>"
        case Points(items):
            return "<ul>" + "".join(f"<li>{inline(item)}</li>" for item in items) + "</ul>"
        case Note(text):
            return f'<p class="note">{inline(text)}</p>'
        case Table(head, rows):
            header = "".join(f'<th scope="col">{inline(cell)}</th>' for cell in head)
            body = "".join(
                "<tr>"
                + f'<th scope="row">{inline(row[0])}</th>'
                + "".join(f"<td>{inline(cell)}</td>" for cell in row[1:])
                + "</tr>"
                for row in rows
            )
            return f"<table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table>"
        case _:
            return f"<p>{inline(block)}</p>"


def render_markdown(guide: Guide) -> str:
    parts = []
    for section in guide.sections:
        parts.append(f"## {section.title}")
        parts.extend(block_markdown(block) for block in section.blocks)
    return re.sub(r"\[\[(.+?)\]\]", r"**\1**", "\n\n".join(parts))


def block_markdown(block: Block) -> str:
    match block:
        case Steps(items):
            return "\n".join(f"{number}. {item}" for number, item in enumerate(items, 1))
        case Points(items):
            return "\n".join(f"- {item}" for item in items)
        case Note(text):
            return f"> {text}"
        case Table(head, rows):
            lines = (head, ("---",) * len(head), *rows)
            return "\n".join("| " + " | ".join(line) + " |" for line in lines)
        case _:
            return block


def voice(release: str, reference: str) -> dict[str, Guide]:
    """The Voice guide for one release, with the full reference linked at the end."""
    return {
        "en": Guide(
            "Guide",
            "Install N3 Voice, dictate into any app and turn meetings into searchable transcripts.",
            "On this page",
            (
                Section(
                    "install",
                    "Install",
                    (
                        "You need Windows 10 or 11 on x64 and about 0.4 GB of disk space, or about 6 GB with an NVIDIA graphics card, which gets larger and faster models.",
                        Steps(
                            (
                                f"Download `PrivateFlow-win-x64.zip` from the [release page]({release}).",
                                "Optional but recommended: in PowerShell, run `Get-FileHash .\\PrivateFlow-win-x64.zip` and compare the result with `SHA256SUMS` on the release page. To confirm that this list is genuine, [check its signature](https://github.com/DemonicPsychoII/PrivateFlow/tree/v0.5.61#code-signing-policy) too.",
                                "Extract the ZIP and open the folder.",
                                "Double-click **Install Private Flow.cmd**. Setup downloads the speech models and checks them.",
                                "Close the welcome message with **OK**. To test speech recognition with a generated voice, open **Settings → Speech recognition** and choose **Run check**.",
                            )
                        ),
                        Note(
                            "N3 Voice was called Private Flow. This release still uses the old name for the download, the installer and the Start menu entry. The interface is in English."
                        ),
                    ),
                ),
                Section(
                    "dictate",
                    "Dictate your first text",
                    (
                        Steps(
                            (
                                "Click into the text field where you want the words, in any app.",
                                "Press [[Ctrl + Alt + Space]] and speak.",
                                "Press [[Ctrl + Alt + Space]] again. The text appears where you started.",
                            )
                        ),
                        "Press [[Esc]] to discard a recording. If you switch to another window before the text is ready, it isn’t pasted. A message tells you where to find it. If it says the text is on the clipboard, press [[Ctrl + V]]. Otherwise open **Dictate** and choose **Copy** first.",
                        "Prefer to hold the keys while you speak? Choose **Hold to talk** under **Settings → Shortcuts**.",
                    ),
                ),
                Section(
                    "styles",
                    "Choose how the text reads",
                    (
                        Table(
                            ("Text style", "What it does", "Where the text goes"),
                            (
                                ("Exact", "Keeps the recognized words", "Stays on your PC"),
                                (
                                    "Clean",
                                    "Removes filler words and applies corrections such as “Tuesday, no wait, Wednesday”",
                                    "Stays on your PC",
                                ),
                                (
                                    "Local polish",
                                    "Rewrites with a language model on your PC, an extra download of about 2.5 GB",
                                    "Stays on your PC",
                                ),
                                (
                                    "Concise",
                                    "Rewrites with the online service you set up",
                                    "Text and vocabulary go to that service",
                                ),
                            ),
                        ),
                        "Change the style under the text on **Dictate** or in **Settings → Text style**.",
                    ),
                ),
                Section(
                    "names",
                    "Teach it names and terms",
                    (
                        Points(
                            (
                                "**Names and terms** tell speech recognition which spelling you prefer. Add them under **Vocabulary**.",
                                "**Corrections** replace a phrase it keeps getting wrong.",
                                "**Snippets** insert a longer text when you say a short phrase.",
                                "**Add a term pack** adds ready-made terms for embedded systems, medical devices or software development.",
                            )
                        ),
                    ),
                ),
                Section(
                    "meetings",
                    "Record a meeting",
                    (
                        Note("Get everyone’s permission before you record."),
                        Steps(
                            (
                                "Open **Meetings** and check the microphone, system audio and languages below the transcript.",
                                "Choose **Start meeting**. The text you see while recording is a preview.",
                                "Choose **Stop and finish**. N3 Voice transcribes the whole recording again, more accurately.",
                                "Open **History** to search the transcript, play a passage from its timestamp or export text, subtitles or Markdown.",
                            )
                        ),
                        "Already have a recording? Choose **Import recording** for WAV, MP3, M4A, MP4, WMA, FLAC or AAC. The original file stays unchanged.",
                    ),
                ),
                Section(
                    "shortcuts",
                    "Shortcuts",
                    (
                        Table(
                            ("Action", "Default"),
                            (
                                ("Start and stop dictation", "[[Ctrl + Alt + Space]]"),
                                ("Discard a dictation", "[[Esc]]"),
                                ("Search pages and settings", "[[/]]"),
                                (
                                    "Meeting, mark a moment, voice memo, switch text and WAV",
                                    "Not set. Choose them under **Settings → Shortcuts**.",
                                ),
                            ),
                        ),
                    ),
                ),
                Section(
                    "privacy",
                    "What leaves your PC",
                    (
                        "N3 Voice never sends audio. Text can leave your PC if you turn on one of these:",
                        "An online service, for Concise or API meeting notes. The badge at the top of the window then shows **API in use**.",
                        "A notes folder, under **Settings → Meeting defaults → Write notes to a folder**. N3 Voice saves the notes of each meeting there. The badge shows **Network notes** for a network folder and **Notes folder** for a folder on your PC. A cloud program that syncs a folder on your PC can upload the notes.",
                        "If you use both, the badge shows only **API in use**. With neither, it shows **On this PC**. N3 Voice also contacts the internet to download models and check for updates.",
                    ),
                ),
                Section(
                    "problems",
                    "Fix a problem",
                    (
                        Table(
                            ("What you see", "What helps"),
                            (
                                (
                                    "Nothing is pasted",
                                    "Release [[Ctrl]] and [[Alt]] and stay in the same window. If the message says the text is on the clipboard, press [[Ctrl + V]]. Otherwise choose **Copy** on **Dictate** first, because the clipboard can still hold something else. Password fields that Windows recognizes are skipped. Some apps don’t mark theirs, so don’t dictate while one is selected.",
                                ),
                                (
                                    "No sound from the microphone",
                                    "Choose your microphone under **Settings → Microphone and speakers** and check that it isn’t muted.",
                                ),
                                (
                                    "Setup says the Visual C++ runtime is missing",
                                    "Install it [from Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe), then run setup again.",
                                ),
                                (
                                    "Windows blocks the app",
                                    "The app has no Windows publisher signature yet, so Smart App Control can block it. Windows records the blocked file in Event Viewer under **CodeIntegrity**.",
                                ),
                                (
                                    "Wrong language",
                                    "Choose your language instead of **Automatic** when you dictate in only one.",
                                ),
                            ),
                        ),
                    ),
                ),
                Section(
                    "remove",
                    "Update or uninstall",
                    (
                        "N3 Voice offers new versions itself. You can also check under **Settings → About and updates**.",
                        "Uninstalling permanently deletes your meetings, voice memos, WAV recordings and saved test clips, along with anything else in `%LOCALAPPDATA%\\PrivateFlow`. First export the meetings and copy the memos and files you want to keep. The test clips are in `%USERPROFILE%\\PrivateFlowEvaluation\\dictation-clips`.",
                        "Then run this in PowerShell. It lists what it will delete and asks first.",
                        '`powershell -NoProfile -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\\Programs\\PrivateFlow\\scripts\\uninstall.ps1"`',
                        f"Looking for one specific setting? The [full reference]({reference}) covers them all.",
                    ),
                ),
            ),
        ),
        "de": Guide(
            "Anleitung",
            "N3 Voice installieren, in jede App diktieren und Besprechungen in durchsuchbare Transkripte verwandeln.",
            "Auf dieser Seite",
            (
                Section(
                    "install",
                    "Installieren",
                    (
                        "Du brauchst Windows 10 oder 11 auf x64 und etwa 0,4 GB Speicherplatz. Mit einer NVIDIA-Grafikkarte sind es etwa 6 GB, dafür bekommst du größere und schnellere Modelle.",
                        Steps(
                            (
                                f"Lade `PrivateFlow-win-x64.zip` von der [Release-Seite]({release}) herunter.",
                                "Optional, aber empfohlen: Führe in PowerShell `Get-FileHash .\\PrivateFlow-win-x64.zip` aus und vergleiche das Ergebnis mit `SHA256SUMS` auf der Release-Seite. Ob diese Liste echt ist, zeigt dir [ihre Signatur](https://github.com/DemonicPsychoII/PrivateFlow/tree/v0.5.61#code-signing-policy).",
                                "Entpacke das ZIP und öffne den Ordner.",
                                "Doppelklicke auf **Install Private Flow.cmd**. Die Installation lädt die Sprachmodelle herunter und prüft sie.",
                                "Schließe die Begrüßung mit **OK**. Um die Spracherkennung mit einer künstlichen Stimme zu testen, öffne **Settings → Speech recognition** und wähle **Run check**.",
                            )
                        ),
                        Note(
                            "N3 Voice hieß früher Private Flow. In dieser Version tragen der Download, das Installationsprogramm und der Eintrag im Startmenü noch den alten Namen. Die Oberfläche ist auf Englisch."
                        ),
                    ),
                ),
                Section(
                    "dictate",
                    "Den ersten Text diktieren",
                    (
                        Steps(
                            (
                                "Klicke in einer beliebigen App in das Textfeld, in dem der Text stehen soll.",
                                "Drücke [[Strg + Alt + Leertaste]] und sprich.",
                                "Drücke noch einmal [[Strg + Alt + Leertaste]]. Der Text erscheint dort, wo du angefangen hast.",
                            )
                        ),
                        "Mit [[Esc]] verwirfst du die Aufnahme. Wechselst du das Fenster, bevor der Text fertig ist, wird er nicht eingefügt. Eine Meldung sagt dir, wo du ihn findest. Liegt er laut Meldung in der Zwischenablage, drücke [[Strg + V]]. Öffne sonst **Dictate** und wähle zuerst **Copy**.",
                        "Du willst die Tasten beim Sprechen lieber gedrückt halten? Wähle **Hold to talk** unter **Settings → Shortcuts**.",
                    ),
                ),
                Section(
                    "styles",
                    "Den Textstil wählen",
                    (
                        Table(
                            ("Textstil", "Was er macht", "Wohin der Text geht"),
                            (
                                ("Exact", "Behält die erkannten Wörter bei", "Bleibt auf deinem PC"),
                                (
                                    "Clean",
                                    "Entfernt Füllwörter und übernimmt Korrekturen wie „Dienstag, nein, ich meine Mittwoch“",
                                    "Bleibt auf deinem PC",
                                ),
                                (
                                    "Local polish",
                                    "Formuliert mit einem Sprachmodell auf deinem PC um, zusätzlicher Download von etwa 2,5 GB",
                                    "Bleibt auf deinem PC",
                                ),
                                (
                                    "Concise",
                                    "Formuliert mit dem Onlinedienst um, den du einrichtest",
                                    "Text und Wörterbuch gehen an diesen Dienst",
                                ),
                            ),
                        ),
                        "Den Stil wechselst du unter dem Text auf **Dictate** oder in **Settings → Text style**.",
                    ),
                ),
                Section(
                    "names",
                    "Namen und Fachbegriffe beibringen",
                    (
                        Points(
                            (
                                "**Names and terms** zeigen der Spracherkennung, welche Schreibweise du bevorzugst. Du trägst sie unter **Vocabulary** ein.",
                                "**Corrections** ersetzen eine Formulierung, die immer wieder falsch erkannt wird.",
                                "**Snippets** fügen einen längeren Text ein, wenn du eine kurze Formulierung sagst.",
                                "**Add a term pack** ergänzt fertige Begriffe für eingebettete Systeme, Medizinprodukte oder Softwareentwicklung.",
                            )
                        ),
                    ),
                ),
                Section(
                    "meetings",
                    "Eine Besprechung aufnehmen",
                    (
                        Note("Hol dir vor der Aufnahme die Einwilligung aller Beteiligten."),
                        Steps(
                            (
                                "Öffne **Meetings** und prüfe unter dem Transkript Mikrofon, Systemton und Sprachen.",
                                "Wähle **Start meeting**. Der Text während der Aufnahme ist eine Vorschau.",
                                "Wähle **Stop and finish**. N3 Voice transkribiert die ganze Aufnahme dann noch einmal genauer.",
                                "Unter **History** durchsuchst du das Transkript, hörst eine Stelle über ihre Zeitmarke an oder exportierst Text, Untertitel oder Markdown.",
                            )
                        ),
                        "Du hast schon eine Aufnahme? Wähle **Import recording** für WAV, MP3, M4A, MP4, WMA, FLAC oder AAC. Die Originaldatei bleibt unverändert.",
                    ),
                ),
                Section(
                    "shortcuts",
                    "Tastenkürzel",
                    (
                        Table(
                            ("Aktion", "Voreinstellung"),
                            (
                                ("Diktat starten und stoppen", "[[Strg + Alt + Leertaste]]"),
                                ("Diktat verwerfen", "[[Esc]]"),
                                ("Seiten und Einstellungen durchsuchen", "[[/]]"),
                                (
                                    "Besprechung, Stelle markieren, Sprachnotiz, Text und WAV wechseln",
                                    "Nicht belegt. Du legst sie unter **Settings → Shortcuts** fest.",
                                ),
                            ),
                        ),
                    ),
                ),
                Section(
                    "privacy",
                    "Was deinen PC verlässt",
                    (
                        "N3 Voice sendet nie Ton. Text kann deinen PC verlassen, wenn du eines davon einschaltest:",
                        "Einen Onlinedienst für Concise oder Besprechungsnotizen per API. Die Anzeige oben im Fenster zeigt dann **API in use**.",
                        "Einen Notizordner unter **Settings → Meeting defaults → Write notes to a folder**. N3 Voice speichert dort die Notizen jeder Besprechung. Die Anzeige zeigt **Network notes** bei einem Netzwerkordner und **Notes folder** bei einem Ordner auf deinem PC. Ein Cloudprogramm, das einen Ordner auf deinem PC synchronisiert, kann die Notizen hochladen.",
                        "Nutzt du beides, zeigt die Anzeige nur **API in use**. Nutzt du nichts davon, zeigt sie **On this PC**. Außerdem lädt N3 Voice Modelle aus dem Internet und sucht nach Updates.",
                    ),
                ),
                Section(
                    "problems",
                    "Probleme lösen",
                    (
                        Table(
                            ("Was du siehst", "Was hilft"),
                            (
                                (
                                    "Es wird nichts eingefügt",
                                    "Lass [[Strg]] und [[Alt]] los und bleib im selben Fenster. Liegt der Text laut Meldung in der Zwischenablage, drücke [[Strg + V]]. Wähle sonst zuerst **Copy** auf der Seite **Dictate**, denn die Zwischenablage kann noch etwas anderes enthalten. Passwortfelder, die Windows erkennt, werden übersprungen. Manche Apps kennzeichnen ihre nicht. Diktiere deshalb nicht, solange ein solches Feld ausgewählt ist.",
                                ),
                                (
                                    "Kein Ton vom Mikrofon",
                                    "Wähle dein Mikrofon unter **Settings → Microphone and speakers** und prüfe, ob es stummgeschaltet ist.",
                                ),
                                (
                                    "Die Visual C++-Laufzeit fehlt",
                                    "Installiere sie [von Microsoft](https://aka.ms/vs/17/release/vc_redist.x64.exe) und starte die Installation erneut.",
                                ),
                                (
                                    "Windows blockiert die App",
                                    "Die App hat noch keine Herausgebersignatur für Windows. Smart App Control kann sie deshalb blockieren. Die blockierte Datei steht in der Ereignisanzeige unter **CodeIntegrity**.",
                                ),
                                (
                                    "Falsche Sprache",
                                    "Wähle deine Sprache statt **Automatic**, wenn du nur in einer diktierst.",
                                ),
                            ),
                        ),
                    ),
                ),
                Section(
                    "remove",
                    "Aktualisieren oder deinstallieren",
                    (
                        "N3 Voice bietet neue Versionen selbst an. Du kannst auch unter **Settings → About and updates** nachsehen.",
                        "Beim Deinstallieren werden deine Besprechungen, Sprachmemos, WAV-Aufnahmen und gespeicherten Testclips endgültig gelöscht, ebenso alles andere in `%LOCALAPPDATA%\\PrivateFlow`. Exportiere vorher die Besprechungen und kopiere die Memos und Dateien, die du behalten willst. Die Testclips liegen in `%USERPROFILE%\\PrivateFlowEvaluation\\dictation-clips`.",
                        "Führe dann diesen Befehl in PowerShell aus. Er listet auf, was gelöscht wird, und fragt vorher nach.",
                        '`powershell -NoProfile -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\\Programs\\PrivateFlow\\scripts\\uninstall.ps1"`',
                        f"Du suchst eine bestimmte Einstellung? Die [vollständige Referenz]({reference}) auf Englisch beschreibt alle.",
                    ),
                ),
            ),
        ),
    }
