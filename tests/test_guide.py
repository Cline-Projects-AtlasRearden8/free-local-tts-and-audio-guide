"""Automated offline tests for the Free Local TTS and Audio Cleanup Guide.

These tests verify structure, content, working local links, and license/copyright
details without requiring an internet connection or any external services.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = ROOT / "site"

DOC_FILES = [
    "01-getting-started.md",
    "02-piper-tts.md",
    "03-espeak-ng.md",
    "04-audio-cleanup.md",
]

HTML_FILES = [
    "index.html",
    "piper.html",
    "espeak.html",
    "cleanup.html",
]

PLACEHOLDER_PATTERNS = [
    re.compile(r"TODO", re.IGNORECASE),
    re.compile(r"PLACEHOLDER", re.IGNORECASE),
    re.compile(r"Lorem ipsum", re.IGNORECASE),
    re.compile(r"\\{\\{.*\\}\\}"),
    re.compile(r"<insert.*>", re.IGNORECASE),
]

VOID_TAGS = {"br", "hr", "img", "meta", "link", "input", "source", "track", "wbr"}
TAG_RE = re.compile(r"<\s*/?\s*([A-Za-z][A-Za-z0-9]*)\b[^>]*>")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# Structure tests
# ---------------------------------------------------------------------------

def test_readme_exists():
    assert (ROOT / "README.md").is_file(), "README.md is missing"


def test_license_exists():
    assert (ROOT / "LICENSE").is_file(), "LICENSE is missing"


def test_docs_exist():
    for name in DOC_FILES:
        assert (DOCS / name).is_file(), f"Missing doc: {name}"


def test_site_files_exist():
    for name in HTML_FILES:
        assert (SITE / name).is_file(), f"Missing site file: {name}"
    assert (SITE / "assets" / "style.css").is_file(), "Missing site stylesheet"


# ---------------------------------------------------------------------------
# Content tests
# ---------------------------------------------------------------------------

def test_docs_word_count():
    total = 0
    for name in DOC_FILES:
        text = read(DOCS / name)
        total += len(text.split())
    assert total >= 3000, f"Docs contain only {total} words; need at least 3000"


def test_readme_has_usage_section():
    text = read(ROOT / "README.md")
    assert re.search(r"^## Usage", text, re.MULTILINE), "README is missing a Usage section"


def test_readme_credits_asdale():
    text = read(ROOT / "README.md")
    assert "Asdale Dynamics, LLC" in text, "README does not credit Asdale Dynamics, LLC"


def test_license_copyright_line():
    text = read(ROOT / "LICENSE")
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text, (
        "LICENSE is missing the exact copyright line"
    )


def test_no_stubs_or_placeholders():
    """All project text files must be complete, with no stubs or placeholder content."""
    checked = []
    for folder in (DOCS, SITE, ROOT):
        for path in folder.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".html", ".css", ".txt"}:
                checked.append(path)
                text = read(path)
                for pattern in PLACEHOLDER_PATTERNS:
                    assert not pattern.search(text), (
                        f"Placeholder/stub found in {path.relative_to(ROOT)}"
                    )
    assert checked, "No text files were checked"


# ---------------------------------------------------------------------------
# Link tests
# ---------------------------------------------------------------------------

def test_doc_links_resolve():
    """Relative links between Markdown docs must point to existing files."""
    link_re = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
    for name in DOC_FILES:
        text = read(DOCS / name)
        for _label, target in link_re.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue  # external links are not checked offline
            target_path = (DOCS / target).resolve()
            assert target_path.is_file(), (
                f"Broken link in {name}: {target} does not exist"
            )


def test_html_links_resolve():
    """Relative links in HTML files must point to existing site files."""
    link_re = re.compile(r'href=["\']([^"\']+)["\']')
    for name in HTML_FILES:
        text = read(SITE / name)
        for target in link_re.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            target_path = (SITE / target).resolve()
            assert target_path.is_file(), (
                f"Broken link in {name}: {target} does not exist"
            )


# ---------------------------------------------------------------------------
# Deeper content and markup tests
# ---------------------------------------------------------------------------

def test_each_doc_min_words():
    """Every doc is substantive, not a stub."""
    for name in DOC_FILES:
        text = read(DOCS / name)
        count = len(text.split())
        assert count >= 400, f"{name} contains only {count} words; need at least 400"


def test_docs_have_titles_and_platforms():
    """Every doc has an h1 title and covers both Linux and Windows."""
    for name in DOC_FILES:
        text = read(DOCS / name)
        assert re.search(r"^#\s+.+", text, re.MULTILINE), f"{name} is missing an h1 title"
        assert "Linux" in text, f"{name} does not mention Linux"
        assert "Windows" in text, f"{name} does not mention Windows"
        assert re.search(r"```", text), f"{name} contains no copy-paste commands"


def test_html_pages_have_required_structure():
    """Every site page has a title, heading, nav, footer, and Asdale credit."""
    for name in HTML_FILES:
        text = read(SITE / name)
        assert re.search(r"<title>.+</title>", text), f"{name} is missing a <title>"
        assert re.search(r"<h1", text), f"{name} is missing an <h1>"
        assert re.search(r"<nav", text), f"{name} is missing a <nav>"
        assert re.search(r"<footer", text), f"{name} is missing a <footer>"
        assert "Asdale Dynamics, LLC" in text, f"{name} does not credit Asdale Dynamics, LLC"
        assert "MIT License" in text, f"{name} does not mention the MIT License"


def test_html_tags_balanced():
    """Opening and closing tags match in every site page."""
    for name in HTML_FILES:
        text = read(SITE / name)
        text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
        stack = []
        for match in TAG_RE.finditer(text):
            tag = match.group(1).lower()
            is_closing = match.group(0).startswith("</")
            if tag in VOID_TAGS:
                continue
            if is_closing:
                if not stack or stack[-1] != tag:
                    raise AssertionError(
                        f"Unmatched closing tag </{tag}> in {name}"
                    )
                stack.pop()
            else:
                stack.append(tag)
        assert not stack, f"Unclosed tags in {name}: {stack}"


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__]))