#!/usr/bin/env python3
"""Build only Simple List support pages; privacy and other products stay untouched."""
import argparse
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://wecanseeallwind.github.io/simple-list-support/"
LANGUAGES = {
    "ko": "한국어", "en": "English", "ja": "日本語", "de": "Deutsch",
    "fr": "Français", "es": "Español", "it": "Italiano", "nl": "Nederlands",
    "pl": "Polski", "pt-PT": "Português (Portugal)",
}


def route(language):
    return "index.html" if language == "en" else f"{language}/index.html"


def render(language, content):
    ui = content["ui"]
    prefix = "" if language == "en" else "../"
    privacy = "privacy.html" if language in ("en", "ko", "ja") else "../privacy.html"
    e = escape
    alternate = "\n".join(
        f'<link rel="alternate" hreflang="{code}" href="{BASE_URL}{route(code)}">'
        for code in LANGUAGES
    )
    languages = "\n".join(
        f'<a href="{prefix}{route(code)}" lang="{code}" hreflang="{code}"'
        + (' aria-current="true"' if code == language else '')
        + f'>{e(name)}</a>'
        for code, name in LANGUAGES.items()
    )
    language_options = "\n".join(
        f'<option value="{prefix}{route(code)}" lang="{code}"'
        + (' selected' if code == language else '')
        + f'>{e(name)}</option>'
        for code, name in LANGUAGES.items()
    )
    contents = "\n".join(
        f'<a href="#{section["id"]}">{e(section["title"])}</a>'
        for section in content["sections"]
    )
    sections = []
    for section in content["sections"]:
        paragraphs = "\n".join(f'<p>{e(p)}</p>' for p in section["paragraphs"])
        if "appleGuide" in section:
            paragraphs += ('\n<p><a href="https://support.apple.com/guide/iphone/'
                           'share-purchases-iph4cd8953e2/ios">'
                           + e(section["appleGuide"]) + '</a></p>')
        sections.append(f'<section aria-labelledby="{section["id"]}">\n'
                        f'<h2 id="{section["id"]}">{e(section["title"])}</h2>\n'
                        f'{paragraphs}\n</section>')
    options = "".join(
        f'<option value="{value}">{e(label)}</option>'
        for value, label in zip(("system", "light", "dark"), ui["themes"])
    )
    body = "\n".join(sections)
    return f'''<!doctype html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(ui["title"])} · Simple List</title>
<link rel="canonical" href="{BASE_URL}{route(language)}">
{alternate}
<link rel="alternate" hreflang="x-default" href="{BASE_URL}">
<link rel="stylesheet" href="{prefix}styles.css">
<link rel="stylesheet" href="{prefix}support.css">
<script src="{prefix}theme.js" defer></script>
<script src="{prefix}support-language.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{e(ui["skip"])}</a>
<header>
<a class="brand" href="index.html">Simple List</a>
<nav aria-label="Simple List"><a href="index.html" aria-current="page">{e(ui["title"])}</a><a href="{privacy}">{e(ui["privacy"])}</a></nav>
<div class="language-picker" hidden>
<label for="support-language">{e(ui["language"])}</label>
<span class="language-select">
<select id="support-language" aria-label="{e(ui["language"])}">
{language_options}
</select>
<svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="m4 6 4 4 4-4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
</span>
</div>
<noscript><nav class="languages" aria-label="{e(ui["language"])}">
{languages}
</nav></noscript>
</header>
<main id="main" tabindex="-1">
<h1>{e(ui["title"])}</h1>
<p class="intro">{e(ui["intro"])}</p>
<a class="contact" href="mailto:whitewind.flows@gmail.com?subject=Simple%20List">{e(ui["contact"])}</a>
<p class="email">whitewind.flows@gmail.com</p>
<p class="muted">{e(ui["contactHint"])}</p>
<nav class="contents" aria-label="{e(ui["contents"])}">
{contents}
</nav>
{body}
</main>
<footer>
<p>{e(ui["author"])}</p>
<label>{e(ui["appearance"])}<select aria-label="{e(ui["appearance"])}" id="theme">{options}</select></label>
</footer>
</body>
</html>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check committed HTML matches content")
    args = parser.parse_args()
    outputs = {}
    expected = None
    for language in LANGUAGES:
        content = json.loads((ROOT / "content" / f"{language}.json").read_text(encoding="utf-8"))
        ids = [s["id"] for s in content["sections"]]
        if expected is None:
            expected = ids
        if ids != expected or len(ids) != len(set(ids)):
            raise ValueError(f"Section mismatch: {language}")
        outputs[ROOT / route(language)] = render(language, content)
    mismatches = []
    for path, html in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == html:
            continue
        if args.check:
            mismatches.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(html, encoding="utf-8")
    if mismatches:
        parser.exit(1, "Out of date: " + ", ".join(mismatches) + "\n")
    print(f"{'Checked' if args.check else 'Built'} {len(outputs)} support pages")


if __name__ == "__main__":
    main()
