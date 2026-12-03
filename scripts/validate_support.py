#!/usr/bin/env python3
"""Validate support coverage, static links and preservation of existing pages."""
import argparse
import hashlib
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import urlopen

from build_support import BASE_URL, LANGUAGES, ROOT, render, route


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.elements = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def attrs(self, tag):
        return [attrs for name, attrs in self.elements if name == tag]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app-root", type=Path, help="Read-only comparison with app language sources")
    parser.add_argument("--preview-url", help="Local preview base including /simple-list-support/")
    args = parser.parse_args()
    result = {"languages": list(LANGUAGES), "pages": [], "sourceComparison": None}
    requested = set()
    for language in LANGUAGES:
        path = ROOT / route(language)
        text = path.read_text(encoding="utf-8")
        content = json.loads((ROOT / "content" / f"{language}.json").read_text(encoding="utf-8"))
        assert text == render(language, content), f"Generated HTML differs: {path}"
        page = Page(text)
        assert page.attrs("html")[0]["lang"] == language
        ids = [attrs["id"] for _, attrs in page.elements if "id" in attrs]
        assert len(ids) == len(set(ids)), f"Duplicate IDs: {language}"
        section_ids = [attrs["aria-labelledby"] for attrs in page.attrs("section")]
        assert section_ids == [s["id"] for s in content["sections"]]
        assert len(section_ids) == 17 and "family-sharing" in section_ids
        nav_links = [attrs for attrs in page.attrs("a") if "hreflang" in attrs]
        assert [a["hreflang"] for a in nav_links] == list(LANGUAGES)
        assert [a["lang"] for a in nav_links if a.get("aria-current")] == [language]
        assert len(content["ui"]["themes"]) == 3
        for link, target_language in zip(nav_links, LANGUAGES):
            assert urljoin(BASE_URL + route(language), link["href"]) == BASE_URL + route(target_language)
        language_options = [a for a in page.attrs("option") if "lang" in a]
        assert [a["lang"] for a in language_options] == list(LANGUAGES)
        assert [a["lang"] for a in language_options if "selected" in a] == [language]
        for option, target_language in zip(language_options, LANGUAGES):
            assert urljoin(BASE_URL + route(language), option["value"]) == BASE_URL + route(target_language)
        anchors = page.attrs("a")
        emails = [a["href"] for a in anchors if a["href"].startswith("mailto:")]
        assert emails == ["mailto:whitewind.flows@gmail.com?subject=Simple%20List"]
        local_count = 0
        for tag, attrs in page.elements:
            for attribute in ("href", "src"):
                if attribute not in attrs:
                    continue
                href = attrs[attribute]
                if urlsplit(href).scheme:
                    continue
                absolute = urljoin(BASE_URL + route(language), href)
                parsed = urlsplit(absolute)
                assert parsed.path.startswith("/simple-list-support/"), f"Escapes Pages path: {href}"
                relative = unquote(parsed.path[len("/simple-list-support/"):])
                target = ROOT / relative
                assert target.is_file(), f"Missing target: {path}: {href}"
                if parsed.fragment:
                    target_page = page if target == path else Page(target.read_text(encoding="utf-8"))
                    assert any(a.get("id") == parsed.fragment for _, a in target_page.elements)
                requested.add(relative)
                local_count += 1
        result["pages"].append({"language": language, "sections": len(section_ids),
                                "languageLinks": len(nav_links), "localLinksAndAssets": local_count,
                                "sha256": hashlib.sha256(text.encode()).hexdigest()})
    # Existing legal pages, invitation handling and the other product are protected.
    protected = []
    tracked = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", "HEAD"], cwd=ROOT, text=True).splitlines()
    for name in tracked:
        if not (name.startswith(("invite/", "simple-keyboard/")) or name in
                {"privacy.html", "ko/privacy.html", "ja/privacy.html", "styles.css", "theme.js"}):
            continue
        original = subprocess.check_output(["git", "show", f"HEAD:{name}"], cwd=ROOT)
        assert (ROOT / name).read_bytes() == original, f"Protected file changed: {name}"
        protected.append(name)
    result["protectedExistingFiles"] = protected
    if args.app_root:
        app = args.app_root
        swift = (app / "HomeBoard/Shared/AppLanguageSupport.swift").read_text()
        source = re.search(r"static let identifiers = \[(.*?)\]", swift).group(1)
        identifiers = re.findall(r'"([^"]+)"', source)
        catalog = json.loads((app / "HomeBoard/Resources/Localizable.xcstrings").read_text())
        catalog_locales = {locale for item in catalog["strings"].values() for locale in item.get("localizations", {})}
        project = (app / "HomeBoard.xcodeproj/project.pbxproj").read_text()
        regions_text = re.search(r"knownRegions = \((.*?)\);", project, re.S).group(1)
        regions = {line.strip().rstrip(",").strip('"') for line in regions_text.splitlines() if line.strip()} - {"Base"}
        assert list(LANGUAGES) == identifiers, "App language selector differs"
        assert set(LANGUAGES) == catalog_locales == regions, "Catalog or project regions differ"
        result["sourceComparison"] = {"appIdentifiers": identifiers, "catalogLocales": sorted(catalog_locales),
                                      "projectRegions": sorted(regions)}
    if args.preview_url:
        http = []
        for relative in sorted(requested):
            with urlopen(urljoin(args.preview_url, relative), timeout=10) as response:
                assert response.status == 200
                http.append({"path": relative, "status": response.status})
        result["previewHTTP"] = http
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
