# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Turn .cache/ (see fetch.py) into the structured files under catalogs/.

Every block of source text is parsed into fields, rebuilt from those fields and
compared with the original. Any difference stops the build, so a change in the
site's format can't silently drop or garble text.

Only generated files are written: README.md, catalog.json, conjecture.json,
conjecture.md, figures/ and index.jsonl. Anything else in a conjecture's folder
(notes/, code, results) is left alone, and moves with the folder if the
conjecture is renamed or changes chapter.

    uv run scripts/build.py
"""

import json
import re
import shutil
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
CATALOGS = ROOT / "catalogs"
SITE = "https://conjectures.claude.com"

IMAGE = re.compile(r"!\[(?P<alt>[^\]]*)\]\((?P<file>[^)\s]+)\)")
LINK_BULLET = re.compile(r"- \[(?P<label>[^\]]+)\]\((?P<url>\S+)\)(?: \((?P<note>[^()]+)\))?")
REFERENCE = re.compile(r"(?P<number>\d+)\. (?P<text>.+)")
REFERENCE_LINK = re.compile(r" \[Link\]\((?P<url>\S+)\)$")
REFERENCE_PARTS = re.compile(
    r"(?P<authors>.+?) (?P<year>\d{4}), (?P<venue>.+?)\. “(?P<title>.+?)”(?: (?P<finding>.+))?"
)
QUESTION = re.compile(r"(?P<number>\d+)\. \*\*(?P<question>.+?)\*\* (?P<rationale>.+)")
PROTOCOL_FIELDS = ("data", "inputs", "method", "outputs", "test", "controls", "replicates")
LIMITATIONS = "**Limitations.** "


class FormatError(Exception):
    """The source text doesn't have the structure this script knows."""


def need(condition: object, message: str) -> None:
    if not condition:
        raise FormatError(message)


def match(pattern: re.Pattern, text: str) -> re.Match:
    found = pattern.fullmatch(text)
    need(found, f"no match for {pattern.pattern!r}: {text[:200]!r}")
    return found


def slugify(text: str, limit: int = 48) -> str:
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
    return slug if len(slug) <= limit else slug[: limit + 1].rsplit("-", 1)[0]


# --- Parsing: source block -> fields ---------------------------------------


class Figures:
    """Numbers figures the way the text cites them (Fig. 1, Fig. 2, ...)."""

    def __init__(self) -> None:
        self.count = 0

    def parse(self, text: str, caption: str | None, numbered: bool = True) -> dict:
        found = match(IMAGE, text)
        self.count += numbered
        return {
            "number": self.count if numbered else None,
            "file": local_figure(found["file"]),
            "alt": found["alt"],
            "caption": caption,
        }


def local_figure(name: str) -> str:
    """All figures of a conjecture sit in figures/; the main one is figure.svg at the source."""
    need(re.fullmatch(r"(figures/)?[A-Za-z0-9_.-]+", name), f"odd figure name {name!r}")
    return name if name.startswith("figures/") else f"figures/{name}"


def source_figure(figure: dict) -> str:
    name = figure["file"]
    name = "figure.svg" if name == "figures/figure.svg" else name
    return f"![{figure['alt']}]({name})"


def parse_section(block: dict, label: str, figures: Figures, sources: list[dict]) -> dict:
    """Parse an evidence or validation block."""
    parts = block["markdown"].split("\n\n")
    protocol = dict.fromkeys(PROTOCOL_FIELDS)
    protocol["data"] = []
    limitations = None
    if parts[-1].startswith("- **"):
        by_name = {source["name"]: source["label"] for source in sources}
        for line in parts.pop().split("\n"):
            found = match(re.compile(r"- \*\*(?P<name>[A-Z][a-z]+)\*\* (?P<text>.+)"), line)
            name = found["name"].lower()
            need(name in PROTOCOL_FIELDS, f"unknown protocol field {name!r}")
            if name == "data":
                names = found["text"].split("; ")
                protocol["data"] = [{"name": n, "source": by_name.get(n)} for n in names]
            else:
                protocol[name] = found["text"]
    if parts[-1].startswith(LIMITATIONS):
        limitations = parts.pop().removeprefix(LIMITATIONS)
    first_image = next((i for i, p in enumerate(parts) if p.startswith("![")), len(parts))
    body, rest = parts[:first_image], parts[first_image:]
    need(body and len(rest) % 2 == 0, "expected text, then image/caption pairs")
    images = [figures.parse(rest[i], rest[i + 1]) for i in range(0, len(rest), 2)]
    section = {
        "label": label,
        "source_id": block["id"],
        "claim": block["heading"],
        "text": "\n\n".join(body),
        "figures": images,
        "limitations": limitations,
        "protocol": protocol,
    }
    need(source_section(section) == block["markdown"], f"{block['id']} doesn't round-trip")
    return section


def source_section(section: dict) -> str:
    parts = [section["text"]]
    for figure in section["figures"]:
        parts += [source_figure(figure), figure["caption"]]
    if section["limitations"]:
        parts.append(LIMITATIONS + section["limitations"])
    protocol = {**section["protocol"], "data": "; ".join(d["name"] for d in section["protocol"]["data"])}
    lines = [f"- **{name.capitalize()}** {text}" for name, text in protocol.items() if text]
    if lines:
        parts.append("\n".join(lines))
    return "\n\n".join(parts)


def parse_source(block: dict, label: str) -> dict:
    """Parse a data block: a description, and either linked accessions or a table."""
    text = block["markdown"]
    description, accessions, table = [], [], None
    for part in text.split("\n\n"):
        if part.startswith("- "):
            accessions = [match(LINK_BULLET, line).groupdict() for line in part.split("\n")]
        elif part.startswith("|"):
            rows = [[c.strip() for c in line[1:-1].split("|")] for line in part.split("\n")]
            need(set("".join(rows[1])) <= set("-:"), "table without a header rule")
            need(len({len(row) for row in rows}) == 1, "ragged table")
            table = {"columns": rows[0], "rows": rows[2:]}
        else:
            need(not accessions and not table, "text after accessions")
            description.append(part)
    source = {
        "label": label,
        "name": block["heading"],
        "description": "\n\n".join(description) or None,
        "accessions": accessions,
        "table": table,
    }
    parts = description[:]
    if accessions:
        parts.append(accession_list(accessions))
    if table:
        parts.append(markdown_table(table))
    flat = lambda s: re.sub(r"[ ]+", " ", s)  # noqa: E731 - cell padding isn't content
    need(flat("\n\n".join(parts)) == flat(text), f"{block['id']} doesn't round-trip")
    return source


def accession_list(accessions: list[dict]) -> str:
    return "\n".join(
        f"- [{a['label']}]({a['url']})" + (f" ({a['note']})" if a["note"] else "")
        for a in accessions
    )


def markdown_table(table: dict) -> str:
    rows = [table["columns"], ["---"] * len(table["columns"]), *table["rows"]]
    lines = ["| " + " | ".join(row) + " |" for row in rows]
    lines[1] = lines[1].replace(" ", "")
    return "\n".join(lines)


def parse_reference(line: str, number: int) -> dict:
    found = match(REFERENCE, line)
    need(int(found["number"]) == number, "references out of order")
    text = found["text"]
    link = REFERENCE_LINK.search(text)
    url = link["url"] if link else None
    citation = text[: link.start()] if link else text
    parts = REFERENCE_PARTS.fullmatch(citation)
    fields = parts.groupdict() if parts else dict.fromkeys(REFERENCE_PARTS.groupindex)
    need((citation + (f" [Link]({url})" if url else "")) == text, "reference doesn't round-trip")
    return {
        "number": number,
        "citation": citation,
        "authors": fields["authors"],
        "year": int(fields["year"]) if fields["year"] else None,
        "venue": fields["venue"],
        "title": fields["title"],
        "finding": fields["finding"],
        "doi": url.split("doi.org/", 1)[1] if url and "//doi.org/" in url else None,
        "url": url,
    }


def parse_questions(text: str) -> dict:
    premise, items = text.split("\n\n")
    parsed = [match(QUESTION, line).groupdict() for line in items.split("\n")]
    need([int(q["number"]) for q in parsed] == list(range(1, len(parsed) + 1)), "question order")
    return {
        "premise": match(re.compile(r"\*(.+)\*"), premise)[1],
        "items": [
            {"label": f"Q{q['number']}", "question": q["question"], "rationale": q["rationale"]}
            for q in parsed
        ],
    }


def parse_outcome(text: str, figures: Figures) -> dict:
    parts = text.split("\n\n")
    head = match(re.compile(r"\*\*(?P<label>[^*]+)\*\*(?: (?P<detail>.+))?"), parts[0])
    need(len(parts) <= 3, "outcome should be a status, then optionally a result and an image")
    need(len(parts) < 2 or not parts[1].startswith("!["), "outcome image without a result")
    return {
        "label": head["label"],
        "detail": head["detail"],
        "result": parts[1] if len(parts) > 1 else None,
        "figure": figures.parse(parts[2], None, numbered=False) if len(parts) > 2 else None,
    }


def parse_conjecture(entry: dict, page: dict, catalog: dict, chapter: dict, position: int) -> dict:
    body = page["body"]
    need(page["schema"] == 2, f"page schema {page['schema']} is new")
    need(page["version"] == entry["current_version"], "index and page versions differ")
    blocks: dict[str, list[dict]] = {}
    for block in body["blocks"]:
        blocks.setdefault(block["label"], []).append(block)
    known = {"significance", "summary", "figure", "evidence", "questions", "references"}
    known |= {"data", "outcome", "validation", "disclosure"}
    need(set(blocks) <= known, f"unknown blocks {set(blocks) - known}")

    def single(name: str) -> str | None:
        found = blocks.get(name, [])
        need(len(found) <= 1, f"more than one {name} block")
        return found[0]["markdown"] if found else None

    data = [b for b in blocks.get("data", []) if b["heading"] != "Acknowledgment"]
    sources = [parse_source(b, f"D{i}") for i, b in enumerate(data, 1)]
    figures = Figures()
    image, caption = single("figure").split("\n\n")
    main_figure = figures.parse(image, caption)
    evidence = [
        parse_section(b, f"E{i}", figures, sources) for i, b in enumerate(blocks["evidence"], 1)
    ]
    validation = [
        parse_section(b, f"V{i}", figures, sources)
        for i, b in enumerate(blocks.get("validation", []), 1)
    ]
    outcome = single("outcome")
    references = single("references").split("\n")
    number = int(entry["id"])
    url = f"{SITE}/{catalog['address']}/{number}"
    released = page["released_at"]
    return {
        "id": number,
        "title": body["title"],
        "short_title": body["card"]["short"],
        "teaser": body["card"]["text"],
        "status": entry["status"],
        "being_tested": entry.get("is_work_active") is True,
        "catalog": {"slug": catalog["address"], "title": catalog["title"]},
        "chapter": {"number": chapter["order"], "slug": chapter["id"], "title": chapter["title"]},
        "position": position,
        "topics": body["topics"],
        "related": [int(i) for i in body["related"]],
        "source": {
            "url": url,
            "version": page["version"],
            "released_at": released,
            "first_released_at": entry["first_released_at"],
            "content_sha256": page["content_sha256"],
            "cite_as": f"Claude ({released[:4]}). {body['title']} (Version {page['version']}). "
            f"Claude Conjectures, Anthropic. {url}",
        },
        "significance": single("significance"),
        "summary": single("summary"),
        "main_figure": main_figure,
        "outcome": parse_outcome(outcome, figures) if outcome else None,
        "evidence": evidence,
        "validation": validation,
        "follow_ups": parse_questions(single("questions")),
        "data_sources": sources,
        "references": [parse_reference(line, i) for i, line in enumerate(references, 1)],
        "acknowledgments": [
            b["markdown"] for b in blocks.get("data", []) if b["heading"] == "Acknowledgment"
        ],
        "disclosure": single("disclosure"),
    }


# --- Rendering: fields -> Markdown -----------------------------------------

NONE = "_None._"


def render_figure(figure: dict) -> str:
    alt = figure["alt"].replace("\n", " ")
    name = f"Fig. {figure['number']}" if figure["number"] else "Figure"
    lines = [f"![{alt}]({figure['file']})"]
    if figure["caption"]:
        lines.append(f"**{name}.** {figure['caption']}")
    return "\n\n".join(lines)


def render_section(section: dict) -> str:
    protocol = section["protocol"]
    parts = [f"### {section['label']}. {section['claim']}", section["text"]]
    parts += [render_figure(f) for f in section["figures"]]
    parts.append(f"**Limitations.** {section['limitations'] or NONE}")
    data = "; ".join(d["name"] + (f" ({d['source']})" if d["source"] else "") for d in protocol["data"])
    lines = []
    for name in PROTOCOL_FIELDS:
        text = data if name == "data" else protocol[name]
        # The last three exist only for a few lab experiments.
        if text or name in PROTOCOL_FIELDS[:4]:
            lines.append(f"- **{name.capitalize()}:** {text or NONE}")
    parts.append("\n".join(lines))
    return "\n\n".join(parts)


def render_source(source: dict) -> str:
    parts = [f"### {source['label']}. {source['name']}"]
    if source["description"]:
        parts.append(source["description"])
    if source["accessions"]:
        parts.append(accession_list(source["accessions"]))
    if source["table"]:
        parts.append(markdown_table(source["table"]))
    return "\n\n".join(parts)


def render_conjecture(c: dict, paths: dict[int, Path], titles: dict[int, str]) -> str:
    front = {
        "id": c["id"],
        "title": c["title"],
        "status": c["status"],
        "being_tested": c["being_tested"],
        "catalog": c["catalog"]["slug"],
        "chapter": c["chapter"]["slug"],
        "topics": c["topics"],
        "related": c["related"],
        "version": c["source"]["version"],
        "released_at": c["source"]["released_at"],
        "source": c["source"]["url"],
    }
    # JSON scalars and lists are valid YAML, which avoids quoting rules.
    header = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in front.items())

    outcome = NONE
    if c["outcome"]:
        o = c["outcome"]
        parts = [f"**{o['label']}**" + (f" {o['detail']}" if o["detail"] else "")]
        parts += [o["result"]] if o["result"] else []
        parts += [render_figure(o["figure"])] if o["figure"] else []
        outcome = "\n\n".join(parts)

    follow_ups = [f"*{c['follow_ups']['premise']}*"]
    for q in c["follow_ups"]["items"]:
        follow_ups += [f"### {q['label']}. {q['question']}", q["rationale"]]
    references = "\n".join(
        f"{r['number']}. {r['citation']}" + (f" [Link]({r['url']})" if r["url"] else "")
        for r in c["references"]
    )
    here = paths[c["id"]]
    related = "\n".join(
        f"- [{i}. {titles[i]}]({relative(here, paths[i])}/conjecture.md)" for i in c["related"]
    )
    sections = [
        ("Teaser", c["teaser"]),
        ("Significance if true", c["significance"]),
        ("Summary", c["summary"] + "\n\n" + render_figure(c["main_figure"])),
        ("Outcome", outcome),
        ("Evidence", "\n\n".join(map(render_section, c["evidence"]))),
        ("Validation", "\n\n".join(map(render_section, c["validation"])) or NONE),
        ("Follow-ups", "\n\n".join(follow_ups)),
        ("Data sources", "\n\n".join(map(render_source, c["data_sources"])) or NONE),
        ("References", references),
        ("Related conjectures", related or NONE),
        ("Acknowledgments", "\n\n".join(c["acknowledgments"]) or NONE),
        ("Disclosure", c["disclosure"] or NONE),
        ("Cite as", c["source"]["cite_as"]),
    ]
    text = "\n\n".join(f"## {name}\n\n{content}" for name, content in sections)
    return f"---\n{header}\n---\n\n# {c['id']}. {c['title']}\n\n{text}\n"


def relative(start: Path, target: Path) -> str:
    """Link from one conjecture folder to another in the same catalog."""
    return "../../" + target.relative_to(start.parent.parent).as_posix()


def state(c: dict) -> str:
    if c["status"] == "finding":
        return "supported by experiment"
    return "being tested" if c["being_tested"] else c["status"]


def render_chapter(catalog: dict, chapter: dict, entries: list[dict], paths: dict) -> str:
    lines = [
        f"# Chapter {chapter['order']}. {chapter['title']}",
        "",
        f"[{catalog['title']}](../README.md) · {len(entries)} conjectures, in the site's order",
        "",
        "| ID | Conjecture | Status |",
        "|---:|---|---|",
    ]
    for c in entries:
        title = c["title"].replace("|", "\\|")
        lines.append(f"| {c['id']} | [{title}]({paths[c['id']].name}/conjecture.md) | {state(c)} |")
    return "\n".join(lines) + "\n"


def render_catalog(catalog: dict, chapters: list[tuple[dict, str, list[dict]]]) -> str:
    total = sum(len(entries) for _, _, entries in chapters)
    lines = [
        f"# {catalog['title']}",
        "",
        f"Catalog {catalog['number']} of [Claude Conjectures]({SITE}/{catalog['address']}), "
        f"published {catalog['published']}: {total} conjectures in {len(chapters)} chapters.",
        "",
        "| Chapter | Title | Conjectures |",
        "|---:|---|---:|",
    ]
    for chapter, folder, entries in chapters:
        lines.append(f"| {chapter['order']} | [{chapter['title']}]({folder}/README.md) | {len(entries)} |")
    return "\n".join(lines) + "\n"


# --- Output ----------------------------------------------------------------


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def write_json(path: Path, value: object) -> None:
    write(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def settle_folder(catalog_dir: Path, target: Path, number: int) -> None:
    """Move an existing folder of this conjecture if its name or chapter has changed."""
    old = [p for p in catalog_dir.glob(f"*/{number:03d}-*") if p.is_dir() and p != target]
    need(len(old) + target.exists() <= 1, f"several folders for conjecture {number}: {old}")
    target.parent.mkdir(parents=True, exist_ok=True)
    if old:
        old[0].rename(target)
    target.mkdir(exist_ok=True)


def copy_figures(page: dict, folder: Path, used: set[str]) -> None:
    available = {local_figure(f["name"]): f["path"] for f in page["files"] if f["name"] != "share.png"}
    need(used == set(available), f"figures in text and files differ: {used ^ set(available)}")
    shutil.rmtree(folder / "figures", ignore_errors=True)
    (folder / "figures").mkdir()
    for name, path in available.items():
        shutil.copyfile(CACHE / path, folder / name)


def all_figures(c: dict) -> list[dict]:
    found = [c["main_figure"]]
    if c["outcome"] and c["outcome"]["figure"]:
        found.append(c["outcome"]["figure"])
    return found + [f for s in c["evidence"] + c["validation"] for f in s["figures"]]


def main() -> None:
    index = json.loads((CACHE / "index.json").read_text("utf-8"))
    flat = []
    for collection in index["collections"]:
        catalog = collection["body"]
        catalog_dir = CATALOGS / catalog["address"]
        entries = [
            e
            for e in index["conjectures"]
            if e["collection"] == collection["id"] and e["status"] != "withdrawn"
        ]
        # Parse everything before touching the disk.
        chapters, pages, paths, errors = [], {}, {}, []
        for chapter in sorted(catalog["sections"], key=lambda s: s["order"]):
            folder = f"{chapter['order']:02d}-{chapter['id']}"
            parsed = []
            for entry in (e for e in entries if e["section"] == chapter["id"]):
                version = next(
                    v for v in entry["versions"] if v["version"] == entry["current_version"]
                )
                page = json.loads((CACHE / version["path"]).read_text("utf-8"))
                try:
                    c = parse_conjecture(entry, page, catalog, chapter, len(parsed) + 1)
                except FormatError as error:
                    errors.append(f"conjecture {entry['id']}: {error}")
                    continue
                parsed.append(c)
                pages[c["id"]] = page
                paths[c["id"]] = catalog_dir / folder / f"{c['id']:03d}-{slugify(c['short_title'])}"
            chapters.append((chapter, folder, parsed))
        if len(pages) + len(errors) != len(entries):
            errors.append("some conjectures belong to no known chapter")
        if errors:
            raise SystemExit("\n".join(errors))

        titles = {c["id"]: c["title"] for _, _, parsed in chapters for c in parsed}
        for chapter, folder, parsed in chapters:
            for c in parsed:
                target = paths[c["id"]]
                settle_folder(catalog_dir, target, c["id"])
                copy_figures(pages[c["id"]], target, {f["file"] for f in all_figures(c)})
                write_json(target / "conjecture.json", c)
                write(target / "conjecture.md", render_conjecture(c, paths, titles))
                flat.append(
                    {
                        "id": c["id"],
                        "title": c["title"],
                        "teaser": c["teaser"],
                        "status": c["status"],
                        "being_tested": c["being_tested"],
                        "catalog": catalog["address"],
                        "chapter": chapter["id"],
                        "topics": c["topics"],
                        "path": target.relative_to(ROOT).as_posix(),
                    }
                )
            write(catalog_dir / folder / "README.md", render_chapter(catalog, chapter, parsed, paths))
        write(catalog_dir / "README.md", render_catalog(catalog, chapters))
        write_json(
            catalog_dir / "catalog.json",
            {
                "slug": catalog["address"],
                "number": catalog["number"],
                "title": catalog["title"],
                "published": catalog["published"],
                "url": f"{SITE}/{catalog['address']}",
                "chapters": [
                    {
                        "number": chapter["order"],
                        "slug": chapter["id"],
                        "title": chapter["title"],
                        "path": folder,
                        "conjectures": [c["id"] for c in parsed],
                    }
                    for chapter, folder, parsed in chapters
                ],
            },
        )
        print(f"{catalog['title']}: {len(pages)} conjectures in {len(chapters)} chapters")
    write(ROOT / "index.jsonl", "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in flat))


if __name__ == "__main__":
    main()
