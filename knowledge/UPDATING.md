# Keeping the knowledge base up to date

New entries are added on a schedule (a weekly run on the maintainer's computer, and
anyone can send a pull request). Every installed server downloads `knowledge/index.json`
from this repository every few hours, and the Pi Browser app reads it from this
repository each time it opens, so a pushed update reaches everyone without a new release.

## Steps for each update

1. Find what is new.
   - `python tools/check_sources.py` lists new videos on the official YouTube channel and
     new changes in the official developer repositories, and saves them to
     `knowledge/inbox.json`.
   - Then open the Pi blog (https://minepi.com/blog/) in a browser or with a web-fetch
     tool and note the posts dated after `last_checked` in `knowledge/state.json`. The
     blog blocks simple scripts, so it is checked this way.
2. Decide what each item needs.
   - It changes something an entry already covers (new KYC step, new node version, new
     SDK method): update that entry. Revise the text in both languages, add a `source:`
     line, and set `as_of` to the current month.
   - It is a new announcement or event: add an entry named
     `knowledge/docs/news-YYYY-MM-DD-short-name.md` with `category: news`, where the date
     is the announcement date. Link the related evergreen entry in the text if one exists.
   - Small things (typo fixes, reposted clips, ads): skip.
3. Follow the rules in `knowledge/README.md`: your own words, source links, dates, no
   prices or investment talk, nothing from inside the Pi app that needs a login, never
   ask for a passphrase. Use official sources for anything marked `official: yes`.
4. `python tools/build_knowledge.py --strict` (fix any entry it reports).
5. `python tools/check_sources.py --mark-seen` to record the inbox items as handled.
6. Commit the changed files and push to `main`. Installed servers and the Pi Browser app
   read `knowledge/index.json` from `main`, so nothing else needs to be published.
