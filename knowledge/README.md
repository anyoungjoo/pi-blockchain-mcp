# Pi knowledge base

Plain-language entries about Pi Network, in Korean and English, that the
Wallet AI Mate server and the Pi Browser app search to answer questions.

**Unofficial.** These are community summaries written in our own words, each
with links to its sources and the date it describes. They are not made by or
affiliated with the Pi Core Team. When an entry and an official Pi
announcement disagree, the official announcement wins.

## How it is used

- `docs/*.md` holds one entry per topic.
- `python tools/build_knowledge.py` checks every entry and writes
  `knowledge/index.json`.
- Running servers download `index.json` from this repository every few hours,
  so new or corrected entries reach every installed copy without a new release.
- New announcements are added over time as `news-YYYY-MM-DD-name.md` entries
  (category `news`), and existing entries are revised when things change. See
  `UPDATING.md` for the steps and `sources.json` for the channels that are watched.

## Rules for entries

- Write in your own words. Do not paste text from websites, videos or the Pi
  app. A short quote (under 15 words) with its source is fine.
- How-to entries (`howto-*.md`) may name the Pi app's menus, buttons and fields and
  say where they are, as checked in the app on a stated date. No screenshots, no
  copied app text and nothing personal (balances, addresses, names).
- The Pi Community Wiki is written by moderators and is not an official statement.
  Say so in the text when you rely on it, and set `official: no` when it is the
  main source.
- Use public sources only, and link each one. Prefer official Pi sources
  (minepi.com and its blog, the whitepaper, the official social accounts and
  YouTube channel, github.com/pi-apps). Set `official: no` when the main facts
  come from elsewhere.
- Put a date on anything that can change ("as of 2025-02").
- No price predictions, investment advice or rumours.
- Never tell anyone to share a passphrase or secret key.

## Entry format

```
---
id: lockups                      # same as the file name, lowercase-and-dashes
category: wallet                 # basics, mining, kyc-mainnet, wallet, node,
                                 # developers, ecosystem, partners, roadmap,
                                 # safety, technology, history, news
title_ko: 락업
title_en: Lockups
tags: lockup, 락업, 잠금, unlock, 해제일
official: yes
as_of: 2026-12
summary_ko: 한두 문장 요약.
summary_en: One or two sentence summary.
source: Source title | https://full.url | 2025-03-14
---

## 한국어
본문 (짧은 단락과 "- " 목록)

## English
Body (short paragraphs and "- " lists)
```
