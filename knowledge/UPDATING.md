# Keeping the knowledge base up to date

New entries are added on a schedule (a weekly run on the maintainer's computer, and
anyone can send a pull request). Every installed server downloads `knowledge/index.json`
from this repository every few hours, and the Pi Browser app reads it from this
repository each time it opens, so a pushed update reaches everyone without a new release.

## What is watched (knowledge/sources.json)

| Source | What the checker reports |
|---|---|
| Pi blog (RSS feed) | new posts |
| Official YouTube channel | new videos |
| pi-apps/pi-platform-docs, pi-node/solohost | new commits |
| Official minepi.com guide pages (FAQ/support, KYC FAQs, safety, white paper, roadmap, Pi Node, Pi Browser, block explorer, Vibe Code, code of conduct) | a page whose visible text changed. Only a fingerprint (hash and length) is kept in `state.json`, never the text |
| Pi Community Wiki | pages edited since the last update. The wiki is written by moderators and is not an official statement |

Items that an entry already cites are not reported again.

## Steps for each update

1. Find what is new: `python tools/check_sources.py`. It saves the list to
   `knowledge/inbox.json`.
2. Decide what each item needs.
   - "Official page changed": open the page, then find the entries that cite it
     (`grep -l "<page url>" knowledge/docs/*.md`) and check them against the page. Fix
     anything that is now wrong in both languages, add or refresh the `source:` line date,
     and set `as_of` to the current month. If nothing an entry says changed, do nothing.
   - A wiki page edit: same as above for the `howto-*` entries that cite it. Keep it
     labelled as the Community Wiki.
   - It changes something an entry already covers (new KYC step, new node version, new
     SDK method, a renamed menu): update that entry the same way. How-to entries
     (`howto-*.md`) describe menus and steps, so check them when an app changes.
   - It is a new announcement or event: add an entry named
     `knowledge/docs/news-YYYY-MM-DD-short-name.md` with `category: news`, where the date
     is the announcement date. Link the related evergreen entry in the text if one exists.
   - Small things (typo fixes, reposted clips, ads): skip.
3. Follow the rules in `knowledge/README.md`: your own words, source links, dates, no
   prices or investment talk, only menu names and where they are from inside the Pi app
   (no screenshots, copied app text or personal data), never ask for a passphrase. Use
   official sources for anything marked `official: yes`.
4. `python tools/build_knowledge.py --strict` (fix any entry it reports).
5. `python tools/check_sources.py --mark-seen` to record the inbox items as handled
   (for changed pages this stores the new fingerprint).
6. Commit the changed files and push to `main`. Installed servers and the Pi Browser app
   read `knowledge/index.json` from `main`, so nothing else needs to be published.
