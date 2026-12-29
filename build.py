"""Build a static bilingual site. The default preview is excluded from search."""

import argparse
import base64
import json
import re
import shutil
import struct
import tempfile
from dataclasses import dataclass
from html import escape
from pathlib import Path

import guides

ROOT = Path(__file__).resolve().parent
GITHUB_PROFILE = "https://github.com/DemonicPsychoII"
ORGANIZATION = "https://github.com/N3Tools"
HOST_PRIVACY = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
# Releases still ship from the repository of the former name, Private Flow.
RELEASE_REPOSITORY = GITHUB_PROFILE + "/PrivateFlow"
VOICE_REPOSITORY = ORGANIZATION + "/N3Voice"
CREATOR_NAME = "Nico Friedrich"
CREATOR_LINKEDIN = "https://www.linkedin.com/in/nico-friedrich-02145133b/"
VERSION = "v0.5.61"
RELEASE = f"{RELEASE_REPOSITORY}/releases/tag/{VERSION}"
GUIDES = {"voice": guides.voice(RELEASE, f"{RELEASE_REPOSITORY}/blob/{VERSION}/docs/GUIDE.md")}
LANGUAGES = ("en", "de")


@dataclass(frozen=True)
class Product:
    name: str
    category: str
    description: str
    status: str
    sections: tuple[tuple[str, str], ...]
    links: tuple[tuple[str, str], ...] = ()


VOICE = {
    "en": Product(
        "Voice",
        "Offline dictation and meeting transcription for Windows",
        "Dictate into your apps or turn a meeting into a searchable transcript. Speech recognition runs on your PC.",
        "Windows 10 & 11 · x64 · MIT",
        (
            (
                "Find a moment in a meeting",
                "Record with everyone’s permission or import a recording. Search the transcript, jump to a timestamp and export text, subtitles or Markdown.",
            ),
            (
                "Dictate into any app",
                "Press Ctrl + Alt + Space, speak and press it again. The text appears where you started. Dictate in English, German or Spanish. You don’t need a graphics card.",
            ),
            (
                "What stays on my PC?",
                "Audio stays on your computer. You can also keep text local. If you choose a remote service, Concise can send the transcript and vocabulary. API meeting notes can send the transcript and template instructions.",
            ),
        ),
        (
            ("Download for Windows", RELEASE),
            ("Install", "guide/#install"),
            ("Guide", "guide/"),
        ),
    ),
    "de": Product(
        "Voice",
        "Offline diktieren und Besprechungen unter Windows transkribieren",
        "Diktiere direkt in deine Apps oder durchsuche später die Mitschrift einer Besprechung. Die Spracherkennung läuft auf deinem PC.",
        "Windows 10 & 11 · x64 · MIT",
        (
            (
                "Eine Stelle im Gespräch finden",
                "Nimm mit Einwilligung aller Beteiligten auf oder importiere eine Aufnahme. Durchsuche das Transkript, springe zu einer Zeitmarke und exportiere Text, Untertitel oder Markdown.",
            ),
            (
                "In jede App diktieren",
                "Drücke Strg + Alt + Leertaste, sprich und drücke die Tasten noch einmal. Der Text erscheint dort, wo du angefangen hast. Du kannst auf Deutsch, Englisch oder Spanisch diktieren. Eine Grafikkarte brauchst du nicht.",
            ),
            (
                "Was bleibt auf meinem PC?",
                "Der Ton bleibt auf deinem Computer. Texte kannst du ebenfalls lokal verarbeiten. Bei einem externen Dienst kann Concise das Transkript und dein Wörterbuch senden. Für Besprechungsnotizen per API können das Transkript und Anweisungen aus deiner Vorlage übertragen werden.",
            ),
        ),
        (
            ("Für Windows herunterladen", RELEASE),
            ("Installieren", "guide/#install"),
            ("Anleitung", "guide/"),
        ),
    ),
}

MAIL = {
    "en": Product(
        "Mail",
        "Desktop email with local search and reply drafts",
        "Find a message across folders, mark it for follow-up and draft a reply. You can write it yourself, use a local model or share just the excerpt you choose with an agent.",
        "In private testing · GPLv3 only",
        (
            (
                "Review a reply",
                "When you share an excerpt, the agent can suggest a reply. Check the text and recipients before sending. To send without review, an agent needs an explicit “Allow all” account grant. For a local connection, choose “Allow all” and separately enable “Automatic sending”.",
            ),
            (
                "Search your mail",
                "Press Ctrl+K and try “morgan ligthing” in the sample inbox. If there’s no exact match, you’ll see a spelling suggestion. Search cached messages, drafts and attachment names, or narrow the results with “from:morgan layout”.",
            ),
            (
                "Sort incoming mail",
                "Create a local folder and choose a color. A rule can file conversations by sender, domain, subject or attachment and mark them urgent. Choose whether they also stay in your inbox.",
            ),
            (
                "Accounts and storage",
                "The current preview offers Microsoft sign-in for Outlook.com and Microsoft 365. For IMAP and SMTP, use a password or app password. Your desktop account can read the local mail cache.",
            ),
            (
                "When can I try it?",
                "Testing is private. There’s no public download yet.",
            ),
        ),
    ),
    "de": Product(
        "Mail",
        "E-Mail-Programm mit lokaler Suche und Antwortentwürfen",
        "Finde Nachrichten über Ordner hinweg, markiere sie zur Wiedervorlage und entwirf eine Antwort. Schreib selbst, nutze ein lokales Modell oder teile einen ausgewählten Ausschnitt mit einem Agenten.",
        "Im privaten Test · nur GPLv3",
        (
            (
                "Eine Antwort prüfen",
                "Wenn du einen Ausschnitt freigibst, kann der Agent eine Antwort vorschlagen. Prüfe Text und Empfänger vor dem Versand. Für den Versand ohne Rückfrage braucht der Agent die ausdrückliche Kontofreigabe „Allow all“. Bei einer lokalen Verbindung wählst du „Allow all“ und aktivierst zusätzlich „Automatic sending“.",
            ),
            (
                "E-Mails durchsuchen",
                "Drücke Strg+K und suche im Beispielpostfach nach „morgan ligthing“. Gibt es keinen genauen Treffer, bekommst du einen Korrekturvorschlag. Durchsuche lokale Nachrichten, Entwürfe und Dateinamen oder grenze die Suche mit „from:morgan layout“ ein.",
            ),
            (
                "Nachrichten sortieren",
                "Lege einen lokalen Ordner an und wähle eine Farbe. Eine Regel kann Unterhaltungen nach Absender, Domain, Betreff oder Anhang einsortieren und als dringend markieren. Du entscheidest, ob sie auch im Posteingang bleiben.",
            ),
            (
                "Konten und Speicherung",
                "In der aktuellen Vorschau kannst du dich für Outlook.com und Microsoft 365 bei Microsoft anmelden. Für IMAP und SMTP brauchst du ein Passwort oder App-Passwort. Dein Benutzerkonto kann die lokal gespeicherten E-Mails lesen.",
            ),
            (
                "Wann kann ich die App testen?",
                "Der Test läuft intern. Es gibt noch keinen öffentlichen Download.",
            ),
        ),
    ),
}

PRODUCTS = {"voice": VOICE, "mail": MAIL}
SLOGANS = {"en": ("Got Annoyed.", "Built It."), "de": ("Genervt.", "Also bau ich’s.")}
SITE_DESCRIPTION = {
    "en": "Desktop apps by Nico Friedrich for offline dictation, meeting transcripts and email. Voice is available for Windows. Mail is in private testing.",
    "de": "Desktop-Programme von Nico Friedrich für Offline-Diktate, Besprechungen und E-Mails. Voice gibt es für Windows. Mail wird intern getestet.",
}
DIRECTORY = {
    "en": {
        "voice": "Offline dictation for Windows",
        "mail": "Email with local drafts · Preview",
    },
    "de": {
        "voice": "Offline diktieren unter Windows",
        "mail": "E-Mail mit lokalen Entwürfen · Vorschau",
    },
}
CAPTIONS = {
    "voice": (
        (
            "dictation",
            "In the Windows preview, review your dictation in the editor. Microphone, language and output settings sit below it.",
            "In der Windows-Vorschau prüfst du dein Diktat im Editor. Darunter wählst du Mikrofon, Sprache und Ausgabe.",
        ),
        (
            "search",
            "Searching for “twelve thirty” also finds 12:30 in the transcript.",
            "Die Suche nach „twelve thirty“ findet im Transkript auch 12:30.",
        ),
    ),
    "mail": (
        (
            "inbox",
            "Search across accounts above the inbox. Thread view keeps the conversation and reply together.",
            "Über dem Posteingang durchsuchst du alle Konten. In der Ansicht „Thread“ siehst du die Unterhaltung und kannst direkt darunter antworten.",
        ),
        (
            "review",
            "Check the proposed reply and recipients before sending. Sending is disabled in this sample mailbox.",
            "Prüfe den Entwurf und die Empfänger vor dem Versand. Im Beispielpostfach ist der Versand deaktiviert.",
        ),
    ),
}
NOTICES = {
    "legal": ("Legal notice", "Impressum"),
    "privacy": ("Privacy", "Datenschutz"),
}
PREVIEW_COPY = {
    "en": {
        "legal": (
            "Nico Friedrich",
            "Private preview. The postal address and contact details for the public site are still open.",
        ),
        "privacy": (
            "This local preview uses no analytics, cookies or external fonts. It stores no settings in your browser.",
            "GitHub and LinkedIn receive a request only when you follow a link to them. The public notice will also cover hosting and correspondence.",
        ),
    },
    "de": {
        "legal": (
            "Nico Friedrich",
            "Private Vorschau. Die Anschrift und die Kontaktdaten für die öffentliche Website stehen noch aus.",
        ),
        "privacy": (
            "Diese lokale Vorschau nutzt keine Analysewerkzeuge, Cookies oder externen Schriftarten. Sie speichert keine Einstellungen im Browser.",
            "GitHub und LinkedIn erhalten erst beim Öffnen eines Links eine Anfrage. Die öffentliche Datenschutzerklärung wird auch Hosting und Korrespondenz abdecken.",
        ),
    },
}
ARROW = '<svg class="arrow" width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10h13m-5-5 5 5-5 5"/></svg>'


def directory(language: str, page: str = "") -> str:
    if language == "de" and page in NOTICES:
        page = NOTICES[page][1].lower()
    return ("de/" if language == "de" else "") + (page + "/" if page else "")


def creator_credit(language: str) -> str:
    prefix = "von" if language == "de" else "by"
    label = "LinkedIn-Profil" if language == "de" else "LinkedIn profile"
    profile = ""
    if CREATOR_LINKEDIN:
        profile = f'''<a href="{escape(CREATOR_LINKEDIN)}" aria-label="{label}" title="{label}">
<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true">
<path fill-rule="evenodd" d="M2 0h20a2 2 0 0 1 2 2v20a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V2a2 2 0 0 1 2-2ZM3.6 9h3.5v11.4H3.6ZM5.35 3.4a2.05 2.05 0 1 0 0 4.1 2.05 2.05 0 0 0 0-4.1ZM9.4 9v11.4h3.5v-5.6c0-1.6.4-3 2.3-3s2 1.7 2 3.1v5.5h3.5v-6.2c0-3.1-.7-5.5-4.3-5.5-1.7 0-3 .9-3.5 1.9V9Z"/>
</svg></a>'''
    return f'<div class="byline">{prefix} {escape(CREATOR_NAME)}{profile}</div>'


def product_link(label: str, url: str, published: bool) -> str:
    if url.startswith("https://"):
        return f'<a href="{escape(url)}">{escape(label)} <span aria-hidden="true">↗</span></a>'
    if not published:
        # A preview opened from disk has no directory index.
        path, separator, anchor = url.partition("#")
        url = path + "index.html" + separator + anchor
    return f'<a href="{escape(url)}">{escape(label)}</a>'


def screenshot(key: str, index: int, prefix: str, german: bool) -> str:
    name, english, deutsch = CAPTIONS[key][index]
    label = deutsch if german else english
    filename = f"{key}-{name}.png"
    path = prefix + filename
    with (ROOT / filename).open("rb") as image:
        header = image.read(24)
    if len(header) != 24 or header[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR":
        raise ValueError(f"Invalid PNG header in {filename}")
    width, height = struct.unpack(">II", header[16:])
    action = "In voller Größe öffnen" if german else "Open full size"
    alt = {
        "dictation": (
            "N3 Voice shows a dictated request to move the design review to Thursday morning.",
            "N3 Voice zeigt die diktierte Bitte, die Designbesprechung auf Donnerstagvormittag zu verschieben.",
        ),
        "search": (
            "Two highlighted matches in a sample design review transcript.",
            "Zwei hervorgehobene Treffer im Transkript einer Beispielbesprechung.",
        ),
        "inbox": (
            "Morgan’s lighting plan is marked Urgent and filed in Studio. The thread and reply field are open beside the inbox.",
            "Morgans Beleuchtungsplan ist als dringend markiert und in „Studio“ abgelegt. Neben dem Posteingang stehen der Nachrichtenverlauf und das Antwortfeld.",
        ),
        "review": (
            "The delivery review shows a reply to Morgan, Back to editing and a disabled Send now button.",
            "Die Versandprüfung zeigt die Antwort an Morgan, die Rückkehr zum Entwurf und die deaktivierte Schaltfläche „Send now“.",
        ),
    }[name][german]
    return f'''<figure><a href="{path}" title="{action}"><img src="{path}" width="{width}" height="{height}" alt="{escape(alt)}"></a>
<figcaption>{escape(label)}</figcaption></figure>'''


def write_page(
    output: Path,
    origin: str,
    language: str,
    key: str,
    notices: dict[str, tuple[str, ...]],
) -> None:
    folder = directory(language, key)
    target = output / folder
    target.mkdir(parents=True, exist_ok=True)
    prefix = "../" * folder.count("/")
    german = language == "de"
    other = "en" if german else "de"

    def link(locale: str, page: str = "") -> str:
        path = directory(locale, page)
        return "/" + path if origin else prefix + path + "index.html"

    def icon(product: str, size: int) -> str:
        return (
            f'<img src="{prefix}{product}.svg" alt="" width="{size}" height="{size}">'
        )

    def wordmark(service: str) -> str:
        return f'<span class="brand"><strong>N3</strong> {escape(service)}</span>'

    locale_name = "English" if german else "Deutsch"
    switch = f'<a class="lang" lang="{other}" hreflang="{other}" aria-label="{locale_name}" href="{link(other, key)}">{other.upper()}</a>'
    product_key = key.split("/")[0]
    github = VOICE_REPOSITORY if product_key == "voice" else ORGANIZATION
    footer = f'''<footer><a href="{github}" title="{"N3 Voice" if product_key == "voice" else "N3 Tools"}">GitHub <span aria-hidden="true">↗</span></a>
<a href="{link(language, "legal")}">{NOTICES["legal"][german]}</a>
<a href="{link(language, "privacy")}">{NOTICES["privacy"][german]}</a>{switch if not key else ""}</footer>'''
    header = ""
    if key:
        siblings = "".join(
            f'<a href="{link(language, item)}">{wordmark(item.title())}</a>'
            for item in PRODUCTS
            if item != product_key
        )
        header = f'''<header class="topline"><a class="home" href="{link(language)}">{icon("tools", 30)}{wordmark("Tools")}</a>
<nav>{siblings}{switch}</nav></header>'''

    heading, accent = SLOGANS[language]
    title = f"N3 Tools — {heading} {accent}"
    description = SITE_DESCRIPTION[language]
    schema = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "N3 Tools",
        "inLanguage": language,
    }
    if key in PRODUCTS:
        product = PRODUCTS[key][language]
        title = f"N3 {product.name} — {product.category}"
        description = product.description
        schema.update(
            {
                "@type": "SoftwareApplication",
                "name": "N3 " + product.name,
                "applicationCategory": "ProductivityApplication",
            }
        )
        if key == "voice":
            schema.update(
                {
                    "operatingSystem": "Windows 10, Windows 11",
                    "downloadUrl": RELEASE,
                    "sameAs": VOICE_REPOSITORY,
                    "alternateName": "Private Flow",
                    "license": f"{RELEASE_REPOSITORY}/blob/{VERSION}/LICENSE",
                }
            )
        if origin:
            schema["screenshot"] = [
                f"{origin}/{key}-{capture[0]}.png" for capture in CAPTIONS[key]
            ]
        links = "".join(product_link(label, url, bool(origin)) for label, url in product.links)
        actions = f'<div class="links">{links}</div>' if links else ""
        sections = []
        markdown = [f"**N3** {product.name} — {product.category}", product.status, description]
        markdown.extend(
            f"[{label}]({url})" for label, url in product.links if url.startswith("https://")
        )
        for index, (question, text) in enumerate(product.sections):
            extra = screenshot(key, 1, prefix, german) if index == 0 else ""
            opened = " open" if index == 0 else ""
            sections.append(
                f"<details{opened}><summary>{escape(question)}</summary><p>{escape(text)}</p>{extra}</details>"
            )
            markdown.append(f"## {question}\n\n{text}")
        if key in GUIDES:
            markdown.append(guides.render_markdown(GUIDES[key][language]))
        (target / "guide.md").write_text("\n\n".join(markdown) + "\n", encoding="utf-8")
        content = f"""<article><div class="heading">{icon(key, 50)}<div><h1>{wordmark(product.name)}</h1>
<p class="status">{escape(product.status)}</p></div></div>
<p class="lead">{escape(description)}</p>{actions}
{screenshot(key, 0, prefix, german)}{"".join(sections)}</article>"""
    elif key.endswith("/guide"):
        guide = GUIDES[product_key][language]
        product = PRODUCTS[product_key][language]
        title = f"{guide.title} · N3 {product.name}"
        description = guide.description
        schema.update({"@type": "TechArticle", "name": title})
        content = f"""<article class="guide"><div class="heading">{icon(product_key, 50)}<div><h1>{wordmark(product.name)} {guide.title}</h1>
<p class="status"><a href="{link(language, product_key)}">{"Zur Übersicht" if german else "Overview"}</a></p></div></div>
<p class="lead">{escape(guide.description)}</p>{guides.render_html(guide)}</article>"""
    elif key in NOTICES:
        heading = NOTICES[key][german]
        title = f"{heading} · N3 Tools"
        description = title
        schema.update({"@type": "WebPage", "name": title})
        paragraphs = "".join(
            f"<p>{escape(text).replace(chr(10), '<br>')}</p>" for text in notices[key]
        )
        if key == "privacy" and origin:
            label = "Datenschutzerklärung von GitHub" if german else "GitHub Privacy Statement"
            paragraphs += f'<p><a href="{HOST_PRIVACY}">{label}</a></p>'
        content = (
            f'<article><h1>{heading}</h1><div class="copy">{paragraphs}</div></article>'
        )
    else:
        entries = "".join(
            f'''<li><a class="entry" href="{link(language, slug)}">{icon(slug, 39)}
<span>{wordmark(slug.title())}<small>{DIRECTORY[language][slug]}</small></span>{ARROW}</a></li>'''
            for slug in PRODUCTS
        )
        content = f"""<header class="identity">{icon("tools", 53)}<div><h1>{wordmark("Tools")}</h1>
<p class="tagline">{heading} <b>{accent}</b></p>{creator_credit(language)}</div></header>
<nav aria-label="Apps"><ul class="directory">{entries}</ul></nav>"""
        schema["creator"] = {
            "@type": "Person",
            "name": CREATOR_NAME,
            "sameAs": [CREATOR_LINKEDIN],
        }

    schema["description"] = description
    metadata = '<meta name="robots" content="noindex,nofollow">'
    if origin:
        schema["url"] = current = origin + "/" + folder
        metadata = f'<link rel="canonical" href="{current}">'
        for locale in LANGUAGES:
            metadata += f'<link rel="alternate" hreflang="{locale}" href="{origin}/{directory(locale, key)}">'
        metadata += f'<link rel="alternate" hreflang="x-default" href="{origin}/{directory("en", key)}">'
    if key in PRODUCTS:
        metadata += '<link rel="alternate" type="text/markdown" href="guide.md">'
    app_icon = product_key if product_key in PRODUCTS else "tools"
    page = f'''<!doctype html>
<html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description)}">{metadata}
<meta name="referrer" content="no-referrer"><meta name="theme-color" content="#0c0b0a">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
<link rel="stylesheet" href="{prefix}style.css"><link rel="icon" href="{prefix}{app_icon}-icon.svg"></head>
<body><main class="{"page" if key else "index"}">{header}{content}{footer}</main></body></html>'''
    (target / "index.html").write_text(page, encoding="utf-8")


def notice_copy(notices: Path | None, language: str) -> dict[str, tuple[str, ...]]:
    if notices is None:
        return PREVIEW_COPY[language]
    result = {}
    for key in NOTICES:
        path = notices / language / f"{key}.txt"
        text = path.read_text(encoding="utf-8-sig").strip()
        if not text:
            raise ValueError(f"Empty notice: {path}")
        result[key] = tuple(text.split("\n\n"))
    return result


def build(origin: str, notices: Path | None = None) -> None:
    if origin and not notices:
        raise ValueError(
            "Supply the confirmed English and German legal and privacy notices with --notices."
        )
    copy = {language: notice_copy(notices, language) for language in LANGUAGES}
    output = ROOT / ("docs" if origin else "preview")
    urls = []
    guide_links = [
        "**N3** Tools",
        SITE_DESCRIPTION["en"],
        f"[**N3** Voice releases]({RELEASE})",
        "**N3** Mail is in private testing.",
    ]
    with tempfile.TemporaryDirectory(dir=ROOT) as folder:
        stage = Path(folder) / "new"
        stage.mkdir()
        for language in LANGUAGES:
            for key in ("", *PRODUCTS, *(f"{name}/guide" for name in GUIDES), *NOTICES):
                write_page(stage, origin, language, key, copy[language])
                path = directory(language, key)
                urls.append(origin + "/" + path)
                if key in PRODUCTS:
                    guide = (origin + "/" if origin else "") + path + "guide.md"
                    guide_links.append(
                        f"[{language} · {PRODUCTS[key][language].category}]({guide})"
                    )
        assets = ["inter-LICENSE.txt"]
        font = "inter-latin.woff2"
        if origin:
            assets.extend(("style.css", font))
        else:
            # Browsers can block a neighbouring font file when opening the preview from disk.
            css = (ROOT / "style.css").read_text(encoding="utf-8")
            data = base64.b64encode((ROOT / font).read_bytes()).decode("ascii")
            (stage / "style.css").write_text(
                css.replace(font, "data:font/woff2;base64," + data), encoding="utf-8"
            )
        for name in ("tools", *PRODUCTS):
            assets.extend((f"{name}.svg", f"{name}-icon.svg"))
        for key, captures in CAPTIONS.items():
            assets.extend(f"{key}-{capture[0]}.png" for capture in captures)
        for asset in assets:
            shutil.copyfile(ROOT / asset, stage / asset)
        (stage / "llms.txt").write_text(
            "\n\n".join(guide_links) + "\n", encoding="utf-8"
        )
        robots = "User-agent: *\nDisallow: /\n"
        if origin:
            robots = f"User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n"
            sitemap = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            sitemap += (
                "".join(f"<url><loc>{url}</loc></url>" for url in urls) + "</urlset>"
            )
            (stage / "sitemap.xml").write_text(sitemap, encoding="utf-8")
        (stage / "robots.txt").write_text(robots, encoding="utf-8")
        if origin:
            (stage / ".nojekyll").touch()
        prefix = "/" if origin else ""
        home = "/" if origin else "index.html"
        german = "/de/" if origin else "de/index.html"
        (stage / "404.html").write_text(
            f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 · N3 Tools</title><link rel="stylesheet" href="{prefix}style.css"><meta name="robots" content="noindex"><meta name="referrer" content="no-referrer"></head>
<body><main class="index"><h1>404 · <span class="brand"><strong>N3</strong> Tools</span></h1><p class="lead">Page not found. <span lang="de">Seite nicht gefunden.</span></p>
<div class="links"><a href="{home}">Home</a><a href="{german}" lang="de">Startseite</a></div>
<footer><a href="{prefix}legal/{"" if origin else "index.html"}">Legal notice</a><a href="{prefix}privacy/{"" if origin else "index.html"}">Privacy</a></footer>
</main></body></html>''',
            encoding="utf-8",
        )
        if origin:
            # GitHub Pages does not process a custom _headers file.
            policy = """<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'">"""
            for page in stage.rglob("*.html"):
                html = page.read_text(encoding="utf-8")
                page.write_text(html.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + policy), encoding="utf-8")
        # Replace only the generator's output directory after a complete build.
        if output.is_symlink() or output.resolve().parent != ROOT:
            raise ValueError("The output must be a local directory inside the site.")
        previous = Path(folder) / "old"
        if output.exists():
            output.rename(previous)
        try:
            stage.rename(output)
        except OSError:
            if previous.exists():
                previous.rename(output)
            raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--origin", default="", help="HTTPS origin to generate indexable pages in docs/"
    )
    parser.add_argument(
        "--notices",
        type=Path,
        help="Directory with en/ and de/ subfolders containing legal.txt and privacy.txt",
    )
    args = parser.parse_args()
    if args.origin and not re.fullmatch(
        r"https://(?:[a-z0-9][a-z0-9-]*\.)+[a-z]{2,63}", args.origin
    ):
        parser.error("Use an HTTPS domain without a path or trailing slash.")
    if args.origin and not args.notices:
        parser.error("Provide reviewed notices with --notices for a public build.")
    build(args.origin, args.notices)
