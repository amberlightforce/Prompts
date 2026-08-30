#!/usr/bin/env python3
"""Save personal markdown copies of Magic Story articles from magic.wizards.com.

The saved files are for your own personal archive only — the stories are
copyrighted by Wizards of the Coast, so don't redistribute the output.

Usage:
    pip install requests beautifulsoup4 markdownify

    # One or more story URLs:
    python tools/archive_story.py <story-url> [<story-url> ...]

    # Or a file with one URL per line (blank lines and # comments ignored):
    python tools/archive_story.py --list strixhaven/stories.txt --out strixhaven/archive
"""

import argparse
import json
import re
import sys
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify

USER_AGENT = "personal-story-archiver/1.0 (personal backup of freely published articles)"


def extract_metadata(soup):
    """Pull title, author, and publish date from JSON-LD / og: meta tags."""
    meta = {"title": None, "author": None, "date": None}

    for tag in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(tag.string or "")
        except (json.JSONDecodeError, TypeError):
            continue
        for node in data if isinstance(data, list) else [data]:
            if not isinstance(node, dict):
                continue
            meta["title"] = meta["title"] or node.get("headline")
            meta["date"] = meta["date"] or node.get("datePublished")
            author = node.get("author")
            if author and not meta["author"]:
                if isinstance(author, list):
                    author = author[0]
                if isinstance(author, dict):
                    author = author.get("name")
                meta["author"] = author

    if not meta["title"]:
        og = soup.find("meta", property="og:title")
        if og:
            meta["title"] = og.get("content")
    if not meta["title"] and soup.title:
        meta["title"] = soup.title.get_text(strip=True)

    if meta["date"]:
        meta["date"] = meta["date"][:10]  # keep YYYY-MM-DD
    return meta


def article_to_markdown(html):
    soup = BeautifulSoup(html, "html.parser")
    meta = extract_metadata(soup)

    body = soup.find(class_="article-body")
    if body is None:
        raise ValueError("no .article-body element found — page layout may have changed")

    for tag in body.find_all(["script", "style", "iframe", "noscript"]):
        tag.decompose()

    text = markdownify(str(body), heading_style="ATX")
    text = re.sub(r"\n{3,}", "\n\n", text).strip()

    front = ["---"]
    for key in ("title", "author", "date"):
        if meta[key]:
            front.append(f'{key}: "{meta[key]}"')
    front.append("---")
    return meta, "\n".join(front) + "\n\n" + text + "\n"


def slug_from_url(url):
    return url.rstrip("/").rsplit("/", 1)[-1] or "story"


def archive(url, out_dir):
    resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=30)
    resp.raise_for_status()
    meta, markdown = article_to_markdown(resp.text)

    out_path = out_dir / f"{slug_from_url(url)}.md"
    out_path.write_text(markdown, encoding="utf-8")
    print(f"saved: {out_path}  ({meta['title'] or 'untitled'})")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("urls", nargs="*", help="story URLs to archive")
    parser.add_argument("--list", dest="list_file", help="file with one URL per line")
    parser.add_argument("--out", default=".", help="output directory (default: current)")
    args = parser.parse_args()

    urls = list(args.urls)
    if args.list_file:
        for line in Path(args.list_file).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                urls.append(line)
    if not urls:
        parser.error("no URLs given (pass URLs or --list <file>)")

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    failures = 0
    for i, url in enumerate(urls):
        if i:
            time.sleep(1)  # be polite to the site
        try:
            archive(url, out_dir)
        except Exception as exc:
            failures += 1
            print(f"FAILED: {url}\n  {exc}", file=sys.stderr)

    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
