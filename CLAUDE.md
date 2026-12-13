# Juz a Day: notes for Claude

Read this first in every session. It is the full hand-over of how this app was built and the decisions behind it.

## What the app is
A free, offline-capable web app (PWA) for reading **and understanding** the Quran in 30 days: one juz a day, split into ~15-minute blocks anchored to the five daily prayers plus one after tarawih. Built for the owner's own use first, Ramadan 2027 (expected to start 8 Feb 2027). It may be shared publicly later, for free.

Tagline: **"Juz a Day: understand it, not just recite it."** Always write the name as "Juz a Day"; use `juzaday` only where spaces aren't allowed.

Live at **https://juzaday.github.io** (GitHub Pages, served from `main`, root). Pushing to `main` deploys in a minute or two.

## Ground rules from the owner
- **Anonymity:** the owner's name must never appear on the app, in this repo, in commits or in public text. The repo lives under the `juzaday` organization for that reason.
- **Honest feedback:** be direct; push back when an idea is weak or a claim is wrong. Verify facts (counts, references) against the data before stating them.
- **No interpretation of our own:** story threads are verse references plus short factual labels only. Thematic tags (patience, mercy…) were deliberately left out; if ever added, take them from an established index.
- **Non-commercial:** translations come under Tanzil's non-commercial terms. No ads, paywalls or paid tiers without first getting publisher permission. Check Ibn Kathir (English) licensing before any wide public promotion.
- **Track every improvement in `IMPROVEMENTS.md`.** When the owner sends a note, add it to the Inbox with the date, then work through it.

## Files
- `index.html`: the whole app (HTML, CSS, JS in one file). Views: Today, Map, Stories, 30 days, More (settings, offline, backup, sources). A full-screen reader opens blocks and story passages; Ibn Kathir opens in a bottom sheet.
- `sw.js`: service worker. Pre-caches the app shell, fonts, `data/surahs.json`, `data/map.json` and all 30 `data/juz/*.json`; caches `data/ik/*.json` on demand. **Bump `const V="juzday-vN"` on every release** so installed phones pick up the change.
- `manifest.webmanifest`, icons, `fonts/` (Amiri Quran, Inter, Lexend: all self-hosted for offline).
- `data/juz/N.json`: `{j, v:[{s, a, ar, en, ms, mk}]}` = surah, ayah, Arabic, English, Malay, Al-Mukhtasar.
- `data/ik/N.json`: Ibn Kathir keyed `"s:a"` → `{t: text}` or `{see: ayah}` when one commentary covers several verses.
- `data/surahs.json`: 114 surahs `{n, t (translit), tr (English name), ar, c (verse count), ty (meccan/medinan)}`.
- `data/map.json`: per juz, list of `[surah, firstAyah, lastAyah, widthPercent]` segments for the Map tab.
- `tools/`: data build and browser tests (see below).

## Data sources
| Field | Source | Route |
|---|---|---|
| Arabic (Uthmani) | Quran.com / Quran Foundation API `GET /api/v4/quran/verses/uthmani` | Replaced the earlier quranenc text on 2026-12-11; all 6,236 verses identical to Quran.com. Letters were already the same; only mark encoding differed. |
| English | Saheeh International (Tanzil) | npm `quran-json` package |
| Malay | Abdullah Muhammad Basmeih (Tanzil) | `fawazahmed0/quran-api`, edition `msa-abdullahmuhamma` |
| Al-Mukhtasar (EN) | Tafsir Center for Quranic Studies | `spa5k/tafsir_api`, `en-tafsir-al-mukhtasar` |
| Ibn Kathir (EN, abridged) | via Quranic Universal Library | `spa5k/tafsir_api`, `en-tafisr-ibn-kathir` (sic) |

No Malay tafsir source was reachable. Juz boundaries: standard Madani (see `JS` arrays in `index.html` and `tools/make_data.py`).

## Rebuilding data
1. Download raw sources into a scratch folder: `quran-json` chapters (`dist/chapters/en/*.json`), tafsir files `tafsir/<edition>/<surah>.json` from raw.githubusercontent.com/spa5k/tafsir_api, Malay `editions/msa-abdullahmuhamma.min.json` from raw.githubusercontent.com/fawazahmed0/quran-api/1/.
2. `python3 tools/make_data.py <rawdir> <repo>` writes `data/juz`, `data/ik`, `data/surahs.json`.
3. Overwrite every `ar` field with Quran.com's `text_uthmani` (needs api.quran.com allowed in network settings), then regenerate `data/map.json` (widths = share of Arabic characters per surah within the juz).
4. Check: 6,236 verses; first verse of juz 2 is 2:142, juz 16 is 18:75, juz 30 is 78:1; the Amiri Quran font covers every character.

## Testing
Serve the repo root (`python3 -m http.server 8765`) and run `tools/test_core.py`, `tools/test_stories.py`, `tools/test_map.py` (Playwright, iPhone-sized viewport). They save screenshots to `shots/` and print page errors; expect `errors []`. Look at the screenshots before pushing.

## Decisions log
- Format: personal web app first, native app later only if it proves itself. Offline via service worker; progress in `localStorage` with copy/paste backup.
- Blocks: Full track = 3 recitation blocks (split by Arabic length) + 2 understanding blocks (split by English length) + stories/reflection; Understanding track = 2 + 1. Tafsir is on demand per verse: reading all of Al-Mukhtasar for a juz takes about an hour, far beyond 15 minutes.
- Stories: 34 threads in 3 tabs (Prophets / People and nations / The Prophet's life ﷺ); all 97 references range-checked.
- Name: "Juz a Day" chosen over Tadabbur Daily, Unfold 30, Nur Unfolds and others (no "Quran" in the name, not a person's name).
- Arabic display font: Amiri Quran. Matching Quran.com's look exactly would need QPC Hafs or QCF fonts (parked).
