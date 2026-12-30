"""Turn content objects into HTML.

Every value is escaped unless it is already ``Markup``, so new content
cannot inject HTML by accident.
"""

import json
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = ROOT / "templates"

# Page sections from top to bottom: reorder here, one template file each.
SECTIONS = (
    "hero", "services", "about", "stories", "booking", "payment", "contact",
)
DAY_NAMES = (
    "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
    "Saturday",
)


class Markup(str):
    """HTML produced by this module, safe to insert as it is."""


def fill_string(source, **values):
    """Substitute ``values`` into ``source``, escaping plain text."""
    safe = {
        key: value if isinstance(value, Markup) else escape(str(value))
        for key, value in values.items()
    }
    return Markup(Template(source).substitute(safe))


def fill(template, **values):
    """Fill the named file from the templates folder."""
    name = template if "." in template else f"{template}.html"
    path = TEMPLATES / name
    return fill_string(path.read_text(encoding="utf-8"), **values)


def join(parts):
    """Concatenate rendered fragments."""
    return Markup("".join(parts))


def each(template, items, **extra):
    """Render one template per dataclass item."""
    return join(fill(template, **vars(item), **extra) for item in items)


def paragraphs(texts):
    """Wrap each text in a paragraph."""
    return join(fill_string("<p>$text</p>\n", text=text) for text in texts)


def upi_link(clinic):
    """Return the UPI deep link for the consultation fee."""
    query = urlencode({
        "pa": clinic.upi_id,
        "pn": clinic.upi_name,
        "cu": "INR",
        "am": clinic.fee_inr,
        "tn": "ConsultationFee",
    }, safe="@")
    return f"upi://pay?{query}"


def portrait(photo, name):
    """Return the doctor's photo, or initials until the file is added."""
    words = [word for word in name.split() if word != "Dr."]
    if not photo.is_file():
        initials = words[0][0] + words[-1][0]
        return fill_string(
            '<div class="portrait" aria-hidden="true">$initials</div>',
            initials=initials,
        )
    return fill_string(
        '<img class="portrait" src="$path" alt="$name">',
        path=photo.relative_to(ROOT).as_posix(),
        name=name,
    )


def render_stories(stories):
    """Render the long patient stories, collapsed after the opening."""
    return join(
        fill(
            "story",
            name=story.name,
            summary=story.summary,
            opening=story.paragraphs[0],
            rest=paragraphs(story.paragraphs[1:]),
        )
        for story in stories
    )


def clock(value):
    """Turn "18:00" into "6 PM" and "09:30" into "9:30 AM"."""
    hour, minute = (int(part) for part in value.split(":"))
    minutes = f":{minute:02d}" if minute else ""
    suffix = "AM" if hour < 12 else "PM"
    return f"{hour % 12 or 12}{minutes} {suffix}"


def page_title(clinic):
    """Headline shown in search results and browser tabs."""
    place = f", {clinic.city}" if clinic.city else ""
    return f"Online Naturopathy & Yoga{place} – {clinic.name}"


def description(clinic):
    """Summary shown under the title in search results."""
    place = f", {clinic.city}" if clinic.city else ""
    return (
        "Online naturopathy and yoga consultations with "
        f"{clinic.doctor}{place}. Clinic visits too. "
        f"Book on WhatsApp, fee \u20b9{clinic.fee_inr}."
    )


def one_word_name(clinic):
    """The name as people often type it, without spaces."""
    return clinic.name.replace(" ", "")


def search_data(clinic, services):
    """Describe the clinic for search engines (schema.org JSON-LD)."""
    hours = clinic.hours
    data = {
        "@context": "https://schema.org",
        "@type": "MedicalClinic",
        "name": f"{clinic.name} – {clinic.tagline}",
        "alternateName": [clinic.name, one_word_name(clinic)],
        "url": clinic.site_url,
        "image": clinic.site_url + "assets/img/share.jpg",
        "telephone": f"+{clinic.whatsapp}",
        "priceRange": f"\u20b9{clinic.fee_inr}",
        "address": {"@type": "PostalAddress", "addressCountry": "IN"},
        "employee": {"@type": "Person", "name": clinic.doctor},
        "sameAs": [
            f"https://www.instagram.com/{handle}"
            for handle in (clinic.clinic_instagram, clinic.instagram)
        ],
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": list(
                DAY_NAMES[hours.first_day:hours.last_day + 1]
            ),
            "opens": hours.opens,
            "closes": hours.closes,
        },
    }
    if clinic.city:
        data["address"]["addressLocality"] = clinic.city
    data["areaServed"] = {"@type": "Country", "name": "India"}
    data["availableService"] = [
        {"@type": "MedicalTherapy", "name": service.name}
        for service in services
    ]
    # "<" is escaped so no value can close the surrounding script element.
    return Markup(json.dumps(data).replace("<", "\\u003c"))


def page_values(content):
    """Return every value the page and section templates may use."""
    """Render the full document from a content module."""
    clinic = content.CLINIC
    hours = clinic.hours
    open_days = range(hours.first_day, hours.last_day + 1)
    return dict(
        clinic_name=clinic.name,
        one_word_name=one_word_name(clinic),
        tagline=clinic.tagline,
        doctor=clinic.doctor,
        portrait=portrait(ROOT / clinic.doctor_photo, clinic.doctor),
        phone=clinic.phone,
        whatsapp=clinic.whatsapp,
        instagram=clinic.instagram,
        clinic_instagram=clinic.clinic_instagram,
        fee=clinic.fee_inr,
        upi_id=clinic.upi_id,
        upi_link=upi_link(clinic),
        nav_links=each("nav_link", content.NAVIGATION),
        services=each("service_card", content.SERVICES),
        service_options=each("service_option", content.SERVICES),
        steps=each("step", content.STEPS),
        reasons=each("reason", content.REASONS),
        about=paragraphs(content.ABOUT),
        testimonials=each("testimonial", content.TESTIMONIALS),
        stories=render_stories(content.STORIES),
        days=f"{DAY_NAMES[hours.first_day]} to {DAY_NAMES[hours.last_day]}",
        times=f"{clock(hours.opens)} to {clock(hours.closes)}",
        closed_days=",".join(
            str(day) for day in range(7) if day not in open_days
        ),
        site_url=clinic.site_url,
        search_data=search_data(clinic, content.SERVICES),
        page_title=page_title(clinic),
        description=description(clinic),
        location=", ".join(filter(None, (clinic.city, "India"))),
        in_person=(
            f"in person in {clinic.city}" if clinic.city else "at the clinic"
        ),
    )


def render_page(content):
    """Render the full document from a content module."""
    values = page_values(content)
    return fill(
        "page",
        header=fill("sections/header", **values),
        sections=join(fill(f"sections/{name}", **values) for name in SECTIONS),
        footer=fill("sections/footer", **values),
        **values,
    )
