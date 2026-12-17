# /// script
# requires-python = ">=3.11"
# dependencies = ["jsonschema==4.25.1"]
# ///
"""Check every conjecture against the schema and against the rest of the repo.

Works on the committed files alone; .cache/ isn't needed.

    uv run scripts/check.py
"""

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
HEADINGS = [
    "Teaser", "Significance if true", "Summary", "Outcome", "Evidence", "Validation",
    "Follow-ups", "Data sources", "References", "Related conjectures", "Acknowledgments",
    "Disclosure", "Cite as",
]  # fmt: skip


def main() -> int:
    schema = json.loads((ROOT / "schema/conjecture.schema.json").read_text("utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    files = sorted(ROOT.glob("catalogs/*/*/*/conjecture.json"))
    entries = {path: json.loads(path.read_text("utf-8")) for path in files}
    ids = {c.get("id") for c in entries.values()}
    problems = []

    for path, c in entries.items():
        folder = path.parent
        where = folder.relative_to(ROOT).as_posix()
        schema_errors = list(validator.iter_errors(c))
        if schema_errors:
            problems += [f"{where}: {e.json_path}: {e.message[:200]}" for e in schema_errors]
            continue

        def check(ok: bool, message: str, where: str = where) -> None:
            if not ok:
                problems.append(f"{where}: {message}")

        chapter = f"{c['chapter']['number']:02d}-{c['chapter']['slug']}"
        check(folder.name.startswith(f"{c['id']:03d}-"), "folder name doesn't start with the ID")
        check(folder.parent.name == chapter, "folder is in the wrong chapter")
        check(set(c["related"]) <= ids, "related conjecture is missing")

        sections = c["evidence"] + c["validation"]
        figures = [c["main_figure"], *(f for s in sections for f in s["figures"])]
        check([f["number"] for f in figures] == list(range(1, len(figures) + 1)), "figure numbers")
        if c["outcome"] and c["outcome"]["figure"]:
            figures.append(c["outcome"]["figure"])
        on_disk = {f"figures/{p.name}" for p in (folder / "figures").iterdir()}
        check({f["file"] for f in figures} == on_disk, "figure files don't match the figures listed")

        labels = {s["label"] for s in c["data_sources"]}
        used = {d["source"] for s in sections for d in s["protocol"]["data"]} - {None}
        check(used <= labels, "unknown data source label")
        prose = {k: v for k, v in c.items() if k != "references"}
        cited = {int(n) for n in re.findall(r"\[(\d{1,3})\]", json.dumps(prose))}
        check(cited <= {r["number"] for r in c["references"]}, "citation without a reference")

        text = (folder / "conjecture.md").read_text("utf-8")
        check(re.findall(r"^## (.+)$", text, re.M) == HEADINGS, "conjecture.md headings differ")
        for link in re.findall(r"\]\(((?:\.\./|figures/)[^)]+)\)", text):
            check((folder / link).exists(), f"broken link {link}")

    index = [json.loads(line) for line in (ROOT / "index.jsonl").read_text("utf-8").splitlines()]
    listed = {ROOT / e["path"] / "conjecture.json": e["id"] for e in index}
    if listed != {path: c["id"] for path, c in entries.items()} or len(index) != len(ids):
        problems.append("index.jsonl doesn't match the conjecture folders")
    in_catalogs = [
        i
        for path in ROOT.glob("catalogs/*/catalog.json")
        for chapter in json.loads(path.read_text("utf-8"))["chapters"]
        for i in chapter["conjectures"]
    ]
    if sorted(in_catalogs) != sorted(ids):
        problems.append("catalog.json files don't match the conjecture folders")

    print("\n".join(problems) or f"{len(entries)} conjectures OK")
    return 1 if problems or not entries else 0


if __name__ == "__main__":
    sys.exit(main())
