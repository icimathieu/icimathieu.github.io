#!/usr/bin/env python3
"""Sauvegarde locale des articles externes listés dans content/_archives/.

Pour chaque fiche `archive_type: article` (FR) :
- télécharge la page en ligne -> _sauvegardes/archives/<fiche>.live.html ;
- cherche sur la Wayback Machine (archive.org) la copie la plus récente SANS spam injecté
  (le WordPress de L'Ouvreuse est piraté depuis ~mars 2026 : liens cachés vers des sites
  douteux) -> _sauvegardes/archives/<fiche>.html, et en extrait le texte -> <fiche>.md ;
- inscrit cette copie saine dans le front matter des fiches FR et EN (`wayback_url:`),
  affichée sur /archives/.

`_sauvegardes/` est gitignoré : les copies restent sur cette machine.
À lancer à la main : python3 scripts/backup_archives.py
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_sauvegardes/archives"
UA = "Mozilla/5.0 (site-perso backup)"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def front_matter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    _, fm, body = text.split("---", 2)
    data = {}
    for line in fm.strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"')
    return data, text


SPAM = re.compile(r"(?i)bokep|gacor|togel|judi online|casino|viagra|"
                  r"display:\s*none;?\"?>\s*<a href=\"https?://(?!louvreuse)")


def is_spammed(html: str) -> bool:
    return bool(SPAM.search(html))


class ArticleText(HTMLParser):
    """Texte du premier bloc `entry-content` (WordPress), paragraphes et intertitres."""
    BLOCKS = {"p", "h1", "h2", "h3", "h4", "li", "blockquote"}

    def __init__(self):
        super().__init__()
        self.depth = 0          # profondeur dans le bloc d'article (0 = dehors)
        self.done = False
        self.buf: list[str] = []
        self.parts: list[str] = []
        self.tag_stack: list[str] = []
        self.hidden: list[bool] = []

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class") or ""
        if self.depth == 0 and not self.done and tag == "div" and "entry-content" in cls.split():
            self.depth = 1
            return
        if self.depth:
            if tag not in ("br", "img", "hr", "input", "meta", "link"):
                self.depth += 1
                hidden = "display:none" in (dict(attrs).get("style") or "").replace(" ", "")
                self.hidden.append(hidden)
            self.tag_stack.append(tag)
            if tag == "br":
                self.buf.append("\n")

    def handle_endtag(self, tag):
        if not self.depth:
            return
        if tag in self.BLOCKS:
            text = re.sub(r"[ \t]+", " ", "".join(self.buf)).strip()
            if text:
                prefix = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### ",
                          "li": "- ", "blockquote": "> "}.get(tag, "")
                self.parts.append(prefix + text)
            self.buf = []
        if self.hidden:
            self.hidden.pop()
        self.depth -= 1
        if self.depth == 0:
            self.done = True

    def handle_data(self, data):
        if self.depth and not any(self.hidden):
            self.buf.append(data)


def clean_snapshot(url: str) -> tuple[str, str] | None:
    """(URL Wayback, HTML) de la copie la plus récente sans spam, ou None."""
    cdx = "https://web.archive.org/cdx/search/cdx?" + urllib.parse.urlencode(
        {"url": url, "output": "json", "filter": "statuscode:200", "fl": "timestamp"})
    stamps = [row[0] for row in json.loads(get(cdx))[1:]]
    for ts in reversed(stamps):
        html = get(f"https://web.archive.org/web/{ts}id_/{url}").decode("utf-8", "replace")
        if not is_spammed(html):
            return f"https://web.archive.org/web/{ts}/{url}", html
    return None


def set_field(path: Path, key: str, value: str) -> None:
    text = path.read_text(encoding="utf-8")
    head, fm, body = text.split("---", 2)
    lines = [l for l in fm.strip("\n").splitlines() if not l.startswith(f"{key}:")]
    lines.append(f"{key}: {value}")
    path.write_text(f"---\n" + "\n".join(lines) + "\n---" + body, encoding="utf-8")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    ok = True
    for fr in sorted((ROOT / "content/_archives/fr").glob("*.md")):
        meta, _ = front_matter(fr)
        if meta.get("archive_type") != "article":
            continue
        url = meta["external_url"]
        try:
            live = get(url).decode("utf-8", "replace")
            (OUT / f"{fr.stem}.live.html").write_text(live, encoding="utf-8")
            status = "⚠ spam injecté" if is_spammed(live) else "sain"
            print(f"• {fr.stem} : en ligne ({status})")
        except Exception as exc:
            live, status = None, "hors ligne"
            print(f"• {fr.stem} : en ligne indisponible ({exc})", file=sys.stderr)
        try:
            snap = clean_snapshot(url)
        except Exception as exc:
            snap = None
            print(f"  Wayback indisponible ({exc})", file=sys.stderr)
        if snap:
            wb, html = snap
        elif live and status == "sain":
            wb, html = None, live
        else:
            ok = False
            print(f"  ✗ aucune copie saine : https://web.archive.org/save/{url}", file=sys.stderr)
            continue
        (OUT / f"{fr.stem}.html").write_text(html, encoding="utf-8")
        parser = ArticleText()
        parser.feed(html)
        body = "\n\n".join(parser.parts)
        (OUT / f"{fr.stem}.md").write_text(
            f"# {meta.get('title')}\n\n- Date : {meta.get('date')}\n- Source : {url}\n"
            f"- Copie : {wb or 'page en ligne'}\n- Sauvegardé le : {today}\n\n---\n\n{body}\n",
            encoding="utf-8")
        print(f"  ✓ copie saine : {wb or 'page en ligne'} ({len(body.split())} mots)")
        if wb:
            key = meta.get("translation_key")
            for f in [fr, *(ROOT / "content/_archives/en").glob("*.md")]:
                if f == fr or front_matter(f)[0].get("translation_key") == key:
                    set_field(f, "wayback_url", wb)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
