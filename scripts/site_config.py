# -*- coding: utf-8 -*-
"""Single source of truth for the Nexperts EduTech US website."""
from __future__ import annotations

SITE = "https://www.nexpertsedutech.com"
SITE_HOST = "www.nexpertsedutech.com"
HTML_LANG = "en-US"

BRAND = "Nexperts EduTech"
LEGAL_NAME = "Nexperts Edutech LLC"
OG_SITE_NAME = "Nexperts EduTech"

EMAIL = "info@nexpertsedutech.com"
PHONE_DISPLAY = "+1 (732) 266-6840"
PHONE_E164 = "+17322666840"
WHATSAPP_URL = "https://wa.me/17322666840"
CONTACT_PATH = "/contact"
CONTACT_ENQUIRE = "/contact#enquire"

ADDRESS_STREET = "54 State Street, Ste 804 #13408"
ADDRESS_LOCALITY = "Albany"
ADDRESS_REGION = "NY"
ADDRESS_POSTAL = "12207"
ADDRESS_COUNTRY = "US"
ADDRESS_COUNTRY_NAME = "United States"
ADDRESS_FULL = "54 State Street, Ste 804 #13408, Albany, New York 12207"
OFFICE_LABEL = "United States — Albany, NY"
OFFICE_LABEL_MY = "Malaysia — Petaling Jaya"
HOURS = "Monday–Friday, 9:00 AM – 5:00 PM ET"

SOCIAL_LINKS = {
    "linkedin": "https://www.linkedin.com/company/nexperts-academy-sdn-bhd/",
    "facebook": "https://www.facebook.com/Nexpertsacademy",
    "instagram": "https://www.instagram.com/nexperts?igshid=YmMyMTA2M2Y%3D",
    "youtube": "https://www.youtube.com/channel/UC9yAHm3DmVqrVf4fJFKWEQA",
    "tiktok": "https://www.tiktok.com/@nexperts_academy",
}

ACADEMY_SITE = "https://www.nexpertsacademy.com"

LOGO_PATH = "/image/nexperts-logo.png"
FAVICON_PATH = "/favicon.png"
OG_IMAGE = f"{SITE}{LOGO_PATH}"
OG_IMG_W = "260"
OG_IMG_H = "84"

# Malaysia-only URLs kept on disk but excluded from US IA / sitemap.
MY_ONLY_PATHS = frozenset(
    {
        "/chinese-new-year",
        "/tan-boon-heong-event",
        "/nexpert-x-universiti-teknologi-mara",
        "/blog/top-data-science-training-institutes-malaysia",
    }
)

MY_ONLY_FILES = frozenset(
    {
        "chinese-new-year.html",
        "tan-boon-heong-event.html",
        "nexpert-x-universiti-teknologi-mara.html",
        "blog/top-data-science-training-institutes-malaysia.html",
    }
)


def us_localize_text(s: str) -> str:
    """Replace Academy / Malaysia phrasing. Longer tokens first (Malaysian before Malaysia)."""
    if not s:
        return s
    out = s
    # Keep real office labels (otherwise "Malaysia"/"Petaling Jaya" become a second Albany option).
    out = out.replace("Malaysia — Petaling Jaya (HQ)", "\0MY_OFFICE\0")
    out = out.replace("Malaysia — Petaling Jaya", "\0MY_OFFICE\0")
    out = out.replace("Malaysia — Albany, NY", "\0MY_OFFICE\0")
    pairs = (
        ("https://www.nexpertsacademy.com", SITE),
        ("nexpertsacademy.com", "nexpertsedutech.com"),
        ("Nexperts Academy Sdn. Bhd.", LEGAL_NAME),
        ("Nexperts Academy Sdn Bhd", LEGAL_NAME),
        ("Nexperts Academy", BRAND),
        ("HRD Corp claimable", "employer-sponsored training"),
        ("HRD Corp", "corporate training"),
        ("HRD ready", "career-ready"),
        ("HRD-ready", "career-ready"),
        ("MY-context", "US-context"),
        ("MY government and GLCs", "US government and large enterprises"),
        ("MY government and GLC", "US government and large enterprise"),
        ("MY government", "US government"),
        ("MY GLC", "US enterprise"),
        ("MY MNCs and banks", "US enterprises and banks"),
        ("MY MNCs and tech firms", "US enterprises and tech firms"),
        ("MY MNCs and consulting", "US enterprises and consulting firms"),
        ("MY MNCs and ISPs", "US enterprises and service providers"),
        ("in MY MNCs", "in US enterprises"),
        ("MY MNCs", "US enterprises"),
        ("MY tech firms", "US tech firms"),
        ("MY project", "US project"),
        ("Banking / GLC", "Banking / enterprise"),
        ("and GLCs", "and large enterprises"),
        ("and GLC", "and large enterprise"),
        ("GLCs", "large enterprises"),
        ("GLC", "enterprise"),
        ("Bank Negara", "US banking regulators"),
        ("BNM RMiT", "US banking regulatory"),
        ("BNM and Bursa-listed", "US regulated and publicly listed"),
        ("BNM", "US banking regulators"),
        ("Bursa-listed", "publicly listed"),
        ("MyDigital", "digital transformation"),
        ("MyCERT", "CISA / US-CERT"),
        ("MAMPU", "public-sector IT"),
        (", TM,", ", telecom,"),
        ("Klang Valley", "US metro markets"),
        ("Kuala Lumpur", "Albany"),
        ("Malaysian", "US"),
        ("in Malaysia", "in the United States"),
        ("IT Training in Malaysia", "IT Training in the USA"),
        ("Training Malaysia", "Training USA"),
        ("Certification Malaysia", "Certification USA"),
        ("Course Malaysia", "Course USA"),
        ("Malaysia", "United States"),
        ("PDPA", "privacy law"),
        ("the United Statesn", "US"),
        ("United Statesn", "US"),
        ("Training the United States", "Training USA"),
        ("Certification the United States", "Certification USA"),
        ("Course the United States", "Course USA"),
        # Alumni employer lines — keep quotes, drop MY client branding
        ("Maybank Innovation", "Financial Services"),
        ("Maybank Group", "Financial Services"),
        ("Maybank", "Financial Services"),
        ("PETRONAS Digital", "Energy Sector"),
        ("PETRONAS ICT", "Energy Sector"),
        ("PETRONAS", "Energy Sector"),
        ("typical US market range (varies by role)", "competitive US market pay"),
    )
    for a, b in pairs:
        out = out.replace(a, b)
    out = out.replace("\0MY_OFFICE\0", "Malaysia — Petaling Jaya")
    return out


def strip_invented_course_prices(s: str) -> str:
    """Keep Offer prices; convert leftover MYR tuition to static USD (MYR×0.24→$10)."""
    if not s:
        return s
    import re

    def round_to_10(n: float) -> int:
        return int(round(n / 10.0) * 10)

    def pair_repl(m: re.Match) -> str:
        try:
            n = float(m.group(1))
        except ValueError:
            return m.group(0)
        usd = round_to_10(n * 0.24)
        return m.group(0).replace(m.group(1), str(usd)).replace("MYR", "USD")

    s = re.sub(
        r'"price"\s*:\s*"(\d+(?:\.\d+)?)"([\s\S]{0,120})"priceCurrency"\s*:\s*"MYR"',
        pair_repl,
        s,
        flags=re.I,
    )
    s = re.sub(r'"priceCurrency"\s*:\s*"MYR"', '"priceCurrency": "USD"', s, flags=re.I)
    s = s.replace('"inLanguage": "en"', '"inLanguage": "en-US"')
    s = s.replace('"inLanguage":"en"', '"inLanguage":"en-US"')
    return s
