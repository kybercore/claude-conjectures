# Working in this repository

A structured copy of the Claude Conjectures catalogs. Layout and field meanings are in `README.md`;
the exact structure is in `schema/conjecture.schema.json`.

## Finding and reading

- Search `index.jsonl` first (one line per conjecture, with its `path`). Don't read all the entries.
- A conjecture's folder starts with its zero-padded ID: `catalogs/*/*/004-*/`.
- Read `conjecture.md` to work on an entry. Use `conjecture.json` in code. They hold the same content.
- Figures are mostly SVG. `alt` and `caption` describe them, so opening the file is rarely needed.

## Handling the content

- `status: conjecture` means unconfirmed. Don't present it as established, and weigh each section's
  limitations along with its claim.
- Name parts by ID and label: "conjecture 4, E2". Cite with `source.cite_as`, including the version.
- Reference fields other than `citation` are null when a reference has an unusual format. `citation`
  is always complete.
- A `null` source in `protocol.data` means the site named data it doesn't list under data sources.

## Writing

- Don't edit `README.md` or `catalog.json` under `catalogs/`, `conjecture.json`, `conjecture.md`,
  `figures/` or `index.jsonl`. The build overwrites them; change `scripts/build.py` instead.
- Put analyses, code and results in `notes/` inside the conjecture's folder, and state which
  `source.version` they are based on.
- After changing a script or the schema, run `uv run scripts/build.py` and `uv run scripts/check.py`.
- If the build reports a format error, the site's format has changed. Extend the parser and the
  schema; don't loosen the round-trip check.
