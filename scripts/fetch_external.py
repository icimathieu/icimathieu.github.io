#!/usr/bin/env python3
"""Récupère les contenus externes du site avant le build Jekyll.

1. CV (dépôt public github.com/icimathieu/CV, branche main) :
   - PDF FR/EN -> assets/docs/cv_mathieu_riviere{,_en}.pdf
   - cv.tex / cv_en.tex convertis en Markdown -> _includes/cv/{fr,en}.md
     (inclus par pages/{fr,en}/cv.md, voir scripts/cv_tex2md.py)
   - date du dernier commit des PDF -> _data/cv.json
2. Publications et données -> _data/publications.json
   - "publications" : HAL (idHAL) + ORCID + Zenodo (hors données / logiciels)
   - "datasets" : jeux de données (Zenodo + Hugging Face, compte perso et organisations)
   - "models" : modèles et logiciels (Zenodo + Hugging Face)
   Fusion et dédoublonnage (DOI, identifiant HAL, sinon titre), tri du plus
   récent au plus ancien.

Lancé par la CI (.github/workflows/pages.yml) à chaque build, et à la main
en local : `python3 scripts/fetch_external.py`.

Politique d'erreur :
- CV introuvable -> échec (code 1) : la CI s'arrête, l'ancien site reste en ligne.
- Une source de publications indisponible -> avertissement, et
  _data/publications.json existant conservé tel quel (le build continue).

Uniquement la bibliothèque standard Python.
"""

from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cv_tex2md import convert as tex_to_md  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

CV_REPO = "icimathieu/CV"
CV_BRANCH = "main"
CV_FILES = {
    # langue: (PDF du dépôt CV, source LaTeX, PDF servi par le site, Markdown généré)
    "fr": ("cv.pdf", "cv.tex", "assets/docs/cv_mathieu_riviere.pdf", "_includes/cv/fr.md"),
    "en": ("cv_en.pdf", "cv_en.tex", "assets/docs/cv_mathieu_riviere_en.pdf", "_includes/cv/en.md"),
}

HAL_IDHAL = "mathieu-riviere-2003"
ORCID_ID = "0009-0006-5829-7152"
HF_USER = "icimathieu"
# Organisations Hugging Face dont on reprend les dépôts publics auxquels HF_USER a contribué
# (au moins un commit) : les dépôts privés n'apparaissent jamais.
HF_ORGS = ["DECIDON"]

USER_AGENT = "site-perso-build/1.0 (+https://icimathieu.github.io)"
TIMEOUT = 30

# Libellés FR/EN des types de documents (HAL docType_s, ORCID, Zenodo, Hugging Face).
TYPES = {
    # HAL
    "ART": ("Article", "Article"),
    "COMM": ("Communication", "Conference paper"),
    "POSTER": ("Poster", "Poster"),
    "PRESCONF": ("Présentation", "Presentation"),
    "OUV": ("Ouvrage", "Book"),
    "COUV": ("Chapitre d'ouvrage", "Book chapter"),
    "DOUV": ("Direction d'ouvrage", "Edited volume"),
    "REPORT": ("Rapport", "Report"),
    "OTHERREPORT": ("Rapport", "Report"),
    "THESE": ("Thèse", "Thesis"),
    "MEM": ("Mémoire", "Master's thesis"),
    "UNDEFINED": ("Prépublication", "Preprint"),
    "SOFTWARE": ("Logiciel", "Software"),
    "VIDEO": ("Vidéo", "Video"),
    "LECTURE": ("Cours", "Lecture"),
    "BLOG": ("Billet de blog", "Blog post"),
    "NOTICE": ("Notice", "Encyclopedia entry"),
    "TRAD": ("Traduction", "Translation"),
    "OTHER": ("Autre publication", "Other publication"),
    # ORCID
    "journal-article": ("Article", "Article"),
    "conference-paper": ("Communication", "Conference paper"),
    "conference-poster": ("Poster", "Poster"),
    "conference-presentation": ("Présentation", "Presentation"),
    "book": ("Ouvrage", "Book"),
    "book-chapter": ("Chapitre d'ouvrage", "Book chapter"),
    "edited-book": ("Direction d'ouvrage", "Edited volume"),
    "report": ("Rapport", "Report"),
    "working-paper": ("Document de travail", "Working paper"),
    "preprint": ("Prépublication", "Preprint"),
    "dissertation-thesis": ("Thèse", "Thesis"),
    "data-set": ("Jeu de données", "Dataset"),
    "software": ("Logiciel", "Software"),
    "lecture-speech": ("Intervention", "Talk"),
    "online-resource": ("Ressource en ligne", "Online resource"),
    "other": ("Autre publication", "Other publication"),
    # Zenodo (resource_type.type) et Hugging Face
    "dataset": ("Jeu de données", "Dataset"),
    "model": ("Modèle", "Model"),
    "publication": ("Publication", "Publication"),
    "presentation": ("Présentation", "Presentation"),
    "poster": ("Poster", "Poster"),
    "lesson": ("Support de cours", "Lesson"),
}
# Rangement par section de la page Publications.
DATASET_TYPES = {"dataset", "data-set"}
MODEL_TYPES = {"model", "software", "SOFTWARE"}


def log(msg: str) -> None:
    print(f"[fetch_external] {msg}", file=sys.stderr)


def http_get(url: str, accept: str = "application/json") -> bytes:
    headers = {"User-Agent": USER_AGENT, "Accept": accept}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"  # évite la limite anonyme en CI
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read()


def http_json(url: str):
    return json.loads(http_get(url).decode("utf-8"))


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def clean(text: str | None) -> str | None:
    """Normalise les ligatures typographiques (ﬀ, ﬁ…) et les espaces."""
    if not text:
        return text
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", text)).strip()


def labels(doc_type: str) -> tuple[str, str]:
    return TYPES.get(doc_type, TYPES["other"])


def raw_url(path: str) -> str:
    return f"https://raw.githubusercontent.com/{CV_REPO}/{CV_BRANCH}/{path}"


# --------------------------------------------------------------------------- CV

def fetch_cv() -> None:
    info = {"repo": f"https://github.com/{CV_REPO}"}
    for lang, (pdf_src, tex_src, pdf_dest, md_dest) in CV_FILES.items():
        data = http_get(raw_url(pdf_src), accept="application/pdf")
        if not data.startswith(b"%PDF"):
            raise RuntimeError(f"{raw_url(pdf_src)} ne renvoie pas un PDF")
        out = ROOT / pdf_dest
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)

        tex = http_get(raw_url(tex_src), accept="text/plain").decode("utf-8")
        md = tex_to_md(tex, lang)
        md_out = ROOT / md_dest
        md_out.parent.mkdir(parents=True, exist_ok=True)
        md_out.write_text(
            f"<!-- Généré par scripts/fetch_external.py depuis {tex_src} "
            f"(github.com/{CV_REPO}) : ne pas éditer à la main. -->\n\n{md}",
            encoding="utf-8")

        updated = None
        try:
            api = (f"https://api.github.com/repos/{CV_REPO}/commits?"
                   + urllib.parse.urlencode({"path": pdf_src, "sha": CV_BRANCH, "per_page": 1}))
            commits = http_json(api)
            if commits:
                updated = commits[0]["commit"]["committer"]["date"][:10]
        except Exception as exc:  # la date est un bonus : on n'échoue pas pour elle
            log(f"date du CV {lang} indisponible ({exc})")

        info[lang] = {"path": "/" + pdf_dest, "updated": updated}
        log(f"CV {lang} : PDF {len(data) // 1024} Kio + {md_dest}, version du {updated or '?'}")

    write_json(ROOT / "_data/cv.json", info)


# ------------------------------------------------------------------ publications

def norm_title(title: str) -> str:
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "", t)


def record(*, title, authors, date, type_, venue=None, doi=None, hal_id=None, url=None,
           source, extra=None) -> dict:
    type_fr, type_en = labels(type_)
    item = {
        "title": clean(title) or "Sans titre",
        "authors": authors or [],
        "date": date or "",
        "type": type_,
        "type_fr": type_fr,
        "type_en": type_en,
        "venue": clean(venue),
        "doi": doi,
        "hal_id": hal_id,
        "url": url,
        "sources": [source],
    }
    item.update(extra or {})
    return item


def fetch_hal() -> list[dict]:
    fields = ",".join([
        "halId_s", "uri_s", "title_s", "authFullName_s", "docType_s", "doiId_s",
        "producedDate_s", "publicationDate_s", "journalTitle_s", "conferenceTitle_s",
        "bookTitle_s",
    ])
    url = "https://api.archives-ouvertes.fr/search/?" + urllib.parse.urlencode({
        "q": f"authIdHal_s:{HAL_IDHAL}", "fl": fields, "rows": 500, "wt": "json"})
    out = []
    for d in http_json(url)["response"]["docs"]:
        out.append(record(
            title=(d.get("title_s") or [None])[0],
            authors=d.get("authFullName_s", []),
            date=d.get("publicationDate_s") or d.get("producedDate_s"),
            type_=d.get("docType_s", "OTHER"),
            venue=d.get("journalTitle_s") or d.get("conferenceTitle_s") or d.get("bookTitle_s"),
            doi=d.get("doiId_s"),
            hal_id=d.get("halId_s"),
            url=d.get("uri_s"),
            source="HAL"))
    log(f"HAL : {len(out)} document(s)")
    return out


def orcid_date(pd: dict | None) -> str:
    if not pd:
        return ""
    parts = []
    for key in ("year", "month", "day"):
        v = (pd.get(key) or {}).get("value")
        if not v:
            break
        parts.append(v if key == "year" else v.zfill(2))
    return "-".join(parts)


def fetch_orcid() -> list[dict]:
    base = f"https://pub.orcid.org/v3.0/{ORCID_ID}"
    out = []
    for g in http_json(f"{base}/works").get("group", []):
        s = g["work-summary"][0]
        ext = {e["external-id-type"]: e["external-id-value"]
               for e in (s.get("external-ids") or {}).get("external-id", [])}
        authors = []
        try:  # les contributeurs ne sont que dans la fiche détaillée
            work = http_json(f"{base}/work/{s['put-code']}")
            for c in (work.get("contributors") or {}).get("contributor", []):
                name = (c.get("credit-name") or {}).get("value")
                if name:
                    authors.append(name)
        except Exception as exc:
            log(f"ORCID : contributeurs indisponibles pour {s.get('put-code')} ({exc})")
        doi = ext.get("doi")
        out.append(record(
            title=s["title"]["title"]["value"],
            authors=authors,
            date=orcid_date(s.get("publication-date")),
            type_=s.get("type", "other"),
            venue=(s.get("journal-title") or {}).get("value"),
            doi=doi,
            hal_id=ext.get("hal"),
            url=(s.get("url") or {}).get("value") or (f"https://doi.org/{doi}" if doi else None),
            source="ORCID"))
    log(f"ORCID : {len(out)} document(s)")
    return out


def zenodo_name(name: str) -> str:
    """« Nom, Prénom » -> « Prénom Nom »."""
    if "," in name:
        last, first = [p.strip() for p in name.split(",", 1)]
        return f"{first} {last}"
    return name


def fetch_zenodo() -> list[dict]:
    url = "https://zenodo.org/api/records?" + urllib.parse.urlencode({
        "q": f'creators.orcid:"{ORCID_ID}"', "size": 25, "sort": "newest"})
    out = []
    while url:
        page = http_json(url)
        for h in page["hits"]["hits"]:
            m = h["metadata"]
            rtype = m.get("resource_type", {})
            type_ = rtype.get("type", "other")
            if type_ == "publication":  # préciser : article, rapport…
                type_ = {"article": "journal-article", "report": "report",
                         "preprint": "preprint", "conferencepaper": "conference-paper",
                         "book": "book", "section": "book-chapter",
                         "workingpaper": "working-paper"}.get(rtype.get("subtype"), "other")
            out.append(record(
                title=m.get("title"),
                authors=[zenodo_name(c["name"]) for c in m.get("creators", [])],
                date=m.get("publication_date"),
                type_=type_,
                venue="Zenodo",
                doi=h.get("doi") or m.get("doi"),
                url=(h.get("links") or {}).get("self_html") or f"https://zenodo.org/records/{h['id']}",
                source="Zenodo"))
        url = (page.get("links") or {}).get("next")
    log(f"Zenodo : {len(out)} dépôt(s)")
    return out


def hf_contributed(kind: str, repo_id: str) -> bool:
    """Vrai si HF_USER est auteur d'au moins un commit du dépôt (pour les organisations)."""
    try:
        commits = http_json(f"https://huggingface.co/api/{kind}s/{repo_id}/commits/main")
    except Exception as exc:
        log(f"Hugging Face : historique indisponible pour {repo_id} ({exc}), dépôt gardé")
        return True
    return any(a.get("user") == HF_USER for c in commits for a in c.get("authors", []))


def fetch_huggingface() -> list[dict]:
    out = []
    for owner in [HF_USER, *HF_ORGS]:
        for kind, path_prefix in (("dataset", "datasets/"), ("model", "")):
            api = f"https://huggingface.co/api/{kind}s?" + urllib.parse.urlencode(
                {"author": owner, "full": "true", "limit": 100})
            for r in http_json(api):
                if r.get("private") or r.get("disabled"):
                    continue
                if owner != HF_USER and not hf_contributed(kind, r["id"]):
                    continue
                tags = r.get("tags", [])
                license_ = next((t.split(":", 1)[1] for t in tags if t.startswith("license:")), None)
                tasks = [t.split(":", 1)[1] for t in tags if t.startswith("task_categories:")]
                if not tasks and r.get("pipeline_tag"):
                    tasks = [r["pipeline_tag"]]
                doi = next((t.split(":", 1)[1] for t in tags if t.startswith("doi:")), None)
                name = (r.get("cardData") or {}).get("pretty_name") or r["id"].split("/", 1)[1]
                out.append(record(
                    title=name,
                    authors=[],
                    date=(r.get("createdAt") or "")[:10],
                    type_=kind,
                    venue="Hugging Face" + (f" · {owner}" if owner != HF_USER else ""),
                    doi=doi,
                    url=f"https://huggingface.co/{path_prefix}{r['id']}",
                    source="Hugging Face",
                    extra={"repo_id": r["id"], "license": license_, "tasks": tasks,
                           "gated": bool(r.get("gated")),
                           "updated": (r.get("lastModified") or "")[:10]}))
    log(f"Hugging Face : {len(out)} dépôt(s) public(s) ({HF_USER} + {', '.join(HF_ORGS)})")
    return out


def merge(*lists: list[dict]) -> list[dict]:
    merged: list[dict] = []
    index: dict[str, dict] = {}
    for items in lists:  # la première source l'emporte (HAL, la plus riche)
        for item in items:
            keys = [k for k in (
                f"doi:{item['doi'].lower()}" if item.get("doi") else None,
                f"hal:{item['hal_id']}" if item.get("hal_id") else None,
                f"title:{norm_title(item['title'])}",
            ) if k]
            existing = next((index[k] for k in keys if k in index), None)
            if existing:
                for field in ("doi", "hal_id", "venue", "url", "date"):
                    if not existing.get(field) and item.get(field):
                        existing[field] = item[field]
                if not existing["authors"] and item["authors"]:
                    existing["authors"] = item["authors"]
                existing["sources"] = sorted(set(existing["sources"]) | set(item["sources"]))
                target = existing
            else:
                merged.append(item)
                target = item
            for k in keys:
                index[k] = target
    for item in merged:
        item["year"] = item["date"][:4]
    # Du plus récent au plus ancien ; à date égale, ordre alphabétique du titre.
    merged.sort(key=lambda x: x["title"].lower())
    merged.sort(key=lambda x: x["date"], reverse=True)
    return merged


def fetch_publications() -> None:
    dest = ROOT / "_data/publications.json"
    try:
        hal, orcid, zenodo, hf = fetch_hal(), fetch_orcid(), fetch_zenodo(), fetch_huggingface()
    except Exception as exc:
        log(f"AVERTISSEMENT : source indisponible ({exc}) ; {dest.name} conservé tel quel")
        return
    everything = merge(hal, orcid, zenodo, hf)
    out = {
        "publications": [x for x in everything if x["type"] not in DATASET_TYPES | MODEL_TYPES],
        "datasets": [x for x in everything if x["type"] in DATASET_TYPES],
        "models": [x for x in everything if x["type"] in MODEL_TYPES],
    }
    write_json(dest, out)
    log(", ".join(f"{len(v)} {k}" for k, v in out.items()) + f" -> {dest.relative_to(ROOT)}")


def main() -> int:
    try:
        fetch_cv()
    except Exception as exc:
        log(f"ERREUR : impossible de récupérer le CV depuis {CV_REPO} ({exc})")
        return 1
    fetch_publications()
    return 0


if __name__ == "__main__":
    sys.exit(main())
