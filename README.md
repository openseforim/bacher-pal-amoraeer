# Wilhelm Bacher, *Die Agada der palästinensischen Amoräer*: German and English

A reading edition of Bacher's collection of the aggadah of the Amoraim of the Land of Israel, sage by sage (3 volumes, Strassburg 1892, 1896, 1899), with an
English translation beside the German text. Live: <https://openseforim.org/bacher-pal-amoraeer/>. The state is on the index page.
It continues [*Die Agada der Tannaiten*](https://openseforim.org/bacher-tannaiten/).

## Sources

- German text: Igor Mendel Itkin (ed.), *Wilhelm Bacher – digital transcriptions*, version 1.0.1 (2026), <https://github.com/mitkin89/bacher-works>, CC BY 4.0.
  It is compared with the scan piece by piece; the corrections are in `data/corrections.json`.
- Scans: Internet Archive, `dieagadaderpalas01bach`, `02`, `03` (public domain). Image = printed page + 20 (vol. I), + 12 (vol. II), + 16 (vol. III).
- English: translated with AI models, each piece read a second time against the German and the scan.

## Files

| Path | Content |
|---|---|
| `BRIEF.md` | rules for a translator and a reviewer |
| `data/plan.json`, `data/layout.json` | the chapters; the pages of the site with their sections (`scripts/plan.py`) |
| `data/pieces/` | work files of the translators (not in git) |
| `data/entries/<slug>/de.json`, `en.json` | the finished sections |
| `data/tannaiten-pages.json` | page of *Die Agada der Tannaiten* -> address in its reader |
| `docs/scans/` | page images, 820 px wide (`py -3.13 scripts/images.py 1 12-22`: volume, pages) |

## Work on a new section

1. `py -3.13 scripts/images.py 1 12-22` (volume, pages); `py -3.13 scripts/pieces.py split 3:yannai --auto` (number and slug: `data/layout.json`).
2. A translator, then a reviewer (`BRIEF.md`). `py -3.13 scripts/pieces.py merge yannai`.
3. `py -3.13 scripts/build_site.py`; push (GitHub Actions publishes).

## State

In work since 31-Dec-2026. The indexes and the tables of contents of the print are not included.

Licence: texts and translation CC BY-SA 4.0, code MIT.
