# Claude Conjectures, structured

A structured copy of [Claude Conjectures](https://conjectures.claude.com/genome-gazing), Anthropic's
catalog of candidate discoveries in biology, laid out for working on the entries with LLMs.

This is an unofficial copy. The conjectures have not been peer reviewed, and most have not been
confirmed by experiment. The site is the authority, and it may have newer versions.

## Layout

```
index.jsonl                         one line per conjecture: title, teaser, status, topics, path
schema/conjecture.schema.json       the exact structure of conjecture.json
catalogs/
  genome-gazing/                    catalog
    README.md, catalog.json         its chapters and the conjectures in them, in order
    01-genetic-codes/               chapter
      README.md                     table of its conjectures
      004-a-candidate-23rd-amino-acid/
        conjecture.json             every field, for programs
        conjecture.md               the same content, for reading and prompting
        figures/                    the figures it cites
        notes/                      optional: your own work, never overwritten
scripts/                            fetch, build, check
```

Start with the [Genome Gazing catalog](catalogs/genome-gazing/README.md).

## Structure of an entry

Every `conjecture.json` has the same keys, and every `conjecture.md` has the same headings in the
same order. Missing content is `null`, `[]` or `_None._`, never a missing key or heading.

| Field | Content |
|---|---|
| `title`, `teaser`, `significance`, `summary` | The conjecture, what it would mean, and the case for it |
| `status`, `being_tested`, `outcome` | `conjecture` or `finding` (supported by experiment), and any test result |
| `evidence[]` (E1, E2, ...) | One claim each, with text, figures, limitations and protocol |
| `validation[]` (V1, ...) | Laboratory experiments, in the same shape as evidence |
| `follow_ups` (Q1, ...) | Open questions and why they matter |
| `data_sources[]` (D1, ...) | Datasets, with linked accessions |
| `references[]` | Numbered; `[3]` in any text cites number 3 |
| `related[]` | IDs of related conjectures |
| `source` | URL, version, dates, content hash and citation |

IDs are the site's own permanent numbers, so conjecture 4 is always conjecture 4. With the labels,
any part can be addressed precisely: "conjecture 4, E2, limitations". The E, V, Q and D labels
were added here and follow the order of one version, so they can shift when an entry is updated.

## Updating

Needs [uv](https://docs.astral.sh/uv/).

```
uv run scripts/fetch.py     # download new or changed files into .cache/
uv run scripts/build.py     # regenerate catalogs/ and index.jsonl
uv run scripts/check.py     # validate everything
```

The build rebuilds the site's original text from the parsed fields and stops on any difference. It
leaves files it didn't generate alone, so keep your own work in `notes/` inside an entry's folder.

## Rights

The conjecture texts and figures are © Anthropic PBC. The site describes the catalog as open, but
when this copy was made (December 17, 2026) no reuse license for the texts was found on it. This
repository therefore doesn't grant one. To cite an entry, use its `source.cite_as`.
