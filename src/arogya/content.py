"""Everything the clinic may want to change. Edit here, then rebuild."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Hours:
    """Opening times. Days are numbered 0 (Sunday) to 6 (Saturday)."""

    first_day: int
    last_day: int
    opens: str  # 24-hour clock, "HH:MM"
    closes: str


@dataclass(frozen=True)
class Clinic:
    name: str
    tagline: str
    doctor: str
    phone: str
    whatsapp: str
    instagram: str  # the doctor's account
    clinic_instagram: str
    upi_id: str
    upi_name: str
    fee_inr: int
    doctor_photo: str
    site_url: str
    hours: Hours
    city: str = ""  # e.g. "Pune": adds the place to search results


@dataclass(frozen=True)
class Link:
    anchor: str
    label: str


@dataclass(frozen=True)
class Service:
    name: str
    summary: str
    description: str


@dataclass(frozen=True)
class Point:
    title: str
    description: str


@dataclass(frozen=True)
class Testimonial:
    name: str
    context: str
    quote: str


@dataclass(frozen=True)
class Story:
    name: str
    summary: str
    paragraphs: tuple


CLINIC = Clinic(
    name="Arogya Sutra",
    tagline="Nature Cure & Yoga Clinic",
    doctor="Dr. Vishaka Shashikumar Rao",
    phone="7758026980",
    whatsapp="917758026980",
    instagram="drvishakarao",
    clinic_instagram="aroghya_sutra",
    upi_id="vishpom@oksbi",
    upi_name="ArogyaSutra",
    fee_inr=500,
    doctor_photo="assets/img/doctor.jpg",
    site_url="https://arogya-sutra.in/",
    hours=Hours(first_day=1, last_day=6, opens="09:00", closes="18:00"),
    city="Bengaluru",
)

# Keep the same order as the sections on the page.
NAVIGATION = (
    Link("services", "Services"),
    Link("about", "Your doctor"),
    Link("stories", "Stories"),
    Link("payment", "Pay fee"),
    Link("contact", "Contact"),
)

SERVICES = (
    Service(
        'Yoga Therapy',
        "Asanas and breathing planned around your health concern.",
        (
            'Customised yoga programs targeting your specific health '
            'concerns — from posture correction to managing chronic '
            'conditions through therapeutic asanas and pranayama.'
        ),
    ),
    Service(
        'Nature Cure Treatments',
        "Water, mud and fasting therapies.",
        (
            'Hydrotherapy, mud therapy, fasting cures, and other '
            "naturopathic modalities that activate the body's innate "
            'healing intelligence.'
        ),
    ),
    Service(
        'Diet & Lifestyle Counseling',
        "A food and daily routine plan made for you.",
        (
            'Personalised nutrition plans and lifestyle modifications '
            'rooted in ayurvedic and modern naturopathic principles for '
            'lasting health transformation.'
        ),
    ),
    Service(
        'Detox Programs',
        "Structured cleansing through natural methods.",
        (
            'Structured detoxification protocols to cleanse the body of '
            'toxins, rejuvenate organs, and restore vitality through '
            'natural methods.'
        ),
    ),
    Service(
        'Stress Management & Meditation',
        "Mindfulness, relaxation and meditation.",
        (
            'Mind-body techniques including mindfulness, relaxation '
            'therapy, and meditation practices to combat stress, anxiety, '
            'and burnout effectively.'
        ),
    ),
    Service(
        'Weight Management & Chronic Disease Support',
        "Long-term support for weight and lifestyle conditions.",
        (
            'Holistic programs for sustainable weight loss and managing '
            'diabetes, hypertension, thyroid disorders, and other lifestyle'
            ' diseases naturally.'
        ),
    ),
)

STEPS = (
    Point(
        'Tell us your concern',
        (
            'Fill in the form with your name, phone number and what you '
            'need help with.'
        ),
    ),
    Point(
        'Send it on WhatsApp',
        (
            'Your details open as a ready message. Press send so it reaches'
            ' Dr. Vishaka.'
        ),
    ),
    Point(
        'Get your slot confirmed',
        (
            'We reply within 24 hours. Then pay the consultation fee by UPI'
            ' to secure it.'
        ),
    ),
    Point(
        'Begin your healing',
        'Meet Dr. Vishaka by video call or at the clinic.',
    ),
)

REASONS = (
    Point(
        'Drugless',
        'No medicines, no side effects. Pure natural healing methods only.',
    ),
    Point(
        'Personalised Care',
        (
            'Every treatment plan is individually designed for you and your'
            ' unique health profile.'
        ),
    ),
    Point(
        'Qualified Doctor',
        (
            'Certified Bachelor of Naturopathy & Yogic Sciences with '
            'fellowship training.'
        ),
    ),
    Point(
        'Long-term Wellness',
        (
            'We address root causes so you achieve lasting health, not '
            'temporary relief.'
        ),
    ),
)

ABOUT = (
    (
        'Arogya Sutra is dedicated to natural healing through the '
        'principles of Nature Cure and Yoga. Our goal is to restore balance'
        ' in the body, mind, and spirit using drugless interventions and '
        'holistic therapies that promote long-term wellness and healthy '
        'living.'
    ),
    (
        'Every consultation is personalised — we treat the root cause, not '
        "just the symptoms. Whether you're managing chronic illness, "
        'stress, or simply seeking a healthier lifestyle, we guide you '
        'every step of the way.'
    ),
)

TESTIMONIALS = (
    Testimonial(
        'Priya M.',
        'Thyroid Management Patient',
        (
            'After years of medication for thyroid issues, Dr. '
            "Vishaka's diet and yoga program helped me reduce my levels "
            'naturally. I feel more energetic than ever.'
        ),
    ),
    Testimonial(
        'Rahul S.',
        'Detox & Weight Management',
        (
            'The detox program completely transformed my digestion and '
            'skin. The approach is very personalised and Dr. Vishaka '
            'explains everything so clearly.'
        ),
    ),
    Testimonial(
        'Anita K.',
        'Stress Management Patient',
        (
            'I came for stress management and left with a completely '
            'new lifestyle. The meditation and breathing techniques '
            'have changed my daily routine for the better.'
        ),
    ),
)

STORIES = (
    Story(
        'Lekha N.',
        (
            'Digestive Health, 9-month programme'
        ),
        (
            (
                'For years, I struggled with recurring H. pylori issues. No'
                ' matter how many allopathic medicines I took, the problem '
                "kept coming back. There was a point where I couldn't even "
                'digest something as simple as a biscuit without suffering '
                'from bloating, acidity, and constant stomach discomfort. '
                'Eating became stressful because I never knew what would '
                'trigger my symptoms.'
            ),
            (
                "After following Vishaka's treatment for about 9 months, I "
                'can genuinely say the difference has been life changing. '
                'My digestion has improved tremendously, I can eat most '
                'foods without suffering, and even my sleep is so much '
                "better because my stomach isn't constantly bothering me "
                'anymore.'
            ),
            (
                'What makes Vishaka special is not just her knowledge, but '
                'the way she cares. She is incredibly patient, listens with'
                ' genuine concern, and treats every patient with so much '
                'heart. Throughout my journey, I always felt supported and '
                'understood.'
            ),
            (
                "I'm deeply grateful for everything she has done for me. "
                "The improvement I've experienced feels nothing short of "
                'magical, and I would recommend her to anyone without '
                'hesitation.'
            ),
        ),
    ),
    Story(
        'SKR',
        (
            'Hypertension, Diabetes & Weight, 4 years medication-free'
        ),
        (
            (
                'A patient went to several doctors, wanting medical help. '
                '"That\'s me" — and for almost 4 decades I wondered when I '
                'would cross this ocean of suffering and disease without '
                'medication. All I got was temporary relief to this '
                'unending sickness. Yes, my lovely friends: hypertension, '
                'over-weight issues and diabetes. I was succumbing to the '
                'thought that I would always be on medication in this '
                'lifetime at least, and even my diabetologist assured me of'
                ' that whenever I went to her for medical help.'
            ),
            (
                'It was only a few years ago that I met Dr. Vishaka — a '
                'young, loving, caring, intelligent and very optimistic '
                'naturopath from SDM College of Naturopathy and Yogic '
                'Sciences. My entire health manifestation changed. She '
                'quietly changed my lifestyle patterns with psychological, '
                'dietary and medical education, physiological insight and '
                'yoga — a holistic understanding of how it needs to be '
                'perceived.'
            ),
            (
                'Today I can proudly say with great confidence that I am '
                'healthy physically, mentally and psychologically — and of '
                'course, without any medication. Guys, just think of your '
                'medical expenses being close to nil. Wow. In the last 4 '
                'years, not even a fever or cold, which I was constantly '
                'plagued with.'
            ),
            (
                'I am excited, and from the bottom of my heart I would like'
                ' to express my gratitude to this wonderful doctor who '
                'changed my life. Fabulous work, Dr. Vishaka.'
            ),
        ),
    ),
)
