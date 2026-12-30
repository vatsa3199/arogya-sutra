# Arogya Sutra

Website for Arogya Sutra, Nature Cure & Yoga Clinic (arogya-sutra.in).

## Editing

`index.html`, `robots.txt` and `sitemap.xml` are generated. Do not edit them by hand.

| To change | Edit |
| --- | --- |
| Services, stories, fee, phone, UPI ID, clinic hours, menu, city shown in search | `src/arogya/content.py` |
| A section's layout and wording | `templates/sections/`, one file each |
| Section order | `SECTIONS` in `src/arogya/render.py`, and `NAVIGATION` to match |
| Link preview image | `assets/img/share.jpg` (1200×630; redo it if the name or logo changes) |
| Look | `assets/css/` |
| Booking rules | `assets/js/booking-model.js` |
| Doctor photo | save it as `assets/img/doctor.jpg`, then rebuild |

Then rebuild and test (Python 3.9+ and Node 20+, no packages needed):

```sh
python3 build.py
python3 -m unittest discover -s tests
node --test tests/booking.test.js
```

Preview with `python3 -m http.server 8765 --bind 127.0.0.1` and open <http://127.0.0.1:8765>.
Commit the rebuilt `index.html` with your change.

GitHub Actions runs the same tests on every push. It reports failures but does not
stop GitHub Pages from publishing.
