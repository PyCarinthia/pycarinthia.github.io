from __future__ import annotations

import os
from datetime import date, datetime, timedelta, timezone
from urllib.parse import urlencode
from zoneinfo import ZoneInfo

from dateutil import parser

VIENNA = ZoneInfo("Europe/Vienna")

_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
_MONTHS = ["January", "February", "March", "April", "May", "June",
           "July", "August", "September", "October", "November", "December"]
_MONTHS_SHORT = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                 "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def meta_value(item: object, key: str, default: str = "") -> str:
    value = getattr(item, key, None)
    if value is None and hasattr(item, "metadata"):
        value = getattr(item, "metadata", {}).get(key)
    if isinstance(value, list):
        value = value[0] if value else None
    if value is None:
        return default
    return str(value)


def article_category(article: object) -> str:
    return str(getattr(article, "category", "")).lower()


def category_articles(articles: list[object], category: str) -> list[object]:
    return [article for article in articles if article_category(article) == category]


def event_datetime(article: object) -> datetime | None:
    raw = meta_value(article, "event_date") or getattr(article, "date", None)
    if raw is None:
        return None
    if isinstance(raw, datetime):
        parsed = raw
    elif isinstance(raw, date):
        parsed = datetime(raw.year, raw.month, raw.day)
    else:
        parsed = parser.parse(str(raw))

    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=VIENNA)
    return parsed.astimezone(VIENNA)


def build_now() -> datetime:
    raw = os.environ.get("PYCARINTHIA_NOW")
    if raw:
        parsed = parser.parse(raw)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=VIENNA)
        return parsed.astimezone(VIENNA)
    return datetime.now(VIENNA)


def sorted_events(articles: list[object]) -> list[object]:
    events = category_articles(articles, "events")
    return sorted(events, key=lambda article: event_datetime(article) or datetime.max.replace(tzinfo=VIENNA))


def upcoming_events(articles: list[object]) -> list[object]:
    now = build_now()
    return [article for article in sorted_events(articles) if (event_datetime(article) or now) >= now]


def past_events(articles: list[object]) -> list[object]:
    now = build_now()
    events = [article for article in sorted_events(articles) if (event_datetime(article) or now) < now]
    return list(reversed(events))


def event_month(article: object) -> str:
    dt = event_datetime(article)
    return _MONTHS_SHORT[dt.month - 1] if dt else "TBA"


def event_day(article: object) -> str:
    dt = event_datetime(article)
    return str(dt.day) if dt else "--"


def event_time(article: object) -> str:
    dt = event_datetime(article)
    return dt.strftime("%H:%M") if dt else "TBA"


def event_date_long(article: object) -> str:
    dt = event_datetime(article)
    if not dt:
        return "Date TBA"
    return f"{_DAYS[dt.weekday()]}, {dt.day} {_MONTHS[dt.month - 1]} {dt.year}"


def event_date_short(article: object) -> str:
    dt = event_datetime(article)
    if not dt:
        return "Date TBA"
    return f"{dt.day} {_MONTHS_SHORT[dt.month - 1]} {dt.year}"


def event_date_ui(article: object, year: bool = False) -> str:
    """Compact UI date, e.g. "Wed 13 Jan" or "Wed 13 Jan 2027" (brand book: dates in UI)."""
    dt = event_datetime(article)
    if not dt:
        return "Date TBA"
    text = f"{_DAYS[dt.weekday()][:3]} {dt.day} {_MONTHS_SHORT[dt.month - 1]}"
    return f"{text} {dt.year}" if year else text


def event_end_time(article: object) -> str:
    """End time as HH:MM in Vienna time, or "" when no End_date is set."""
    raw = meta_value(article, "end_date")
    if not raw:
        return ""
    end = parser.parse(raw)
    if end.tzinfo is None:
        end = end.replace(tzinfo=VIENNA)
    return end.astimezone(VIENNA).strftime("%H:%M")


def _day_ui(day: date, month: bool = True) -> str:
    text = f"{_DAYS[day.weekday()][:3]} {day.day}"
    return f"{text} {_MONTHS_SHORT[day.month - 1]}" if month else text


def nearby_events(entries: list[dict[str, object]]) -> list[dict[str, object]]:
    """Events by other communities (NEARBY_EVENTS), soonest first.

    Adds `when` for display: "Sun 10 Jan · 16:00", "Sat 27 Feb" or
    "Fri 2 – Sat 3 Apr". A recurring event is listed once, with its next date.
    An event stays listed until the end of its last day.
    """
    today = build_now().date()
    rows = []
    for entry in entries:
        for raw in sorted(entry["dates"]):
            start = parser.isoparse(raw)
            first = start.date()
            last = parser.isoparse(entry["until"]).date() if entry.get("until") else first
            if last < today:
                continue
            when = _day_ui(first)
            if last > first:
                when = f"{_day_ui(first, month=first.month != last.month)} – {_day_ui(last)}"
            if ":" in raw:
                when = f"{when} · {start:%H:%M}"
            rows.append({**entry, "start": raw, "when": when})
            break
    return sorted(rows, key=lambda row: row["start"])


def resource_articles(articles: list[object]) -> list[object]:
    resources = category_articles(articles, "resources")
    return sorted(resources, key=lambda article: (int(meta_value(article, "order", "100")), article.title))


def _event_end(article: object, start: datetime) -> datetime:
    end_raw = meta_value(article, "end_date")
    if end_raw:
        end_dt = parser.parse(str(end_raw))
        if end_dt.tzinfo is None:
            end_dt = end_dt.replace(tzinfo=VIENNA)
        return end_dt.astimezone(timezone.utc)
    return start.astimezone(timezone.utc) + timedelta(hours=2)


def _event_location(article: object) -> str:
    parts = [meta_value(article, key, "") for key in ("venue", "address", "city")]
    return ", ".join(part for part in parts if part)


def outlook_url(article: object) -> str:
    start = event_datetime(article)
    if not start:
        return ""
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    params = {
        "path": "/calendar/action/compose",
        "rru": "addevent",
        "subject": getattr(article, "title", ""),
        "startdt": start.astimezone(timezone.utc).strftime(fmt),
        "enddt": _event_end(article, start).strftime(fmt),
        "body": meta_value(article, "description", ""),
        "location": _event_location(article),
    }
    return "https://outlook.live.com/calendar/0/deeplink/compose?" + urlencode(params)


def gcal_url(article: object) -> str:
    UTC = timezone.utc
    start = event_datetime(article)
    if not start:
        return ""

    end_raw = meta_value(article, "end_date")
    if end_raw:
        end_dt = parser.parse(str(end_raw))
        if end_dt.tzinfo is None:
            end_dt = end_dt.replace(tzinfo=VIENNA)
        end_dt = end_dt.astimezone(UTC)
    else:
        end_dt = start.astimezone(UTC) + timedelta(hours=2)

    start_utc = start.astimezone(UTC)
    fmt = "%Y%m%dT%H%M%SZ"

    title = getattr(article, "title", "")
    description = meta_value(article, "description", "")
    venue = meta_value(article, "venue", "")
    address = meta_value(article, "address", "")
    city = meta_value(article, "city", "")
    location = ", ".join(part for part in [venue, address, city] if part)

    params = {
        "action": "TEMPLATE",
        "text": title,
        "dates": f"{start_utc.strftime(fmt)}/{end_dt.strftime(fmt)}",
        "details": description,
        "location": location,
    }
    return "https://calendar.google.com/calendar/render?" + urlencode(params)


RSVP_PLATFORMS = [
    ("rsvp_meetup", "Meetup"),
    ("rsvp_luma", "Luma"),
    ("rsvp_kommunity", "Kommunity"),
]


def rsvp_links(article: object) -> list[dict[str, str]]:
    """RSVP buttons for an event, from Rsvp_meetup / Rsvp_kommunity / Rsvp_luma.

    Falls back to the single External_url / External_label pair when no
    per-platform link is set, so older events keep working.
    """
    links = []
    for key, platform in RSVP_PLATFORMS:
        url = meta_value(article, key).strip()
        if url:
            links.append({"url": url, "label": f"RSVP on {platform}", "platform": platform})
    if not links:
        url = meta_value(article, "external_url").strip()
        if url:
            label = meta_value(article, "external_label") or "RSVP"
            platform = "Meetup" if "meetup.com" in url else ""
            links.append({"url": url, "label": label, "platform": platform})
    return links


def speakers(article: object) -> list[dict[str, str]]:
    """Confirmed speakers from `Speakers: Name | photo/path.jpg; Other Name`."""
    result = []
    for entry in meta_value(article, "speakers").split(";"):
        name, _, photo = (part.strip() for part in entry.partition("|"))
        if name:
            initials = "".join(word[0] for word in name.split() if word)[:2]
            result.append({"name": name, "photo": photo, "initials": initials})
    return result


def group_resources(resources: list[object]) -> list[dict[str, object]]:
    labels = {
        "carinthia": "In Carinthia",
        "learn": "Learn Python",
        "ai": "Python and AI",
        "community": "Regional communities",
        "support": "Support PyCarinthia",
        "tools": "Tools",
    }
    groups = {key: [] for key in labels}
    for resource in resource_articles(resources):
        key = meta_value(resource, "resource_category", "tools").lower()
        if key not in groups:
            key = "tools"
        groups[key].append(resource)

    return [
        {"key": key, "label": label, "items": groups[key]}
        for key, label in labels.items()
        if groups[key]
    ]
