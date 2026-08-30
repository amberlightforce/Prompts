# Secrets of Strixhaven — Magic Story Index

The complete story arc for *Secrets of Strixhaven* (set release: April 24, 2026),
published on the official Magic: The Gathering site.

The stories themselves are copyrighted by Wizards of the Coast, so their full
text is not stored in this repository. To keep your own personal hard copies,
run the archiver script from the repo root:

```bash
pip install requests beautifulsoup4 markdownify
python tools/archive_story.py --list strixhaven/stories.txt --out strixhaven/archive
```

That downloads each story listed in [`stories.txt`](stories.txt) and saves it
as a markdown file (with title, author, and date front matter) into
`strixhaven/archive/`, which is git-ignored so the copies stay local to you.
You can also pass one or more story URLs directly to the script.

## Main Episodes

by K. Arsenault Rivera

| # | Title | Published | Link |
|---|-------|-----------|------|
| 1 | Penmanship Practice | 2026-03-23 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-episode-1-penmanship-practice) |
| 2 | Travels and Travails | 2026-03-24 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-episode-2-travels-and-travails) |
| 3 | Asunder | 2026-03-25 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-episode-3-asunder) |
| 4 | Something to Offer | 2026-03-26 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-episode-4-something-to-offer) |
| 5 | Breaking Point | 2026-03-28 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-episode-5-breaking-point) |
| 6 | Two, Three, Five, Seven | 2026-03-30 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-episode-6-two-three-five-seven) |

Five Strixhaven second-years — Lluwen, Tam, Kirol, Sanar, and Abigale — are
scattered across Arcavios on field studies when strange behavior among the
archaics escalates into a crisis at Titan's Grave, drawing in Oracle Jadzi,
Professor Fel, and the Planeswalkers Chandra Nalaar and Ajani Goldmane.

## Side Stories

| Title | Author | Published | Link |
|-------|--------|-----------|------|
| Off the Record | Valerie Valdes | 2026-03-09 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-off-the-record) |
| A Living Flame | Aysha U. Farah | 2026-04-02 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-a-living-flame) |
| Field Studies in a Future Tense | Seanan McGuire | 2026-04-03 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-field-studies-in-a-future-tense) |
| The Math of More | Alison Lührs | 2026-04-06 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-the-math-of-more) |
| Winnowing Season | Emma Mieko Candon | 2026-04-08 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-winnowing-season) |
| Down to the Lake, Alone | Isaac Fellman | 2026-04-09 | [read](https://magic.wizards.com/en/news/magic-story/secrets-of-strixhaven-down-to-the-lake-alone) |

- **Off the Record** — Silverquill journalist Jilesa Clarus is manipulated by
  the mysterious Professor Zarek into helping him steal a Blood Age tome.
- **A Living Flame** — Phyrexian-invasion survivor Rootha Squallheart faces a
  rogue whale elemental at Summitfest alongside Dean Nassari.
- **Field Studies in a Future Tense** — Quintorius Kand returns to Strixhaven
  chasing evidence of an ancient "Coin Empire" and crosses paths with Stella Lee.
- **The Math of More** — Ravnica-based graduate Zimone Wola duplicates herself
  to cope, and uncovers a duplicate Multiverse tied to Chandra.
- **Winnowing Season** — At the Forum of Amity, Killian Lu watches two duelists
  reinvent ritual combat as communion instead of victory.
- **Down to the Lake, Alone** — Witherbloom's Dina leads three grieving
  students against the Devotion, a spirit that preys on grief.

## Build Your Own Adventure

An original choose-your-own-adventure retelling of the arc lives in
[`adventure/`](adventure/README.md) — three campaigns, branching scenes, and
multiple complete endings, with every male character reimagined as a trans
woman. Start at [`adventure/README.md`](adventure/README.md).

## Related Reading

- [The Legends of Secrets of Strixhaven](https://magic.wizards.com/en/news/magic-story/the-legends-of-secrets-of-strixhaven) — Lauren Bond & Laurel Pratt
