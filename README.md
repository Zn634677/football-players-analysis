# Tracked Football Players: Sample Analysis (28 clubs, 803 players)

Analysis of squad and stats data collected for the Kora News site (kora-news.github.io).

**Tools:** Python (pandas), Excel.

**Important:** this is a sample of the players tracked on the Kora News site, as of a specific date. It is incomplete and not an official ranking: club totals cover tracked players only, and some figures may be out of date. Do not read it as official standings or compare it with official tables.

**Data:** `pl_players_raw.csv` (from the site's public JSON files, season 2026/27, stats through Nov 22-29, 2026).
Stats are league-only and not from the same date for every player, so comparisons use per-appearance numbers.

## Questions
1. Average age of the tracked players per club (sample only, not full squads)?
2. Who contributes most goals + assists per appearance (min. 8 appearances)?
3. How do goals split by position group?
4. Nationality mix of the tracked players per club?

## Cleaning steps
- Grouped about 30 messy Arabic position labels into GK / DEF / MID / WING / FWD.
- Parsed birth dates, computed age at 2026-11-29; 28 players have no birth date.
- Missing stats filled with 0 only when the player has no recorded appearances.

## Files
- `build_dataset.py`: JSON to CSV
- `clean_and_analyze.py`: cleaning and first analysis
- `pl_players_raw.csv`, `pl_players_clean.csv`: data
- `Football-Players-Dashboard.xlsx`: Excel dashboard with charts (sample data)
