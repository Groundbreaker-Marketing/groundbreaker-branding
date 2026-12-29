# Groundbreaker brand, 2027: approved, NOT LIVE YET

Ashley approved this look and the guide on 2026-12-29. **Until switch day, everything public stays on the
current brand** (`../logos`, `../tokens`, `../dashboard-kit`). Do not point any live site, dashboard, email or
social profile at this folder before then. Rollout plan: https://claude.ai/artifact/Et6pbEYBjtM6KnbN24FZq5

The full guide is `Groundbreaker-Brand-Guide.pdf` (13 pages). The rules in short:

| Color | Hex | Use |
|---|---|---|
| Night Forest | `#0D2925` | Main dark background, all dark text |
| Pine | `#2C5A4D` | Second green: panels, charts, icons |
| Pale Mint | `#DDF4EC` | Light backgrounds, type on dark green |
| Berry | `#8C2F47` | The accent, about 10%: one berry thing per piece |
| Lime | `#CDEC60` | The cut in the GM mark and small highlights only |

- **Fonts:** Gloock for headlines and big numbers (one weight, upper and lowercase, 24 px or larger). DM Sans for the rest.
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
