# **N3** Tools

[English](https://n3tools.github.io/) · [Deutsch](https://n3tools.github.io/de/)

Run `python build.py` with Python 3.10 or later to open a local copy from `preview/index.html`. The preview contains sample notices and excludes search indexing.

To publish changes, check the text in `notices/en` and `notices/de`, then run

```sh
python build.py --origin https://n3tools.github.io --notices notices
```

Product text is in `build.py`. The guides are in `guides.py`, which writes both the page and its Markdown version. Describe the released app, and check every label against the version set in `build.py`.

Run `python -B check.py` before committing. It rebuilds `docs/` and reports outdated files, broken internal links and missing translations.

Commit the source changes and the generated `docs/` directory together. GitHub Pages publishes `docs/` from `main`. To restore a previous version, revert the corresponding change and verify both languages after Pages deploys.
