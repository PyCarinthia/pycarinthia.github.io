# PyCarinthia

**The Python and AI community *by the lake.*** PyCarinthia is where Python and AI people in Carinthia meet, talk and learn from each other. Free, no membership, no pressure. This brand book covers the website (pycarinthia.com), event communication (posters, social, Meetup/Luma/Kommunity), slides and merch. **Building or redesigning the website? Read the *Website* section** — it turns this book into a page-by-page blueprint, CSS setup and launch checklist.

> PyCarinthia is a volunteer-run community, founded by Gabriel Lipnik and Harald Nezbeda. Meetups take place in Klagenfurt roughly every three months. Since #1 – hello_world on 14 October 2026.

---

## 1 · Idea & story

**Python + Carinthia.** The logo already tells the story: the two snakes of the Python mark, filled with the Carinthian landscape — Karawanken peaks in the top half, a lake (the Wörthersee) in the bottom half, the sun as the snake's eye. Code and place, in one shape.

That gives three brand values:

| Value | means in design | does not mean |
| --- | --- | --- |
| **By the lake** – local, rooted, outdoors | Lake blues from the logo, the ridgeline motif, real photos from real meetups | Tourism-board kitsch, alpine clichés (cows, lederhosen, edelweiss) |
| **Builders** – Python, AI, open source | Mono for anything technical, code shown as code, snake_case event titles | Hacker green-on-black, matrix rain, robot or brain imagery |
| **Show up as you are** – open to everyone | Plain language, warm sentence-case headlines, room to breathe | Gatekeeping jargon, "rockstar/ninja", insider jokes without context |

**Name.** Always `PyCarinthia` in running text (capital P and C, one word). The code-wordmark is lower snake_case: `py_carinthia`. Never "Py Carinthia", "PYCARINTHIA" or "Pycarinthia". Spoken *pie-ka-RIN-thee-a*.

## 2 · Voice & language

Friendly, short, informal. Like the person who waves you over at the door. English on all public channels (the community is international); German is fine in local outreach (HTL, Kleine Zeitung).

- **Short sentences, sentence case.** "Come say hello." "Don't miss the next one."
- **Concrete over hype.** "Three talks, then drinks" instead of "an unforgettable evening of innovation".
- **Invite, don't sell.** "Bring a laptop, a question or just curiosity."
- **Name the tech plainly.** Python, PyTorch, Manim, Streamlit — by their names, no buzzword soup.
- **AI is a topic, not a mascot.** No "AI-powered", "supercharge", "magic", no sparkle icons.
- **Code puns are seasoning.** One per piece at most — the event title is the usual place.

| Instead of | Better |
| --- | --- |
| Join Carinthia's premier AI innovation hub! | The Python and AI community by the lake. |
| Don't miss this exclusive networking opportunity | Talks, open discussion, drinks afterwards. |
| Register now!!! 🚀 | RSVP on Meetup |
| Calling all Python ninjas | Python, AI, or anything interesting – you belong here. |
| Oops, something went wrong 😢 | Couldn't subscribe you. Please try again. |

**Punctuation.** Use the en dash with spaces ( – ) for breaks, never a hyphen: "Python, AI, or anything interesting – you belong here." Times as `17:30`, dates as "Wed 13 Jan 2027" in UI and "Wednesday, 13 January 2027" in running text.

**Taglines** (use in this order): *The Python and AI community by the lake.* · *Show up as you are.* · *Start somewhere, then come share.*

**Event naming.** `PyCarinthia #<n> – <snake_case_title>`, e.g. `PyCarinthia #1 – hello_world`. The title is a short Python-ish phrase that fits the evening (`import_this`, `async_await`, `lambda_by_the_lake`). In running text the title may be dropped: "PyCarinthia #2".

## 3 · Typography

Two families, both free Google Fonts (OFL). **Plus Jakarta Sans** carries everything a person reads; **IBM Plex Mono** carries everything that is code, data or a label.

**Fonts must actually load.** Today the site names Inter in its CSS but loads no web font, so most visitors see Arial, Segoe or San Francisco, and the wordmark changes with the operating system. Always load both families (self-hosted `woff2` preferred, Google Fonts acceptable) with `font-display: swap`. Only these weights exist in the system: **Jakarta 400, 600, 800 · Plex Mono 400, 500**. Values like 750, 760, 850 or 900 are not allowed — they render differently on every machine.

| Role | Family | Token | When |
| --- | --- | --- | --- |
| Display & text | **Plus Jakarta Sans** 400 · 600 · 800 | `--font-sans` | Headlines (800, tight), body, buttons, UI |
| Code & labels | **IBM Plex Mono** 400/500 | `--font-mono` | Wordmark, eyebrows, dates and times in data rows, code, event titles |

**The headline rule — "sky ink".** Headlines are Plus Jakarta Sans 800 with tight tracking (`display`/`h1` tokens, `-0.03` to `-0.04em`). The closing phrase — the point of the sentence — is set in **sky ink**: a left-to-right gradient from `--sky-start` to `--sky-end`, the two blues of the logo's sky. Same font, same weight, same size; only the ink changes.

```html
<h1 class="display">The Python and AI community <span class="sky">by the lake.</span></h1>
<style>
.sky { background: linear-gradient(90deg, var(--sky-start), var(--sky-end));
       -webkit-background-clip: text; background-clip: text; color: var(--lake); -webkit-text-fill-color: transparent; }
</style>
```

- **Exactly one** sky-ink phrase per headline, at the end, never mid-word, never two.
- Only from `h2` upward (≥ 32px). Below that, or where gradients can't render (email, print in one colour), use solid `--lake`.
- On dark grounds (`--lake-deep`, dark theme) sky ink stays the same gradient — both ends pass 3:1 for large text there.
- Never on body text, buttons, links or navigation.
- **Eyebrows/labels**: IBM Plex Mono 12px, 500, uppercase, `letter-spacing: 0.1em`, `--ink-muted` (or `--accent-text` on `--mist`).
- Body: 16/26, max. 68 characters per line. Lead paragraphs 20/30 in `--ink-muted`.
- Numbers in data (dates, times, talk lengths) in mono; numbers in headlines (`#2`, `13`) in Jakarta 800.
- **Tracking:** every headline ≥ 32px gets negative tracking (see tokens: `-0.025em` to `-0.04em`). `letter-spacing: 0` on a 6rem headline looks loose and dated.
- Hero headline max. 72px on desktop (`clamp(2.6rem, 6vw, 4.5rem)`), so the next-meetup info fits above the fold.

## 4 · Color

**Light and dark are equal themes** — the site follows `prefers-color-scheme` and has a toggle. All base values are the ones already live on pycarinthia.com; this system names them and adds the logo's blues for illustration.

### Grounds & text
- `--paper` page, `--surface` cards and fields, `--mist` alternating sections and chips.
- `--ink` text, `--ink-muted` secondary text and labels, `--line` dividers, `--line-strong` control borders.

### Lake — the brand blue
- `--lake` is the brand colour as **text and icons**: links, the list part of the wordmark, the solid fallback for sky ink.
- `--lake-fill` + `--on-lake-fill` for the **one primary button** per view.
- `--lake-deep` for dark bands ("Get involved", footer) and poster grounds; text on it is `--snow`.
- `--accent-text` for hovered links and emphasis.
- `--ice` as the light tint: badges, highlight behind a word, relief blocks.

### Glow — the one warm accent
The all-blue site reads cool and corporate. `--glow` (alpenglow orange, the evening light on the Karawanken) adds warmth in **one** place per screen: the "Next meetup" badge, the highlighted date, or a single word on a poster. Text on it is `--on-glow`; where a fill is too heavy use `--glow-text`. Never for buttons, links, large fields, or as a second brand colour.

### Photos & scrim
Photos of real meetups are part of the palette. Text on a photo always sits on `--scrim` and is `--snow`.

### Logo blues — illustration only
`--sky-start`, `--sky-end`, `--peak`, `--ridge`, `--snow` come straight from the logo file. They build sky ink, the ridgeline and poster illustrations. **Never** as UI colours, button fills or text (except `--snow` as text on dark).

### Code
`--code-bg`, `--code-ink`, `--code-muted`, `--code-key`: code blocks are dark in both themes, like a terminal.

### Signal
`--success` and `--danger` for forms only — as text or a dot, never as fills. They differ in lightness, not just hue.

**Rule of thumb for a screen:** 70% paper/surface and photos, 20% ink, ≤10% lake, one touch of glow. One sky-ink phrase. One primary button.

All text/ground pairs meet 4.5:1 in both themes; `--line` is decorative and is not used for controls.

## 5 · Logo & wordmark

**The mark**: the Python-snake shape filled with the Carinthian landscape (file: `assets/Logos/pycarinthia-logo.svg`). It is an illustration — full colour only.

- Clearspace: half the mark's width on every side. Minimum size: 24px (favicon 16px is allowed for the browser tab only).
- Works on `--paper`, `--surface`, `--mist`, `--ice`, dark `--paper` and `--lake-deep`. Avoid mid-blues (`--lake-fill`, `--peak`): the mark sinks into them.
- Don't recolour, outline, flatten to one colour, rotate, add shadows or crop.
- The mark may appear large as a hero image (website hero, poster); it is the only illustration that may appear at that scale.

**The code-wordmark**: `py_carinthia = [python, ai, community_]` in IBM Plex Mono 500.
- `py_carinthia` in `--ink`, the operators ` = [ ]` in `--ink-muted`, the list in `--lake`, the cursor `_` in `--lake` (blinking on the site, 1s steps).
- Long form in the site header (desktop) and on posters; short form `py_carinthia_` where space is tight (mobile header, social avatars, slide footers).
- Lockup: mark + wordmark, gap = 0.4 × mark height, wordmark vertically centred.

## 6 · Shapes, grid, space

- **4px grid.** Spacing from `--space-1` to `--space-24`. Cards padded `--space-6`, sections `--space-24` (desktop) / `--space-16` (mobile).
- **Radii:** friendlier than the site's current 6px-everywhere. `--radius-sm` (10px) buttons and inputs; `--radius-md` (16px) cards, photos, code, FAQ items; `--radius-lg` (24px) hero photo, event card, panels, social tiles; `--radius-pill` tags, badges, avatar stacks.
- **No coloured left-border cards** (the current recap banner). A highlighted item is a full card on `--mist` or `--ice`, or gets a glow badge.
- **No decorative gradients** apart from sky ink: the current hero gradient and the 10px gradient bar under it are replaced by a photo and the ridgeline.
- **Lines before shadows.** 1px `--line` borders separate. `--shadow-card` only on the single lifted element (the next-meetup card).
- **The ridgeline** is the only motif: the mountain silhouette from the logo, drawn flat in `--ridge` / `--peak` with `--snow` caps. Use it as a section divider, at the bottom edge of posters and slides, or as a horizon behind a headline. Always horizontal, always touching an edge, never as a frame or pattern fill.
- Content width 1200px; text columns max. 68 characters.
- **Vary the rhythm.** Never put more than one grid of four identical cards on a page. Alternate layouts: a photo-led hero, large numbered tiles, an accordion, a photo mosaic, a split band.

## 7 · Motion

Calm. 150ms for hover, 250ms for panels, `cubic-bezier(.2,.7,.2,1)`. Two signature movements only: the wordmark's typed list with blinking cursor, and a slow 1–2px parallax of the ridgeline on scroll (desktop only). **Reduced motion is mandatory:** under `prefers-reduced-motion: reduce` the cursor stops blinking (stays visible), `scroll-behavior` falls back to `auto`, hover lifts (`translateY`) and the parallax are switched off. Hover lift is 2px max.

## 8 · Website UI

The full blueprint — homepage structure, hero, RSVP pattern, "Your first meetup", people, CSS setup and launch checklist — lives in the **Website** section. The short version:

- **People first.** Real photos of meetups and the organizers' faces appear on the homepage, not only in recaps. A community sells the room, not the topic.
- **The next meetup is visible without scrolling** — date, place and RSVP live in the hero.
- **One primary action per view.** On the event card that is *RSVP* (opening a choice of Meetup, Luma, Kommunity); *Add to calendar* is secondary; details and route are text links.
- **Answer the newcomer's questions** in a *Your first meetup* section before asking them to sign up.
- **Header** (64px): mark 28px + code-wordmark, nav in Jakarta 600, theme toggle. `--paper` at 88% with blur.
- **Buttons**: primary `--lake-fill` (one per view), secondary 1px `--line-strong`, dark `--lake-deep` on light bands. Height 44–48px, `--radius-sm`, Jakarta 600, sentence case, verb first.
- **Links** in body text: `--lake`, underline offset 3px, `--accent-text` on hover.

## 9 · Events, posters, social, slides

- **Poster (A3/A4)**: `--lake-deep` or `--paper` ground, eyebrow `TALKS + DISCUSSION`, `PyCarinthia #<n>` in display-xl with the number in sky ink, the snake_case title in mono, date/time/venue as a mono data block, ridgeline across the bottom, mark + `pycarinthia.com` in the footer. Speakers only once confirmed.
- **Social tiles (1:1, 4:5)**: one message per tile — "Save the date", "Speaker", "Call for talks", "Recap". Big number or name, one sky-ink phrase, ridgeline optional. Same grid as the poster: `--space-12` margins.
- **Talk slides (16:9)**: `--paper` or dark `--paper`, Jakarta for titles, Plex Mono for code (on `--code-bg`), footer with `py_carinthia_` and `#<n>`. Speakers may bring their own deck; offer the template, don't enforce it.
- **Photography**: real people at real meetups, natural light, no stock. Colour-graded slightly cool to sit next to the blues.

## 10 · Iconography

Line icons, 1.5px stroke, 20px grid, round caps (Lucide works). Colour `--ink-muted`, active `--ink`. No emoji in UI, no sparkle/brain/robot icons for AI. Platform logos (Meetup, Luma, LinkedIn) only as monochrome glyphs in `--ink-muted`.

## 11 · Do & Don't

| Do | Don't |
| --- | --- |
| One sky-ink phrase at the end of a headline | Sky ink on body text, buttons or two phrases at once |
| Lake as the one brand colour | Adding orange, purple or green "for variety" |
| The logo in full colour, with clearspace | Recolouring, outlining or cropping the mark |
| The ridgeline along an edge | Ridgeline as a pattern, frame or background fill |
| Code shown as real code in mono | Fake code, matrix rain, glowing terminals |
| Real photos from meetups | Stock photos, AI-generated people |
| "Come say hello." | "Revolutionising Carinthia's AI ecosystem!" |
| One primary RSVP button | Six equal buttons side by side |
| Glow once per screen, as a badge or date | Orange buttons, orange sections |
| Faces and photos on the homepage | A homepage with only logo and text |
| Load the fonts, use 400/600/800 | Naming a font that never loads; weights like 850 |
| Full cards, rounded corners | Coloured left-border cards, 6px everywhere |
| Real numbers once you have them | Invented attendee counts or quotes |

## Using this system

Colours are semantic tokens with a light and a dark theme (light first). Text tokens name the grounds they are legible on. The fonts are hosted Google Fonts: load `https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&family=IBM+Plex+Mono:wght@400;500&display=swap`. The logo is a full-colour SVG in `assets/Logos/`. Component previews are static HTML showing the patterns above (Logo, Headline, Button, RSVP, EventCard, Hero, FirstMeetup, PhotoStrip, Organizers, FormatTiles, Ridgeline, SocialTile); there is no JavaScript bundle. Photo areas in previews are labelled placeholders — fill them with real meetup photos.
