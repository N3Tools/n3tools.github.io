"""Fail when docs/ is out of date, an internal link is broken or a language lacks a page."""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urljoin

import build

ORIGIN = "https://n3tools.github.io"
DOCS = build.ROOT / "docs"


class Page(HTMLParser):
    def __init__(self, path: Path) -> None:
        super().__init__()
        self.links: list[str] = []
        self.anchors: set[str] = set()
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if value and name in ("href", "src"):
                self.links.append(value)
            elif value and name == "id":
                self.anchors.add(value)


def contents() -> dict[str, bytes]:
    return {
        path.relative_to(DOCS).as_posix(): path.read_bytes().replace(b"\r\n", b"\n")
        for path in DOCS.rglob("*")
        if path.is_file()
    }


def main() -> int:
    committed = contents()
    build.build(ORIGIN, build.ROOT / "notices")
    built = contents()
    problems = [
        f"docs/{name} is out of date. Run build.py and commit docs/."
        for name in sorted(committed.keys() | built.keys())
        if committed.get(name) != built.get(name)
    ]
    pages = {path: Page(path) for path in DOCS.rglob("*.html")}
    for path, page in pages.items():
        name = path.relative_to(DOCS).as_posix()
        address = f"{ORIGIN}/{name.removesuffix('index.html')}"
        for link in page.links:
            target, anchor = urldefrag(urljoin(address, link))
            if not target.startswith(ORIGIN):
                continue
            file = DOCS / target.removeprefix(ORIGIN).lstrip("/")
            if file.is_dir():
                file /= "index.html"
            if not file.is_file():
                problems.append(f"docs/{name} links to a missing page: {link}")
            elif anchor and anchor not in pages[file].anchors:
                problems.append(f"docs/{name} links to a missing section: {link}")
    for key, guide in build.GUIDES.items():
        anchors = {language: [s.anchor for s in guide[language].sections] for language in guide}
        if set(anchors) != set(build.LANGUAGES) or anchors["en"] != anchors["de"]:
            problems.append(f"The {key} guide has different sections in each language.")
    print("\n".join(problems) or f"{len(pages)} pages checked.")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
