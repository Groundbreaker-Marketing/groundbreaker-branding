# Groundbreaker brand, 2027: LIVE since 2026-12-30

Ashley approved the look on 2026-12-29 and had it switched on 2026-12-30. Live on the website, newsletter,
podcast cover, YouTube, Facebook and the Google profile. Use this folder for all new Groundbreaker work.
The internal and client dashboards moved on 2026-12-30: `../dashboard-kit` v1.4.0, and `ads-ops/call-tracking/worker/src/brand.js` for the client dashboards. The Access and client review pages moved the same day.

The full guide is `Groundbreaker-Brand-Guide.pdf` (13 pages). The rules in short:

| Color | Hex | Use |
|---|---|---|
| Night Forest | `#0D2925` | Main dark background, all dark text |
| Pine | `#2C5A4D` | Second green: panels, charts, icons |
| Pale Mint | `#DDF4EC` | Type and the logo on dark green, thin rules, small highlights. Never the background of a section, panel or page (Ashley, 2027-01-01): use white or light gray `#F4F6F5` |
| Berry | `#8C2F47` | The accent, about 10%: one berry thing per piece |
| Lime | `#CDEC60` | The cut in the GM mark and small highlights only |

- **Fonts:** Gloock for headlines (one weight, upper and lowercase, 24 px or larger). Source Serif 4 Semibold (600) for big numbers: prices, stats, dashboard figures (Ashley, 2026-12-30: Gloock numbers are hard to read). DM Sans for the rest.
- **Logo lettering (Ashley, 2027-01-01):** "Groundbreaker" over "Marketing" in Gloock, capital M, letter spacing opened
  0.05 em so no letters touch, Marketing at 104 against 128. Josh found the first version (lowercase m, tight spacing)
  hard to read. `source/logo.py` rebuilds the files (`pip install fonttools uharfbuzz`; the font is in `source/fonts`).
- **Logo:** `logos/full-logo` and `logos/gm-mark`, named by background: on-dark, on-light, on-berry, one-color-dark,
  one-color-white. Full logo 140 px minimum; below that use the mark alone. Clear space is a third of the mark's width.
- **Shape:** the angled cut from the GM mark, oversized. No leaves, ferns, shadows or clip art.
- **Berry** never touches Pine and is never text on either green. **Lime** is never text on mint or white.
- **Photos:** our own and our clients' only. No stock, no AI-made people or job sites.
- **Tagline:** "Build Your Blue Collar Legacy" is retired (2026-12-29). Home page headline: "Marketing for septic and excavation
  companies". Hook for ads and banners: "Everything we know, free. Or done for you, with a return you can count."
- **Podcast:** `podcast/` holds the approved cover and YouTube banner. "The #2 Septic" on one line, speech bubbles under it:
  Pod on mint, Cast on berry.
- **Copy:** no em dashes, US spelling, every number has a time period and a "before".

`source/guide.py` rebuilds the guide PDF (needs Chrome and `~/apps/groundbreaker-website` for two photos). `cover.mjs` and
`youtube-banner.mjs` hold the podcast art layouts. `kit2.py` and `mix5.py` are from the 2026-12-29 design session; `kit2.py`
(the logo maker) still points at that session's temp folder. Font: Gloock, open license.
