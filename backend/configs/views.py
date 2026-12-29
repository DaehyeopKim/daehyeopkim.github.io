import re

import bibtexparser
import markdown
import yaml
from django.conf import settings
from django.shortcuts import render


def page(path):
    _, metadata, content = path.read_text(encoding="utf-8").split("---", 2)
    return {**yaml.safe_load(metadata), "html": markdown.markdown(content.strip())}


def publications():
    source = settings.ROOT / "_bibliography" / "papers.bib"
    entries = bibtexparser.loads(source.read_text(encoding="utf-8")).entries
    for entry in sorted(entries, key=lambda item: item.get("year", ""), reverse=True):
        if entry.get("hidden") == "true":
            continue
        citation = bibtexparser.bibdatabase.BibDatabase()
        citation.entries = [{
            key: value for key, value in entry.items()
            if key not in {
                "website", "preview", "abstract", "bibtex_show", "selected",
                "hidden", "equal_first", "corresponding_authors", "website_pending",
            }
        }]
        authors = []
        equal_first = int(entry.get("equal_first", 0))
        corresponding_authors = entry.get("corresponding_authors", "").split(" and ")
        for index, author in enumerate(entry["author"].split(" and ")):
            name = " ".join(reversed(author.split(", ")))
            authors.append({
                "name": name.rstrip("*"),
                "equal": index < equal_first or name.endswith("*"),
                "corresponding": author in corresponding_authors,
            })
        abstract = entry.get("abstract", "").replace("{", "").replace("}", "").removeprefix("TL;DR: ")
        sentences = re.split(r"(?<=[.?!])\s+", abstract, maxsplit=1)
        yield {
            **entry,
            "title": entry["title"].replace("{", "").replace("}", ""),
            "authors": authors,
            "summary": sentences[0],
            "rest": sentences[1] if len(sentences) > 1 else "",
            "video": entry.get("preview", "").endswith((".mp4", ".webm")),
            "citation": bibtexparser.dumps(citation).strip(),
        }


def homepage(request):
    pages = settings.ROOT / "_pages"
    about = page(pages / "about.md")
    news = [page(path) for path in (settings.ROOT / "_news").glob("*.md")]
    news.sort(key=lambda item: item["date"], reverse=True)
    return render(request, "home.html", {
        "about": about,
        "news": news[:about["announcements"]["limit"]],
        "papers": list(publications()),
        "sections": [page(pages / name) for name in (
            "research-experience.md", "selected-projects.md", "education.md", "activities.md",
        )],
    })
