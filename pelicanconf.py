from pathlib import Path
from datetime import datetime
import hashlib
import os
import sys

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "tools"))

from jinja_filters import (  # noqa: E402
    category_articles,
    event_day,
    event_end_time,
    event_month,
    event_time,
    event_date_long,
    event_date_short,
    event_date_ui,
    gcal_url,
    outlook_url,
    group_resources,
    nearby_events,
    past_events,
    resource_articles,
    rsvp_links,
    speakers,
    upcoming_events,
)

AUTHOR = "PyCarinthia"
SITENAME = "PyCarinthia"
SITEURL = ""
SITEDESCRIPTION = (
    "A Python and AI community in Carinthia, Austria. Meetups, talks, "
    "workshops, and hands-on sessions for everyone building with Python and AI."
)

PATH = "content"
OUTPUT_PATH = "output"
THEME = "theme/pycarinthia"
TIMEZONE = "Europe/Vienna"
DEFAULT_LANG = "en"
DEFAULT_DATE_FORMAT = "%d %B %Y"
WITH_FUTURE_DATES = True
CURRENTYEAR = datetime.now().year
# Appended to the stylesheet URL so browsers fetch a fresh copy whenever it changes.
CSS_VERSION = hashlib.sha1((ROOT / THEME / "static" / "css" / "main.css").read_bytes()).hexdigest()[:10]

ARTICLE_PATHS = ["events", "resources", "_remote/events", "_remote/resources"]
PAGE_PATHS = ["pages"]
STATIC_PATHS = ["assets", "CNAME"]

ARTICLE_URL = "{category}/{slug}/"
ARTICLE_SAVE_AS = "{category}/{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"

DIRECT_TEMPLATES = ["index", "events", "resources", "contact", "propose", "organizers", "404"]
INDEX_SAVE_AS = "index.html"
EVENTS_SAVE_AS = "events/index.html"
RESOURCES_SAVE_AS = "resources/index.html"
CONTACT_SAVE_AS = "contact/index.html"
PROPOSE_SAVE_AS = "propose/index.html"
ORGANIZERS_SAVE_AS = "organizers/index.html"

DEFAULT_PAGINATION = False
RELATIVE_URLS = True

AUTHOR_SAVE_AS = ""
AUTHORS_SAVE_AS = ""
CATEGORY_SAVE_AS = ""
CATEGORIES_SAVE_AS = ""
TAG_SAVE_AS = ""
TAGS_SAVE_AS = ""
ARCHIVES_SAVE_AS = ""

FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.extra": {},
        "markdown.extensions.meta": {},
        "markdown.extensions.codehilite": {"css_class": "highlight"},
    },
    "output_format": "html5",
}

JINJA_FILTERS = {
    "category_articles": category_articles,
    "event_day": event_day,
    "event_end_time": event_end_time,
    "event_month": event_month,
    "event_time": event_time,
    "event_date_long": event_date_long,
    "event_date_short": event_date_short,
    "event_date_ui": event_date_ui,
    "gcal_url": gcal_url,
    "outlook_url": outlook_url,
    "group_resources": group_resources,
    "nearby_events": nearby_events,
    "past_events": past_events,
    "resource_articles": resource_articles,
    "rsvp_links": rsvp_links,
    "speakers": speakers,
    "upcoming_events": upcoming_events,
}

CONTACT_EMAIL = os.environ.get("PYCARINTHIA_CONTACT_EMAIL", "").strip()
CONTACT_FORM_URL = (
    os.environ.get("PYCARINTHIA_CONTACT_FORM_URL")
    or "https://docs.google.com/forms/d/e/1FAIpQLSePGyf31A5aACrihtroRjplqEsf8Gp0unqoSopHRhrkc8L3Rw/viewform"
).strip()
PROPOSAL_FORM_URL = (
    os.environ.get("PYCARINTHIA_PROPOSAL_FORM_URL")
    or "https://docs.google.com/forms/d/e/1FAIpQLSc-QutaLbcQtLzWISr9uv57bqpRBMiz9AM50ScVYflTZWluhA/viewform"
).strip()
RSVP_PLATFORM_URL = (
    os.environ.get("PYCARINTHIA_RSVP_PLATFORM_URL")
    or "https://www.meetup.com/pycarinthia/events/316488225/"
).strip()
NEWSLETTER_URL = (
    os.environ.get("PYCARINTHIA_NEWSLETTER_URL")
    or "https://docs.google.com/forms/d/e/1FAIpQLSeJ5nA5ygbk7nOagc4Zy9OS2inouvzudlgtEAUhx3YU3178IQ/viewform"
).strip()
CONTACT_URL = "/contact/"
PROPOSAL_URL = "/propose/"
MEETUP_GROUP_URL = "https://www.meetup.com/pycarinthia/"
DEFAULT_CITY = "Klagenfurt"

# Homepage hero photo: a real photo from a past meetup (path under content/).
HERO_PHOTO = {
    "src": "assets/events/kickoff/photos/11.jpg",
    "alt": "Organizer Harald Nezbeda, speakers Benjamin Hackl, Alina Nessel and Christian Klimbacher, and organizer Gabriel Lipnik in front of the PyCarinthia #1 title slide",
    # CSS aspect ratio of the photo frame; 3 / 2 keeps everyone in this group shot.
    "ratio": "3 / 2",
    "caption": "PyCarinthia #1 – hello_world",
    "href": "events/kickoff-python-ai-carinthia/recap/",
}

FORMATS = [
    {
        "label": "Talks",
        "text": "One focused session on a Python library, AI tool, LLM application, production story, or data workflow people can learn from.",
    },
    {
        "label": "Lightning talks",
        "text": "Five-minute demos and ideas. Low pressure, useful for first-time speakers, and good for discovering what people are building.",
    },
    {
        "label": "Hands-on sessions",
        "text": "Workshops, pairing, coding nights, open-source sprints, and practical sessions where people bring a laptop.",
    },
    {
        "label": "Social evenings",
        "text": "Unstructured time after the program for questions, hiring chats, AI project ideas, and meeting other Python and AI people nearby.",
    },
]

# Shown on the homepage, /about/ and /organizers/ in random order. `photo` is
# optional (path under content/), initials are shown without it; `line` is the
# one friendly sentence on the homepage card.
ORGANIZERS = [
    {
        "name": "Harald Nezbeda",
        "role": "Python Technical Lead at Anexia",
        "photo": "assets/organizers/harald-nezbeda.jpg",
        "line": "I build open-source Python and AI tools – tell me about the most exciting thing you're working on.",
        "bio": "Builds Python and AI tooling, maintains open-source projects such as VibePod, and speaks at conferences like PyCon DE & PyData and Grazer Linuxtage.",
        "links": [
            {"label": "LinkedIn", "href": "https://www.linkedin.com/in/nezhar/"},
            {"label": "GitHub", "href": "https://github.com/nezhar"},
            {"label": "Website", "href": "https://nezhar.com"},
        ],
    },
    {
        "name": "Gabriel Lipnik",
        "role": "AI & Optimisation Engineer at Anexia",
        "photo": "assets/organizers/gabriel-lipnik.jpg",
        "line": "I use maths, Python and AI to optimise real-world processes – bring me a tricky problem, or just say hi.",
        "bio": "Mathematician with a PhD from TU Graz. Uses Python and AI to optimize real-world processes, and lectures at the University of Klagenfurt.",
        "links": [
            {"label": "LinkedIn", "href": "https://www.linkedin.com/in/galipnik/"},
            {"label": "GitHub", "href": "https://github.com/galipnik"},
            {"label": "Website", "href": "https://www.gabriellipnik.at/"},
        ],
    },
]

SPONSORS = [
    {
        "name": "FTF – Förderverein Technische Fakultät",
        "href": "https://www.ftf.or.at/",
        "logo": "assets/sponsors/ftf.png",
    },
    {
        "name": "Anexia Digital",
        "href": "https://anexia.com/de/digital-engineering",
        "logo": "assets/sponsors/anexia-digital.svg",
    },
    {
        "name": "NEXUS Hub powered by Kärntner Sparkasse",
        "href": "https://www.sparkasse.at/kaernten/nexus",
        "logo": "assets/sponsors/nexus-hub.svg",
    },
]

# Events by other communities, listed on /events/ under "Also happening nearby".
# `dates`: local start as "YYYY-MM-DD" or "YYYY-MM-DD HH:MM"; a recurring event
# lists all its dates and shows the next one. `until` (optional): last day of an
# event that runs over several days. Past events drop off on their own.
NEARBY_EVENTS = [
    {
        "title": "Linux-Stammtisch Villach",
        "dates": [
            "2027-01-10 16:00",
            "2027-02-14 16:00",
            "2027-03-14 16:00",
            "2027-04-11 16:00",
            "2027-05-09 16:00",
            "2027-06-13 16:00",
            "2027-07-11 16:00",
            "2027-08-08 16:00",
            "2027-09-12 16:00",
            "2027-10-10 16:00",
            "2027-11-14 16:00",
            "2027-12-12 16:00",
        ],
        "place": "Freiraum Myzel, Villach",
        "text": "Monthly meetup of the Carinthian Linux community, often with a talk or workshop.",
        "href": "https://carinthianlinuxday.at/Veranstaltungen/stammtisch.html",
    },
    {
        "title": "AI Coding Graz Stammtisch #3",
        "dates": ["2027-01-14 19:00"],
        "place": "lab10, Graz",
        "text": "A relaxed evening about coding agents, tools and workflows. All experience levels welcome.",
        "href": "https://kommunity.com/ai-coding-graz/events/3-ai-coding-graz-stammtisch-e5e04a84",
    },
    {
        "title": "PyVenice meetup",
        "dates": [
            "2027-02-18 19:00",
            "2027-04-15 19:00",
            "2027-05-13 19:00",
            "2027-10-14 19:00",
            "2027-11-11 19:00",
        ],
        "place": "Veneto, Italy – city changes each time",
        "text": "Evening meetup of the Python community in the Veneto region, also streamed on YouTube.",
        "href": "https://www.meetup.com/pyvenice/events/",
    },
    {
        "title": "PyData Venice Day",
        "dates": ["2027-02-27"],
        "place": "Ca' Foscari University, Mestre (Venice)",
        "text": "First one-day conference by PyData Venice, with tracks on AI and data science. Free, registration required.",
        "href": "https://venice.pydata.org/pydata-venice-day-27/",
    },
    {
        "title": "Grazer Linuxtage",
        "dates": ["2027-04-02"],
        "until": "2027-04-03",
        "place": "TU Graz, Campus Inffeldgasse",
        "text": "Two days of talks and workshops about open source software and hardware. Free, no registration.",
        "href": "https://www.linuxtage.at/",
    },
    {
        "title": "PyCon Austria",
        "dates": ["2027-04-11"],
        "until": "2027-04-12",
        "place": "Hochschule Burgenland, Eisenstadt",
        "text": "Two days of talks and workshops about Python, mostly in English. Free with registration.",
        "href": "https://2027.pycon.at/",
    },
]

CONNECT_LINKS = [
    {
        "label": "Meetup",
        "title": "Meetup group",
        "href": MEETUP_GROUP_URL,
        "external": True,
        "text": "RSVP for the next meetup and get event reminders.",
    },
    {
        "label": "Talks",
        "title": "Proposal form",
        "href": PROPOSAL_URL,
        "text": "Suggest a talk, demo, workshop, or lightning introduction.",
    },
    {
        "label": "Contact",
        "title": "Contact form",
        "href": CONTACT_URL,
        "text": "Questions, venue offers, sponsors, and organizing help.",
    },
    {
        "label": "Communities",
        "title": "Regional communities",
        "href": "/resources/#category-community",
        "text": "Python, PyData, AI, and ML groups across Austria, Slovenia, and Italy.",
    },
]

# Homepage "Your first meetup" accordion. Answers are plain text; an optional
# `placeholder` marks a fact still to be confirmed, `link` adds a text link.
FIRST_MEETUP = [
    {
        "q": "Do I need to know Python?",
        "a": "No. Some people write Python every day, some just started, some are curious about AI.",
    },
    {
        "q": "What language are the talks in?",
        "a": "English by default, so everyone can follow. German is welcome in the conversations afterwards.",
    },
    {
        "q": "How long does it take?",
        "a": "Doors open at 17:30, the talks usually wrap up around 19:30 – then drinks and conversation.",
    },
    {
        "q": "Does it cost anything?",
        "a": "No. No membership, no fee.",
    },
    {
        "q": "Can I come alone?",
        "a": "Yes – most people do. Look for the organizers at the door, we'll introduce you.",
    },
    {
        "q": "Is there food?",
        "a": "Yes – snacks and drinks.",
    },
    {
        "q": "Is the venue accessible?",
        "a": "There should be step-free access. To be sure, get in touch with us before the meetup.",
        "link": {"label": "Contact the organizers", "href": CONTACT_URL},
    },
    {
        "q": "Can I give a talk?",
        "a": "Yes – lightning talks (5 min) are a great start.",
        "link": {"label": "Propose a talk", "href": PROPOSAL_URL},
    },
]

# Homepage photo strip of the last meetup: 4–6 real photos, the first one large.
# Paths under content/; `thumb` is shown, `src` opens in the lightbox.
PHOTO_STRIP = [
    {
        "src": "assets/events/kickoff/photos/13.jpg",
        "thumb": "assets/events/kickoff/photos/13-thumb.jpg",
        "alt": "Alina Nessel explaining how LiveSaferOverview supports rescue teams",
    },
    {
        "src": "assets/events/kickoff/photos/03.jpg",
        "thumb": "assets/events/kickoff/photos/03-thumb.jpg",
        "alt": "Benjamin Hackl live-demoing Manim shapes in a Jupyter notebook",
    },
    {
        "src": "assets/events/kickoff/photos/00.jpg",
        "thumb": "assets/events/kickoff/photos/00-thumb.jpg",
        "alt": "A full Omansaal seen from the back row during the first talk of PyCarinthia #1",
    },
    {
        "src": "assets/events/kickoff/photos/09.jpg",
        "thumb": "assets/events/kickoff/photos/09-thumb.jpg",
        "alt": "Christian Klimbacher taking a live measurement with multimeter probes on stage",
    },
    {
        "src": "assets/events/kickoff/photos/14.jpg",
        "thumb": "assets/events/kickoff/photos/14-thumb.jpg",
        "alt": "The audience in the Omansaal ready for the first talk",
    },
]

# Homepage "Get involved" action cards.
GET_INVOLVED = [
    {
        "title": "Give a talk",
        "text": "A lightning talk, a demo, a workshop or a full talk. You don't need a finished project.",
        "cta": "Propose a talk",
        "href": PROPOSAL_URL,
    },
    {
        "title": "Host or sponsor",
        "text": "A room, food and drinks, or a contribution keeps PyCarinthia free for everyone.",
        "cta": "Get in touch",
        "href": CONTACT_URL,
    },
    {
        "title": "Join the mailing list",
        "text": "One email when the next meetup is announced. That's it.",
        "cta": "Sign up",
        "href": NEWSLETTER_URL,
        "external": True,
    },
]
