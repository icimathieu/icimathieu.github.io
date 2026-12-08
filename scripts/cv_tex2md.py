#!/usr/bin/env python3
"""Convertit le CV LaTeX (cv.tex / cv_en.tex du dépôt icimathieu/CV) en Markdown.

Ne gère que les macros réellement utilisées dans ce CV :
\\cvsection{titre}, \\entry{dates}{contenu}, \\skill{intitulé}{contenu},
\\href, \\textbf, \\textit, \\emph, \\textsuperscript, \\mbox, groupes {\\small ...},
{\\small\\color{rulegray} ...} (ligne de liens), et les macros de liens \\site \\gh \\hf.
Toute autre commande est ignorée (son argument éventuel est conservé).

Usage autonome (test) : python3 scripts/cv_tex2md.py chemin/cv.tex fr
"""

from __future__ import annotations

import re
import sys

NBSP = "\u00a0"
NNBSP = "\u202f"

LINKS = {
    "site": ("icimathieu.github.io", "https://icimathieu.github.io/"),
    "gh": ("github.com/icimathieu", "https://github.com/icimathieu"),
    "hf": ("huggingface.co/icimathieu", "https://huggingface.co/icimathieu"),
}
EXTRA_IDS = [  # identifiants chercheur absents du .tex mais affichés sur le site
    ("ORCID", "https://orcid.org/0009-0006-5829-7152"),
    ("HAL", "https://hal.science/search/index/?q=*&authIdHal_s=mathieu-riviere-2003"),
]
ONGOING = {"fr": "actuel", "en": "present"}
COLON = {"fr": NBSP + ":", "en": ":"}

# commandes dont on jette les arguments (mise en forme pure)
DROP_ARGS = {"vspace": 1, "hspace": 1, "color": 1, "addfontfeatures": 1, "fontsize": 2,
             "setlength": 2, "definecolor": 3}
# commandes sans argument ignorées
DROP = {"small", "large", "Large", "footnotesize", "normalsize", "scshape", "selectfont",
        "noindent", "itshape", "bfseries", "raggedright", "strut", "hfill", "pagestyle",
        "centering"}


# ----------------------------------------------------------------- utilitaires

def strip_comments(tex: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in tex.splitlines())


def read_group(s: str, i: int) -> tuple[str, int]:
    """s[i] == '{' : renvoie (contenu, index après l'accolade fermante)."""
    assert s[i] == "{", s[i:i + 30]
    depth, j = 0, i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError("accolade non fermée : " + s[i:i + 60])


def skip_ws(s: str, i: int) -> int:
    while i < len(s) and s[i] in " \t\n":
        i += 1
    return i


def read_args(s: str, i: int, n: int) -> tuple[list[str], int]:
    args = []
    for _ in range(n):
        i = skip_ws(s, i)
        if i < len(s) and s[i] == "[":  # argument optionnel ignoré
            i = s.index("]", i) + 1
            i = skip_ws(s, i)
        g, i = read_group(s, i)
        args.append(g)
    return args, i


def split_top(s: str, sep: str = "\\\\") -> list[str]:
    """Découpe sur `sep` (par défaut \\\\) hors accolades."""
    parts, depth, cur, i = [], 0, [], 0
    while i < len(s):
        if s.startswith(sep, i) and depth == 0:
            parts.append("".join(cur))
            cur = []
            i += len(sep)
            continue
        c = s[i]
        if c == "\\":
            cur.append(s[i:i + 2])
            i += 2
            continue
        depth += c == "{"
        depth -= c == "}"
        cur.append(c)
        i += 1
    parts.append("".join(cur))
    return [p.strip() for p in parts if p.strip()]


# ----------------------------------------------------------- conversion inline

def inline(s: str, br: str = " ") -> str:
    """LaTeX inline -> Markdown. `br` remplace les \\\\ internes."""
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            if s.startswith("\\\\", i):
                out.append(br)
                i += 2
                continue
            m = re.match(r"\\([A-Za-z]+)\*?", s[i:])
            if not m:  # symbole échappé : \& \_ \% \, \; etc.
                sym = s[i + 1]
                out.append({",": NNBSP, ";": " ", " ": " ", "-": ""}.get(sym, sym))
                i += 2
                continue
            name = m.group(1)
            i += m.end()
            if name == "href":
                (url, text), i = read_args(s, i, 2)
                out.append(f"[{inline(text)}]({url})")
            elif name in ("textbf",):
                (a,), i = read_args(s, i, 1)
                out.append(f"**{inline(a, br)}**")
            elif name in ("textit", "emph"):
                (a,), i = read_args(s, i, 1)
                out.append(f"*{inline(a, br)}*")
            elif name == "textsuperscript":
                (a,), i = read_args(s, i, 1)
                out.append(f"<sup>{inline(a)}</sup>")
            elif name in ("mbox", "text", "textnormal", "textrm"):
                (a,), i = read_args(s, i, 1)
                out.append(inline(a, br))
            elif name in LINKS:
                label, url = LINKS[name]
                out.append(f"[{label}]({url})")
            elif name == "quad" or name == "qquad":
                out.append(" ")
            elif name == "par":
                out.append("\n\n")
            elif name in DROP_ARGS:
                _, i = read_args(s, i, DROP_ARGS[name])
            elif name in DROP:
                pass
            else:  # commande inconnue : on garde son éventuel argument
                j = skip_ws(s, i)
                if j < len(s) and s[j] == "{":
                    (a,), i = read_args(s, i, 1)
                    out.append(inline(a, br))
        elif c == "{":
            g, i = read_group(s, i)
            out.append(inline(g, br))
        elif c == "~":
            out.append(NBSP)
            i += 1
        elif c == "}":
            i += 1
        else:
            out.append(c)
            i += 1
    text = "".join(out)
    text = re.sub(r"[ \t]*\n[ \t]*(?!\n)", " ", text)  # retours à la ligne LaTeX
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = text.replace("``", "“").replace("''", "”").replace("---", "—").replace("--", "–")
    text = re.sub(r"[ \u00a0\u202f]*·[ \u00a0\u202f]*", " · ", text)  # séparateurs \,·\,
    text = re.sub(r"[ \t]*(<br>)[ \t]*", r"\1", text)
    text = re.sub(r"[ \t]*\n\n+[ \t]*", "\n\n", text)
    return text.strip()


def group_kind(part: str) -> tuple[str, str]:
    """Classe un morceau d'entrée : ('meta'|'small'|'main', contenu interne)."""
    if part.startswith("{") and read_group(part, 0)[1] == len(part):
        inner = part[1:-1].lstrip()
        if re.match(r"\\small\s*\\color\{[^}]*\}", inner):
            return "meta", re.sub(r"^\\small\s*\\color\{[^}]*\}", "", inner)
        if inner.startswith("\\small"):
            return "small", inner[len("\\small"):]
    return "main", part


# --------------------------------------------------------------- blocs du CV

def entry_md(date: str, body: str, lang: str) -> str:
    date = inline(date)
    if re.search(r"–\s*$", date):
        date = f"{date} {ONGOING[lang]}"
    heading, mains, smalls, metas = None, [], [], []
    for part in split_top(body):
        kind, content = group_kind(part)
        if kind == "main" and heading is None:
            heading = inline(content).replace("**", "")
        elif kind == "main":
            mains.append(inline(content))
        elif kind == "small":
            smalls.append(inline(content, br="<br>"))
        else:
            metas.append(inline(content, br=" · "))
    lines = [f"### {heading}", ""]
    lines.append(f"**{date}**" + "".join(f" — {m}" for m in mains))
    lines.append("")
    for s in smalls:
        lines += [s, ""]
    for m in metas:
        lines += [m, "{: .cv-links}", ""]
    return "\n".join(lines)


def convert(tex: str, lang: str = "fr") -> str:
    tex = strip_comments(tex)
    body = tex.split("\\begin{document}", 1)[1].split("\\end{document}", 1)[0]
    head, _, rest = body.partition("\\cvsection")
    rest = "\\cvsection" + rest

    md = []
    # En-tête : nom, sous-titre, affiliation, contacts.
    groups, i = [], 0
    while i < len(head):
        if head[i] == "{":
            g, i = read_group(head, i)
            groups.append(g)
        else:
            i += 1
    name = subtitle = affiliation = contacts = None
    for g in groups:
        g2 = g.lstrip()
        if "\\fontsize" in g2 and name is None:
            name = inline(g2)
        elif g2.startswith("\\large") and subtitle is None:
            subtitle = inline(g2)
        elif g2.startswith("\\color") and affiliation is None:
            affiliation = inline(g2)
        elif g2.startswith("\\small") and contacts is None:
            contacts = g2
    md.append(f"# {name or 'Mathieu Rivière'}\n")
    md.append(" — ".join(x for x in (subtitle, affiliation) if x) + "\n")
    if contacts is not None:
        items = [inline(x) for x in re.split(r"\\,\s*·\s*\\,", contacts[len("\\small"):])]
        items += [f"[{label}]({url})" for label, url in EXTRA_IDS]
        md.append(" · ".join(x for x in items if x) + "\n{: .cv-contacts}\n")

    # Sections.
    i = 0
    while True:
        k = rest.find("\\cvsection", i)
        if k < 0:
            break
        (title,), j = read_args(rest, k + len("\\cvsection"), 1)
        nxt = rest.find("\\cvsection", j)
        chunk = rest[j: nxt if nxt >= 0 else len(rest)]
        md.append(f"---\n\n## {inline(title)}\n")
        md.append(section_md(chunk, lang))
        i = j
    return "\n".join(md).rstrip() + "\n"


def section_md(chunk: str, lang: str) -> str:
    out, para, i = [], [], 0

    def flush():
        text = inline("".join(para), br="\n\n")
        if text:
            out.append(text + "\n")
        para.clear()

    while i < len(chunk):
        m = re.match(r"\\(entry|skill)\b", chunk[i:])
        if m:
            flush()
            (a, b), i = read_args(chunk, i + m.end(), 2)
            if m.group(1) == "entry":
                out.append(entry_md(a, b, lang))
            else:
                out.append(f"- **{inline(a)}{COLON[lang]}** {inline(b)}")
                if i >= len(chunk) or not re.match(r"\s*\\skill", chunk[i:]):
                    out.append("")
            continue
        para.append(chunk[i])
        i += 1
    flush()
    return "\n".join(out).rstrip() + "\n"


if __name__ == "__main__":
    path, lang = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "fr")
    sys.stdout.write(convert(open(path, encoding="utf-8").read(), lang))
