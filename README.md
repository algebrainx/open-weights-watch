# open-weights-watch

A dated, sourced log of changes to **licences, access and laws** for open-weight AI models, for people who want to know what is actually happening instead of what a viral post claims.

*Deutsch: [README.de.md](README.de.md)*

- Every entry has a **status** (proposed, enacted, in force, observed, unverified), a **confidence** (confirmed, reported, unverified), a date, the date it was **last checked**, and its **sources**.
- Rumors are logged as rumors. Where sources disagree, the entry says so under "Disputed / open".
- One data file ([`data/entries.json`](data/entries.json)), one script, standard library only, Python 3.8+.
- Current entries: [ENTRIES.md](ENTRIES.md). Static page: `docs/index.html` (works from `file://`, can be served with GitHub Pages).

**This is not legal advice.** It is a reading list with honesty labels. Bills are not laws; press reports are not primary sources.

## Use

```bash
git clone https://github.com/algebrainx/open-weights-watch && cd open-weights-watch
python watch.py validate      # check the data file
python watch.py build         # regenerate docs/index.html and ENTRIES.md
python watch.py links         # check every source URL still answers (needs network)
python watch.py stale --days 30   # entries not re-checked for 30 days (exit 1 if any)
python -m unittest discover -s tests
```

## Rules for an entry

1. **Cite sources.** At least one `https://` source per entry, typed `primary` (law text, official site, model hub), `press`, `blog` or `social`.
2. **`enacted` / `in-force` and `confidence: confirmed` need a primary source.** The validator enforces this.
3. **Say what you do not know.** Use `confidence: unverified` and the `disputed` field instead of picking a side when sources conflict.
4. **Date everything.** `date` is when the event happened, `checked` is when you last looked. Re-check and bump `checked` instead of silently rewriting.
5. After editing, run `python watch.py build` and commit the generated files (a test fails if they are stale).

## Entry fields

| Field | Values |
|---|---|
| `category` | `law`, `access`, `license`, `release`, `rumor` |
| `status` | `proposed`, `enacted`, `in-force`, `withdrawn`, `observed`, `unverified` |
| `confidence` | `confirmed`, `reported`, `unverified` |
| `sources[].type` | `primary`, `press`, `blog`, `social` |

## Limits

- Coverage is whatever someone has checked and added, so absence of an entry means nothing.
- Link checks only show that a page answers, not that its claims are true.
- Maintained by hand. Pull requests with sources are welcome.

MIT licence.
