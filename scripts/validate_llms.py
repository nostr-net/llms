#!/usr/bin/env python3
"""Generate and validate the Nostr llms.txt index and bundle."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "llms.txt"
BUNDLE = ROOT / "llms-full.txt"
FORBIDDEN = (
    "".join(("bit", "stonks")),
    "".join(("code", "pnx")),
)
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
H1_RE = re.compile(r"^# [^#].+", re.M)
FENCE_RE = re.compile(r"^```", re.M)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_index(text: str) -> list[tuple[str, str]]:
    if not text.startswith("# "):
        raise SystemExit("llms.txt must start with an H1 title")
    if "\n> " not in text:
        raise SystemExit("llms.txt must include a blockquote summary")

    links: list[tuple[str, str]] = []
    in_section = False
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("## "):
            in_section = True
            continue
        if not in_section or not line.startswith("- "):
            continue
        match = LINK_RE.search(line)
        if not match:
            raise SystemExit(f"index list item is missing a markdown link: {line}")
        links.append((match.group(1), match.group(2)))
    if not links:
        raise SystemExit("llms.txt has no section links")
    return links


def local_path(url: str) -> Path | None:
    if url.startswith(("http://", "https://")):
        return None
    return (ROOT / url).resolve()


def check_markdown(path: Path, text: str) -> list[str]:
    errors: list[str] = []
    if path.name != "llms-full.txt" and not H1_RE.search(text):
        errors.append(f"{path.relative_to(ROOT)}: missing H1 heading")
    if len(FENCE_RE.findall(text)) % 2:
        errors.append(f"{path.relative_to(ROOT)}: unclosed fenced code block")
    lowered = text.lower()
    for word in FORBIDDEN:
        if word in lowered:
            errors.append(f"{path.relative_to(ROOT)}: contains forbidden token")
    return errors


def render_bundle(links: list[tuple[str, str]]) -> str:
    parts = [
        "# Nostr llms-full.txt",
        "",
        "Concatenated Nostr guides for agents that want the full collection in one file.",
        "The canonical table of contents is llms.txt.",
        "",
    ]
    for title, url in links:
        path = local_path(url)
        if path is None or path.name == "llms-full.txt":
            continue
        parts.append(f"<!-- source: {url} -->")
        parts.append("")
        parts.append(read(path).rstrip())
        parts.append("")
    return "\n".join(parts).rstrip() + "\n"


def validate(write: bool) -> int:
    errors: list[str] = []
    index_text = read(INDEX)
    errors.extend(check_markdown(INDEX, index_text))
    links = parse_index(index_text)

    seen: set[str] = set()
    for _title, url in links:
        if url in seen:
            errors.append(f"duplicate index link: {url}")
        seen.add(url)
        path = local_path(url)
        if path is None:
            continue
        if not str(path).startswith(str(ROOT)):
            errors.append(f"index link escapes repository: {url}")
            continue
        if not path.is_file():
            if write and path.name == "llms-full.txt":
                continue
            errors.append(f"missing linked file: {url}")
            continue
        if path.suffix not in {".txt", ".md"}:
            errors.append(f"linked file must be markdown or text: {url}")
            continue
        errors.extend(check_markdown(path, read(path)))

    expected = render_bundle(links)
    if write:
        BUNDLE.write_text(expected, encoding="utf-8")
    if not BUNDLE.is_file():
        errors.append("llms-full.txt is missing; run scripts/validate_llms.py --write")
    elif read(BUNDLE) != expected:
        errors.append("llms-full.txt is stale; run scripts/validate_llms.py --write")
    else:
        errors.extend(check_markdown(BUNDLE, read(BUNDLE)))

    readme = ROOT / "README.md"
    if readme.is_file():
        errors.extend(check_markdown(readme, read(readme)))

    if errors:
        print("llms.txt validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"validated {len(links)} index links and llms-full.txt")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate llms-full.txt")
    args = parser.parse_args()
    return validate(write=args.write)


if __name__ == "__main__":
    sys.exit(main())
