# Ferrykeep Lead Scorer

## Video Demo: https://youtu.be/V4-USY24IHI

#### Description
Ferrykeep Lead Scorer is a small command-line tool I built in Python for my CS50P final project. The idea came directly from my own outbound work for Ferrykeep, where I kept running into the same annoying bottleneck: looking at a CSV of e-commerce stores, trying to figure out which domains were actually real storefronts, glancing at category and contact clues, and deciding who to email first. Doing that by hand gets messy fast, especially when URLs arrive with tracking parameters, mixed casing, missing schemes, or outright junk entries.

Instead of building a heavy web scraper or over-engineering a database before I even knew the rules worked, I wanted a straightforward CLI script that reads a CSV file, cleans up the addresses, labels the lead fit, assigns a practical priority score and tier, and drops everything into a JSON file I can inspect or feed into the next step.

#### What Each File Does
* `project.py` holds the actual logic and CLI flow. `normalize_domain` strips protocols, `www.` prefixes, paths, and casing noise so duplicate-looking store links collapse to a single domain (or `""` if the input is garbage). `classify_lead_signal` looks at category, email, and country metadata to return `high_fit`, `medium_fit`, or `low_fit`. `score_outreach_priority` takes that normalized domain and signal and returns a `(score, tier)` pair, where tiers are `high`, `medium`, or `low`. The CLI side parses the CSV and writes the `-o` JSON output.
* `test_project.py` has my unit tests (`test_normalize_domain`, `test_classify_lead_signal`, and `test_score_outreach_priority`) so I can check edge cases without running the whole CSV pipeline every time.
* `README.md` is where I keep the overview, demo link, usage notes, and design trade-offs.

#### Design Choices and Why I Made Them
One early decision was keeping the three core functions free of file reads and prints. Earlier in the course I noticed how hard it is to test functions that mix `open()` calls with business logic, so separating parsing and JSON output from normalization and scoring made `pytest` much cleaner.

Another trade-off was not crashing the whole run on a bad row. In real outreach lists there is always a typo like `invalid_store` or a blank field. Returning a `0` score and `"low"` tier lets the export finish so I can review or filter bad rows later instead of losing the rest of the batch. I also kept the JSON fields simple (`domain`, `input`, `signal`, `score`, `tier`) rather than inventing a nested schema before I needed one.

#### How to Run It
I wrote and tested this in Codespaces with Python 3, using `pytest` for checks:

```bash
python project.py sample_leads.csv -o out.json
pytest -v test_project.py
