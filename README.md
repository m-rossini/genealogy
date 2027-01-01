# genealogy

Family history for the Marcos Tengelmann tree, kept as a GEDCOM export
(`familia_marcos.ged`, not committed: it contains living people's data).

## Source search

`tools/source_search.py` parses the GEDCOM, builds a prioritized list of
searches across reputable sources, merges findings recorded in
`reports/findings/*.json`, scores every match with a confidence percentage
(name 30, date 30, place 15, relations 25) and writes one Markdown report with
the matches plus the next batch of searches. Archive entry points per country
are listed in [docs/sources.md](docs/sources.md).

```bash
python3 tools/source_search.py status                # counts + pivot sources
python3 tools/source_search.py plan --limit 20       # write the task list
python3 tools/source_search.py report                # score findings -> report
python3 tools/source_search.py report --new-only     # only findings since last run
```

The pipeline is deterministic from the GEDCOM plus the findings files, so it can
be re-run later (when the sources have more data) and widened person by person.
A finding is one JSON object or list in `reports/findings/`:

```json
{
  "person": "@I61@",
  "source": "WikiTree",
  "url": "https://www.wikitree.com/genealogy/ROSSINI",
  "title": "Giovanni Rossini, 26 Mar 1883 Attigliano",
  "snippet": "what the page actually says",
  "searched_at": "2027-01-01",
  "record": { "name": "Giovanni Rossini", "birth": "26 MAR 1883",
              "place": "Attigliano, Umbria, Italia", "relations": [] }
}
```

Living people are redacted in the committed report (public repo). Run
`report --include-living --out reports/local/source_search_full.md` for a full
local copy; `reports/local/` is gitignored.
