# Implementing the design system on pycarinthia.com

How to bring this repo in line with the design system in this folder. Work in phases, one branch and one pull request per phase. Each phase ends with a local build (`uv run python tools/build.py --serve`), screenshots in light and dark mode at 1280×720 and 390×844, and a pass over the relevant items in the launch checklist (`website.md` §8).

## Files in this folder

| File | What it is |
| --- | --- |
| `README.md` | Brand book: story, voice, typography, colour, logo, shapes, motion, do & don't |
| `website.md` | Website blueprint: review findings, homepage structure, hero, RSVP pattern, people, first-meetup FAQ, CSS setup, migration map, launch checklist |
| `tokens.json` | Source of truth for all design tokens (colours light/dark, type, spacing, radii, shadows) |
| `tokens.css` | The same tokens as CSS custom properties, generated from `tokens.json` |
| `previews/*.html` | Static reference previews of each pattern. Open them in a browser; they load `../tokens.css` and the repo logo. They are references, not templates to copy verbatim |

The logo source stays `content/assets/logo.svg` (see the repo README).

## Where things live in this repo

- Stylesheet: `theme/pycarinthia/static/css/main.css`
- Templates (Jinja): `theme/pycarinthia/templates/` — `base.html` (head, header, footer), `index.html` (homepage), `article.html` (event pages), `events.html`, `recap.html`, `resources.html`, `organizers.html`, `page.html`
- Content: `content/events/`, `content/resources/` (Markdown with metadata, see repo README)
- Config: `pelicanconf.py`

## Phase 1 — CSS foundation (no template changes)

1. Load Plus Jakarta Sans (400/600/800) and IBM Plex Mono (400/500) in `base.html` (snippet in `website.md` §7). Self-host later if wanted.
2. In `main.css`, replace the four theme blocks with the token block from `tokens.css` (one definition per token using `light-dark()`, the existing `data-theme` toggle keeps working via `color-scheme`).
3. Rename variables per the migration map (`website.md` §7): `--muted` → `--ink-muted`, `--lake-dark` → `--lake-deep`, `--ice` → `--focus`, `--ice-light` → `--ice`, button variables → `--lake-fill`/`--on-lake-fill` and `--lake-deep`/`--snow`, `--radius` → `--radius-sm` etc.
4. Set `font-family: var(--font-sans)`; wordmark, kickers, dates → `var(--font-mono)`.
5. Replace all font weights with 400/600/800 (mono 400/500).
6. Negative tracking on headlines; hero `h1` max ~4.5rem.
7. New radii; remove the hero gradient bar (`.hero::after`) and the left-border style of `.recap-banner`.
8. Add the `prefers-reduced-motion` block.

Done when: the site looks like today but with the new fonts, radii and tokens, in both themes, with no visual regressions elsewhere.

## Phase 2 — Hero and RSVP

1. Rebuild the hero in `index.html` per `website.md` §2 and `previews/Hero.html`: headline with sky ink, lead sentence, next-meetup strip with glow badge and RSVP, a meetup photo on the right, ridgeline along the bottom. Handle the "no upcoming meetup" state.
2. Implement the RSVP pattern (`website.md` §3, `previews/RSVP.html`): one primary RSVP with a menu of the platforms, *Add to calendar* secondary, details and route as text links. Use `<details>`/`<summary>` or a small accessible menu; keyboard and screen-reader friendly.
3. Simplify the event card accordingly (`previews/EventCard.html`).

## Phase 3 — Homepage structure

Reorder and rebuild `index.html` into the six sections of `website.md` §1: Hero → What to expect (`FormatTiles` + `FirstMeetup` accordion) → Last meetup (`PhotoStrip`) → Get involved (three action cards, mailing list) → People (`Organizers`) → Sponsors. Move *Useful links* to the Resources page. Alternate `--paper` and `--mist` backgrounds; no two identical card grids in a row.

## Phase 4 — Other pages

Events list, event pages, recap pages, resources, about/organizers per `website.md` §6.

## Content still needed (ask the organizers, don't invent)

- Real photos from PyCarinthia #1 for the hero, photo strip and organizer cards (with consent).
- *Your first meetup* facts: talk language, timings, food, step-free access.
- One friendly line per organizer.
- Attendance numbers and attendee quotes — only once real data exists; until then leave those slots out.

Placeholders in brackets (`[...]`) in the previews and in `website.md` mark exactly these gaps.
