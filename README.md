# PyCarinthia Website

Python-native static site for PyCarinthia, built with Pelican.

## Requirements

- Python 3.11 or newer
- Pelican dependencies from `requirements.txt` or `pyproject.toml`

With `uv`:

```sh
uv sync
uv run python tools/build.py
```

With an existing Python installation:

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python tools/build.py
```

The generated static site is written to `output/`.

## Run locally

```sh
uv run python tools/build.py --serve
```

Then open `http://localhost:8000`.

## Add events with Markdown

Create a file in `content/events/`:

```md
Title: Your meetup title
Date: 2026-11-03 18:30
Event_date: 2026-11-03T18:30:00+01:00
End_date: 2026-11-03T20:30:00+01:00
Category: events
Slug: your-meetup-title
Venue: Venue name
Address: Street and number
City: Klagenfurt
Format: Talks + lightning talks
Description: Short summary for listings.
External_url: https://example.com/rsvp
External_label: RSVP on Meetup
Map_url: https://www.google.com/maps/dir/?api=1&destination=Venue%20name%2C%20Klagenfurt

Longer event details go here.
```

`External_label` is optional and sets the text on the RSVP button; it defaults
to `RSVP` when omitted.

Per-platform RSVP links (`Rsvp_meetup`, `Rsvp_luma`, `Rsvp_kommunity`) take
precedence over `External_url`; with more than one, the RSVP button opens a menu
of platforms. `Venue_short` (optional) is the venue name used in the compact
next-meetup strip in the homepage hero, e.g. `NEXUS Hub`. `Speakers` (optional)
lists confirmed speakers for the event card's avatar stack:
`Speakers: Linda Kolb | assets/events/x/speaker-linda.jpg; Other Name` (photo optional).

## List nearby events

Events by other communities appear under "Also happening nearby" on the events
page. Add them to `NEARBY_EVENTS` in `pelicanconf.py`:

```python
{
    "title": "Grazer Linuxtage",
    "dates": ["2027-04-02"],
    "until": "2027-04-03",
    "place": "TU Graz, Campus Inffeldgasse",
    "text": "One or two short sentences.",
    "href": "https://www.linuxtage.at/",
},
```

`dates` takes local start dates as `YYYY-MM-DD` or `YYYY-MM-DD HH:MM`. A
recurring event gets one entry with all its dates, and the page shows the next
one. `until` is only needed for the last day of an event that runs over several
days. The list sorts itself, and past events drop off with the next build;
the site rebuilds every night.

Don't put other communities' events in `content/events/`. Everything in there
counts as a PyCarinthia meetup and can become the "Next meetup" on the homepage
and in `calendar.ics`.

## Add resources with Markdown

Create a file in `content/resources/`:

```md
Title: python.org
Date: 2026-01-01
Category: resources
Slug: python-org
Resource_category: learn
External_url: https://www.python.org/
Description: Official Python downloads, documentation, and news.
Order: 10
```

## Regenerate icons and logo assets

`content/assets/logo.svg` is the source logo and the only file to replace
when the logo changes. The site shows it directly (header, hero, footer). It
must sit on a transparent background so it works on the dark theme. The
raster icons in `content/assets/` are derived from it and regenerated with:

```sh
uv run --with pillow --with resvg-py python tools/make_icons.py
```

This script is a one-off tool, not part of the site build, so Pillow and
resvg are deliberately not project dependencies — they are installed ad hoc
for this one run instead. The command writes:

- `favicon.ico`
- `icon-192.png` and `icon-512.png`
- `apple-touch-icon.png`
- `og-image.png` — social preview image

Commit the generated files alongside the source; they are read back as-is by
the site and must never be edited by hand.

## Add remote APIs

The Python build script can merge remote JSON into generated Markdown before
Pelican runs:

```sh
PYCARINTHIA_EVENTS_API=https://example.com/events.json python tools/build.py
PYCARINTHIA_RESOURCES_API=https://example.com/resources.json python tools/build.py
```

## Configure forms and RSVP links

The site does not require groupware or a configured mailbox. Contact and talk
proposal pages are static pages that can link to Google Forms when the form URLs
are configured:

```sh
PYCARINTHIA_CONTACT_FORM_URL=https://forms.gle/example-contact python tools/build.py
PYCARINTHIA_PROPOSAL_FORM_URL=https://forms.gle/example-proposal python tools/build.py
```

For GitHub Pages, set these as repository variables:

- `PYCARINTHIA_CONTACT_FORM_URL`
- `PYCARINTHIA_PROPOSAL_FORM_URL`
- `PYCARINTHIA_RSVP_PLATFORM_URL`

For event RSVPs, set one or more per-platform links on the event Markdown.
Each one becomes an "RSVP on …" button, in the order Meetup, Kommunity, Luma:

```md
Rsvp_meetup: https://www.meetup.com/pycarinthia/events/317461096/
Rsvp_kommunity: https://kommunity.com/pycarinthia/events/pycarinthia-2-1a58d1b8
Rsvp_luma: https://luma.com/elwi3kh9
```

If none of these are set, the single `External_url` link is used instead, with
`External_label` as the button text (default `RSVP`):

```md
External_url: https://www.meetup.com/pycarinthia/events/316488225/
External_label: RSVP on Meetup
```

`RSVP_PLATFORM_URL` (built from `PYCARINTHIA_RSVP_PLATFORM_URL`) is still
defined in `pelicanconf.py` and still listed above as a repository variable,
but no template currently reads it. It is unused legacy configuration, not
the thing that drives RSVP links.

Expected event payload:

```json
{
  "events": [
    {
      "id": "example-event",
      "title": "Example event",
      "date": "2026-11-03T18:30:00+01:00",
      "endDate": "2026-11-03T20:30:00+01:00",
      "venue": "Venue",
      "address": "Address",
      "city": "Klagenfurt",
      "format": "Talk",
      "description": "Short event summary",
      "externalUrl": "https://example.com/rsvp",
      "mapUrl": "https://www.google.com/maps/dir/?api=1&destination=Venue%20name%2C%20Klagenfurt"
    }
  ]
}
```

Expected resource payload:

```json
{
  "resources": [
    {
      "id": "example-resource",
      "title": "Example",
      "url": "https://example.com/",
      "category": "learn",
      "description": "A useful Python resource",
      "order": 50
    }
  ]
}
```

If a remote request fails, the build continues with local Markdown.
