# PyCarinthia website — notes for coding agents

Static site for PyCarinthia (Python & AI community in Carinthia), built with Pelican. Build and serve locally with `uv run python tools/build.py --serve` (see README.md).

## Design

The site follows the design system in `docs/design-system/`.

- Read `docs/design-system/README.md` (brand book) and `docs/design-system/website.md` (website blueprint) before any UI change.
- For the redesign, follow the phases in `docs/design-system/IMPLEMENTATION.md` — one phase per branch and pull request.
- Use only tokens from `docs/design-system/tokens.json` (mirrored in `tokens.css`). Don't introduce new colours, font weights or radii.
- `docs/design-system/previews/*.html` are visual references, not templates to paste.
- Fonts: Plus Jakarta Sans 400/600/800 and IBM Plex Mono 400/500 only.
- One primary button per view, one sky-ink phrase per headline, glow at most once per screen.
- Never invent content (photos, attendee numbers, quotes, event facts). Leave a visible `[placeholder]` and list it in the PR description.
- Before calling a task done: build locally, check light and dark mode at desktop and mobile widths, and go through the launch checklist in `website.md` §8.
