"""Checks on the generated page: security, accessibility and consistency."""

import json
import re
import sys
import unittest
from dataclasses import replace
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from arogya import content  # noqa: E402
from arogya.build import build_files, build_page  # noqa: E402
from arogya.render import (  # noqa: E402
    Markup, description, fill_string, page_title, portrait, search_data,
)


DATA_BLOCK = "application/ld+json"


class _Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class PageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = build_page()
        parser = _Collector()
        parser.feed(cls.page)
        cls.tags = parser.tags
        cls.ids = [a["id"] for _, a in cls.tags if "id" in a]

    def test_committed_page_is_up_to_date(self):
        committed = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertEqual(committed, self.page, "run: python3 build.py")

    def test_no_unfilled_placeholders(self):
        self.assertNotRegex(self.page, r"\$[a-z_{]")

    def test_content_contains_no_markup(self):
        self.assertNotRegex(self.page, r"&lt;/?[a-z]")

    def test_csp_is_strict(self):
        policy = next(
            a["content"] for t, a in self.tags
            if a.get("http-equiv") == "Content-Security-Policy"
        )
        self.assertIn("default-src 'none'", policy)
        self.assertNotIn("unsafe", policy)
        self.assertNotIn("http", policy)

    def test_no_inline_code_or_styles(self):
        for tag, attrs in self.tags:
            self.assertNotEqual(tag, "style")
            self.assertNotIn("style", attrs, tag)
            self.assertFalse([k for k in attrs if k.startswith("on")], tag)
            if tag == "script" and attrs.get("type") != DATA_BLOCK:
                self.assertIn("src", attrs)

    def test_no_third_party_resources(self):
        for tag, attrs in self.tags:
            if tag in ("script", "img", "link") and attrs.get(
                "rel"
            ) != "canonical":
                url = attrs.get("src") or attrs.get("href", "")
                self.assertNotRegex(url, r"^(https?:)?//", url)

    def test_local_files_exist(self):
        for tag, attrs in self.tags:
            url = attrs.get("src") or attrs.get("href", "")
            if url.startswith("assets/"):
                self.assertTrue((ROOT / url).is_file(), url)

    def test_css_files_reference_existing_files(self):
        for sheet in (ROOT / "assets/css").glob("*.css"):
            for url in re.findall(r"url\(['\"]?([^'\")]+)", sheet.read_text()):
                self.assertTrue((sheet.parent / url).resolve().is_file(), url)

    def test_new_tab_links_are_isolated(self):
        for tag, attrs in self.tags:
            if attrs.get("target") == "_blank":
                self.assertIn("noopener", attrs.get("rel", ""), tag)

    def test_ids_are_unique_and_anchors_resolve(self):
        self.assertEqual(len(self.ids), len(set(self.ids)))
        for _, attrs in self.tags:
            href = attrs.get("href", "")
            if href.startswith("#") and len(href) > 1:
                self.assertIn(href[1:], self.ids)

    def test_every_form_field_has_a_label(self):
        labelled = {a.get("for") for t, a in self.tags if t == "label"}
        for tag, attrs in self.tags:
            if tag in ("input", "select", "textarea"):
                self.assertIn(attrs["id"], labelled)

    def test_fee_matches_payment_link(self):
        self.assertIn(f"am={content.CLINIC.fee_inr}&", self.page)
        self.assertIn(f"&#8377;{content.CLINIC.fee_inr}", self.page)

    def test_every_service_is_selectable(self):
        options = [a.get("value") for t, a in self.tags if t == "option"]
        for service in content.SERVICES:
            self.assertIn(service.name, options)

    def test_sections_follow_the_patient_journey(self):
        found = [a["id"] for t, a in self.tags if t == "section" and "id" in a]
        self.assertEqual(found, [
            "services", "about", "stories", "booking", "payment", "contact",
        ])

    def test_menu_follows_page_order(self):
        anchors = [link.anchor for link in content.NAVIGATION]
        self.assertEqual(anchors, sorted(anchors, key=self.ids.index))
        self.assertIn("payment", anchors)

    def test_hours_come_from_content(self):
        form = next(a for t, a in self.tags if a.get("id") == "booking-form")
        self.assertEqual(form["data-closed-days"], "0")
        self.assertIn("Monday to Saturday", self.page)
        for path in (ROOT / "templates").rglob("*.html"):
            self.assertNotRegex(path.read_text(), r"Monday|\d ?[AP]M", path)

    def test_search_data_describes_the_clinic(self):
        block = re.search(
            rf'<script type="{re.escape(DATA_BLOCK)}">(.*?)</script>',
            self.page, re.S,
        )
        data = json.loads(block.group(1))
        self.assertEqual(data["@type"], "MedicalClinic")
        self.assertEqual(data["telephone"], "+917758026980")
        hours = data["openingHoursSpecification"]
        self.assertEqual((hours["opens"], hours["closes"]), ("09:00", "18:00"))
        self.assertNotIn("Sunday", hours["dayOfWeek"])

    def test_share_image_exists(self):
        image = next(
            a["content"] for _, a in self.tags
            if a.get("property") == "og:image"
        )
        path = image.removeprefix(content.CLINIC.site_url)
        self.assertTrue((ROOT / path).is_file(), path)


class SearchTest(unittest.TestCase):
    def test_search_console_stays_verified(self):
        # Google re-checks this tag; removing it loses Search Console access.
        self.assertIn('name="google-site-verification"', build_page())

    def test_crawler_files_are_up_to_date(self):
        for name, text in build_files().items():
            committed = (ROOT / name).read_text(encoding="utf-8")
            self.assertEqual(committed, text, "run: python3 build.py")

    def test_crawlers_are_pointed_at_the_sitemap(self):
        files = build_files()
        url = content.CLINIC.site_url
        self.assertIn(f"Sitemap: {url}sitemap.xml", files["robots.txt"])
        self.assertIn(f"<loc>{url}</loc>", files["sitemap.xml"])

    def test_title_and_description_fit_search_results(self):
        clinic = replace(content.CLINIC, city="Bengaluru")
        self.assertIn("Naturopathy", page_title(clinic))
        self.assertLessEqual(len(page_title(clinic)), 60)
        self.assertLessEqual(len(description(clinic)), 160)

    def test_online_consultations_lead(self):
        clinic = content.CLINIC
        self.assertTrue(page_title(clinic).startswith("Online"))
        self.assertTrue(description(clinic).startswith("Online"))
        self.assertIn('"areaServed"', search_data(clinic, ()))
        self.assertIn("Bengaluru, India", build_page())

    def test_one_word_spelling_of_the_name_is_searchable(self):
        data = json.loads(search_data(content.CLINIC, ()))
        self.assertEqual(
            data["alternateName"], ["Arogya Sutra", "ArogyaSutra"]
        )
        footer = build_page().split("<footer", 1)[1]
        self.assertIn("(ArogyaSutra)", footer)

    def test_footer_links_only_the_clinic_instagram(self):
        urls = [
            "https://www.instagram.com/aroghya_sutra",
            "https://www.instagram.com/drvishakarao",
        ]
        data = json.loads(search_data(content.CLINIC, ()))
        self.assertEqual(data["sameAs"], urls)
        footer = build_page().split("<footer", 1)[1]
        self.assertIn(f'href="{urls[0]}"', footer)
        self.assertNotIn(urls[1], footer)

    def test_city_is_used_only_when_set(self):
        without = replace(content.CLINIC, city="")
        self.assertNotIn(",", page_title(without))
        self.assertNotIn("addressLocality", search_data(without, ()))
        with_city = replace(content.CLINIC, city="Testville")
        for text in (page_title(with_city), description(with_city),
                     search_data(with_city, ())):
            self.assertIn("Testville", text)


class EscapingTest(unittest.TestCase):
    def test_plain_text_is_escaped(self):
        out = fill_string("<p>$x</p>", x='<script>"&')
        self.assertEqual(out, "<p>&lt;script&gt;&quot;&amp;</p>")

    def test_markup_is_kept(self):
        out = fill_string("<p>$x</p>", x=Markup("<b>ok</b>"))
        self.assertEqual(out, "<p><b>ok</b></p>")


class PortraitTest(unittest.TestCase):
    def test_initials_until_a_photo_exists(self):
        out = portrait(ROOT / "missing.jpg", "Dr. Vishaka Shashikumar Rao")
        self.assertIn(">VR<", out)
        self.assertNotIn("<img", out)

    def test_photo_is_used_when_present(self):
        out = portrait(ROOT / "assets/img/hero.jpg", "Dr. A B")
        self.assertIn('src="assets/img/hero.jpg"', out)
        self.assertIn('alt="Dr. A B"', out)


if __name__ == "__main__":
    unittest.main()
