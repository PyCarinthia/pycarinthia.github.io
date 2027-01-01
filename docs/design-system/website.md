# Website

The blueprint for pycarinthia.com: what the site should do, how each page is built, how to set up the CSS, and what to check before launch. It is based on a review of the current site (November 2026) — every rule below fixes something found there.

**Goal:** a modern, approachable community site. A first-time visitor should know within five seconds *when the next meetup is*, *that people like them go there*, and *how to come along*.

## What the review found

| Today | Why it hurts | Fix (section) |
| --- | --- | --- |
| No people on the homepage — the hero shows only the logo, photos sit in the recap | A community sells the room and the people, not the topic | People first (§4) |
| Inter is named in the CSS but never loaded; weights 750–900 | Most visitors see a system font; the wordmark looks different on every OS | CSS setup (§7) |
| Headlines up to 6rem with `letter-spacing: 0` | Looks loose and dated | Typography in the brand book |
| Blue only, 6px corners everywhere, gradient hero + gradient bar | Tidy but cool, closer to an agency than a meetup | Glow, radii, photo hero (§2) |
| Seven homepage sections, three identical 4-card grids | Monotonous, long; nothing stands out | Homepage structure (§1) |
| Six equal buttons on the next-meetup card | No clear action; choice paralysis | RSVP pattern (§3) |
| Hero 82% of the screen, right side nearly empty, meetup info below the fold | The most important fact needs a scroll | Hero (§2) |
| No answers for newcomers | People who have never been don't know if they belong | Your first meetup (§5) |
| No `prefers-reduced-motion`; recap banner with coloured left border | Accessibility gap; dated pattern | Motion, shapes in the brand book |
| Theme tokens defined four times; `--ice` is mid-blue, `--ice-light` is light | Hard to maintain, confusing names | CSS setup (§7) |

## 1 · Homepage structure

Six sections, each with a different layout. Order:

1. **Hero** — headline, one sentence, the next meetup (date, place, RSVP), a large meetup photo. → §2
2. **What to expect** — the four formats as large numbered tiles (`FormatTiles`), followed by the *Your first meetup* accordion. → §5
3. **Last meetup** — photo mosaic of the last event (`PhotoStrip`), one or two attendee quotes once collected, link to the recap and talk slides.
4. **Get involved** — three large action cards: *Give a talk*, *Host or sponsor*, *Join the mailing list*. The mailing-list form can sit inline here.
5. **The people behind it** — organizer cards with photo and a line like "Say hi to us at the door" (`Organizers`), plus the Code of Conduct link.
6. **Sponsors** — logos on white cards, one line asking for venue, food or drinks.

Footer as today (`--lake-deep` band), with the ridgeline along its top edge.

**Moved off the homepage:** *Useful links* → the Resources page. *Everyone welcome* → merged into the hero sentence and *Your first meetup*.

**Layout rhythm:** hero (split with photo) → tiles + accordion → mosaic → three big cards → people cards → logos. Never two identical card grids in a row; alternate `--paper` and `--mist` backgrounds.

## 2 · Hero

- **Left (≈55%)**: eyebrow in mono (`PYTHON & AI · KLAGENFURT`), headline with sky ink — *The Python and AI community **by the lake.*** — max. 72px, one sentence in `lead` style (*Where Python and AI people in Carinthia meet, talk and learn from each other. Show up as you are.*).
- **Below the sentence: the next-meetup strip** — a glow badge `NEXT MEETUP`, then `Wed 13 Jan · 17:30 · NEXUS Hub`, then the primary **RSVP** button and a secondary text link *Add to calendar*.
- **Right (≈45%)**: a real photo from the last meetup, `--radius-lg`, 4:5 or 1:1, with a small caption chip on `--scrim` ("PyCarinthia #1 – hello_world"). The logo moves to the header and footer; it no longer needs to be the hero image.
- **Bottom edge**: the ridgeline, full width.
- Height: content-driven, ~640px on desktop, no `82svh`. On mobile the photo goes below the text and shrinks to 4:3.
- With no upcoming meetup scheduled, the strip reads *Next meetup: date coming soon* with *Join the mailing list* as the primary action.

## 3 · RSVP pattern

One decision per card:

- **Primary:** `RSVP` (`--lake-fill`). On click it opens a small menu: *Meetup* · *Luma* · *Kommunity*, each with its monochrome platform glyph. On mobile it opens a bottom sheet.
- **Secondary:** `Add to calendar` (outline), with a menu for Google, Apple/ICS, Outlook.
- **Text links:** *Event details* and *Plan route* sit in the card body, not as buttons.
- The event card shows speaker avatars (stacked, `--radius-pill`) once speakers are confirmed, and a glow `NEXT` badge on the date tile.

## 4 · People first

- **Photo strip** of the last meetup on the homepage: 4–6 photos, mixed sizes (one large, the rest small), `--radius-md`, captions on hover/focus. Real photos only — natural light, people talking and listening, laptops; no stock, no AI-generated people.
- **Organizers** with real photos, name, role and one friendly line, plus how to reach them.
- **Speakers** with photo on the event card and event page.
- **Social proof** only with real data: attendance numbers ("[N] people at #1"), short quotes with first name and role, the list of past talks. Leave the slot out until the data exists — never invent it.
- Photo consent: mention in the event description that photos are taken, and offer a "no photo" lanyard or sticker.

## 5 · Your first meetup

An accordion (`FirstMeetup`) right under the formats, answering what holds newcomers back. Write the answers in the brand voice; confirm the bracketed facts before publishing:

- **Do I need to know Python?** No. Some people write Python every day, some just started, some are curious about AI.
- **What language are the talks in?** [English / German — confirm per event].
- **How long does it take?** Doors at [time], talks from [time], usually done by [time]; drinks afterwards.
- **Does it cost anything?** No. No membership, no fee.
- **Can I come alone?** Yes — most people do. Look for the organizers at the door, we'll introduce you.
- **Is there food?** [Snacks and drinks thanks to our sponsors — confirm per event.]
- **Is the venue accessible?** [Step-free access / lift — confirm per venue.]
- **Can I give a talk?** Yes — lightning talks (5 min) are a great start. → Proposal form.

## 6 · Other pages

- **Events**: upcoming first (event card), then nearby events by other communities as compact link rows with the date in front, then past events as a compact list with date, title in mono and a recap link. Event pages: title, date strip, RSVP pattern, speakers with photos, agenda, map, poster on the side.
- **Recap pages**: photo hero, talk summaries with slides, photo mosaic. Use full cards for highlights instead of left-border banners.
- **Resources**: the curated links from today's homepage, grouped (Carinthia · Learn · Communities), as compact rows rather than equal cards.
- **About**: the story, the values from §1 of the brand book, organizers, Code of Conduct.

## 7 · CSS setup

**Fonts** (in `<head>`; self-host the same files when possible):

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&family=IBM+Plex+Mono:wght@400;500&display=swap">
```

**Tokens — one source per theme.** Replace the four repeated blocks with `light-dark()` (supported in all current browsers) plus the existing toggle:

```css
:root { color-scheme: light dark; }
html[data-theme="light"] { color-scheme: light; }
html[data-theme="dark"]  { color-scheme: dark; }
:root {
  --paper: light-dark(#FAFCFD, #1B1E20);
  --surface: light-dark(#FFFFFF, #24282A);
  --mist: light-dark(#EEF4F9, #2D3134);
  --ink: light-dark(#122527, #EEF1F2);
  --ink-muted: light-dark(#5F7173, #A8AEB0);
  --lake: light-dark(#2F6B9B, #6FB7DD);
  --lake-fill: light-dark(#2F6B9B, #4A94C4);
  --glow: light-dark(#F08A4B, #F29A5E);
  /* …all other colour tokens from tokens.json */
  --font-sans: "Plus Jakarta Sans", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, monospace;
  --radius-sm: 10px; --radius-md: 16px; --radius-lg: 24px; --radius-pill: 999px;
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  .brand-cursor { animation: none; }
  .button:hover, .card:hover { transform: none; }
}
```

**Migration map** from today's `main.css`:

| Today | New token |
| --- | --- |
| `--muted` | `--ink-muted` |
| `--lake-dark` | `--lake-deep` |
| `--ice` (mid-blue, focus ring) | `--focus` |
| `--ice-light` | `--ice` |
| `--button-primary-bg` / `-text` | `--lake-fill` / `--on-lake-fill` |
| `--button-dark-bg` / `-text` | `--lake-deep` / `--snow` |
| `--shadow`, `--hover-shadow` | `--shadow-card`, `--shadow-hover` |
| `--radius: 6px` | `--radius-sm` (10px) + `--radius-md`, `--radius-lg` |
| `--hero-grad-start/-end` | removed (photo hero) |
| font weights 650–900 | 400 / 600 / 800 |

## 8 · Launch checklist

- [ ] Both font families load (check in DevTools → Network); no weights other than 400/600/800 (Plex 400/500).
- [ ] Next meetup visible without scrolling at 1280×720 and 390×844.
- [ ] One primary button per view; the event card has RSVP + Add to calendar only.
- [ ] At least one real meetup photo and the organizers' faces on the homepage.
- [ ] *Your first meetup* answers checked against the current event.
- [ ] Glow used at most once per screen; sky ink once per headline.
- [ ] No coloured left-border cards, no gradient backgrounds besides sky ink.
- [ ] Contrast checked in light and dark (text 4.5:1, controls 3:1).
- [ ] `prefers-reduced-motion` tested; focus ring visible on every control.
- [ ] Dashes, dates and times follow the brand book's punctuation rules.
