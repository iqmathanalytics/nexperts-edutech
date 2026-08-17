# -*- coding: utf-8 -*-
"""One-shot US rebrand + localization of cloned Academy files."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from site_config import (  # noqa: E402
    ADDRESS_COUNTRY,
    ADDRESS_FULL,
    ADDRESS_LOCALITY,
    ADDRESS_POSTAL,
    ADDRESS_REGION,
    ADDRESS_STREET,
    BRAND,
    EMAIL,
    LEGAL_NAME,
    MY_ONLY_FILES,
    MY_ONLY_PATHS,
    PHONE_DISPLAY,
    PHONE_E164,
    SITE,
    WHATSAPP_URL,
)

SKIP_NAMES = {
    "US_SEO_AUDIT.md",
    "New_Site_info.md",
    "apply_us_rebrand.py",
    "site_config.py",
    "site-config.js",
    "inject_seo_meta.py",
}

SKIP_DIRS = {".git", "node_modules", "__pycache__", "Students_Images"}

TEXT_SUFFIXES = {
    ".html",
    ".js",
    ".mjs",
    ".py",
    ".xml",
    ".txt",
    ".md",
    ".toml",
    ".json",
    ".example",
    ".css",
}

SALARY_MAP = (
    ("RM 2,500–4,000/mo", "$45k–$65k/yr"),
    ("RM 2,500–4,500/mo", "$45k–$70k/yr"),
    ("RM 3,000–5,000/mo", "$50k–$75k/yr"),
    ("RM 3,500–5,500/mo", "$55k–$85k/yr"),
    ("RM 4,500–7,000/mo", "$70k–$95k/yr"),
    ("RM 5,000–8,000/mo", "$75k–$110k/yr"),
    ("RM 5,000–9,000/mo", "$80k–$120k/yr"),
    ("RM 5,500–9,000/mo", "$85k–$125k/yr"),
    ("RM 6,000–10,000/mo", "$90k–$140k/yr"),
    ("RM 6,500–11,000/mo", "$95k–$145k/yr"),
    ("RM 7,000–11,000/mo", "$100k–$150k/yr"),
    ("RM 7,000–12,000/mo", "$105k–$155k/yr"),
    ("RM 8,000–14,000/mo", "$120k–$170k/yr"),
    ("RM 10,000–18,000/mo", "$140k–$190k/yr"),
    ("RM 11,000–18,000/mo", "$145k–$195k/yr"),
    ("RM 12,000–20,000/mo", "$155k–$210k/yr"),
    ("RM 12,000–22,000/mo", "$160k–$220k/yr"),
    ("RM 15,000–30,000/mo", "$180k–$250k/yr"),
    ("RM 16,000–28,000/mo", "$175k–$240k/yr"),
    ("RM 18,000–35,000/mo", "$190k–$280k/yr"),
    ("RM 5K–22K/mo", "$80k–$180k/yr"),
    ("RM 6K–28K/mo", "$90k–$200k/yr"),
    ("RM 4K–30K/mo", "$70k–$180k/yr"),
    ("RM 6K–18K/mo", "$95k–$165k/yr"),
    ("RM 4K–14K/mo", "$70k–$140k/yr"),
    ("RM 8K–35K/mo", "$120k–$220k/yr"),
)

LITERAL_PAIRS = [
    ("https://www.nexpertsacademy.com", SITE),
    ("http://www.nexpertsacademy.com", SITE),
    ("nexpertsacademy.com", "nexpertsedutech.com"),
    ("enquiry@nexpertsedutech.com", EMAIL),
    ("enquiry@nexpertsacademy.com", EMAIL),
    ("https://wa.me/601112216870", WHATSAPP_URL),
    ("+60 11-1221 6870", PHONE_DISPLAY),
    ("+60-1112216870", PHONE_DISPLAY),
    ("+60 11 1221 6870", PHONE_DISPLAY),
    ("601112216870", PHONE_E164.lstrip("+")),
    ("Nexperts Academy Sdn. Bhd.", LEGAL_NAME),
    ("Nexperts Academy Sdn Bhd", LEGAL_NAME),
    ("Nexperts Academy Malaysia", BRAND),
    ("Nexperts Academy", BRAND),
    ("Nexperts <span>Academy</span>", "Nexperts <span>EduTech</span>"),
    ("https://www.facebook.com/Nexpertsacademy", "#"),
    ("https://www.instagram.com/nexperts?igshid=YmMyMTA2M2Y%3D", "#"),
    ("https://www.instagram.com/nexperts/", "#"),
    ("https://www.linkedin.com/company/nexperts-academy-sdn-bhd/", "#"),
    ("https://www.tiktok.com/@nexperts_academy", "#"),
    ("https://www.youtube.com/channel/UC9yAHm3DmVqrVf4fJFKWEQA", "#"),
    ('<html lang="en">', '<html lang="en-US">'),
    ('<html lang="en-MY">', '<html lang="en-US">'),
    ("HRD Corp claim assistance", "Corporate / group training quote"),
    ("HRD Corp", "corporate training"),
    ("Yayasan Peneraju", "workforce programs"),
    ("NACSA frameworks", "US cybersecurity frameworks"),
    ("Malaysian PDPA", "applicable US privacy law"),
    ("the Malaysian PDPA", "applicable US privacy law"),
    ("PDPA", "privacy requirements"),
    ("GLC project environments", "public-sector project environments"),
    ("Petaling Jaya (HQ) · Albany, NY (US)", ADDRESS_FULL),
    ("Petaling Jaya (HQ)", "Albany, NY"),
    ("Kuala Lumpur, Malaysia", "Albany, NY"),
    ("Kuala Lumpur (HQ)", "Albany, NY"),
    ("in Kuala Lumpur", "in Albany, NY"),
    ("Kuala Lumpur", "Albany"),
    ("Malaysia's IT training academy", "IT certification training in the United States"),
    ("Malaysia's leading organisations", "teams who need exam-ready certifications"),
    ("Trusted by _Malaysia's_", "Built for _US_"),
    ("Malaysian enterprise", "US enterprise"),
    ("Malaysian employers", "US employers"),
    ("Malaysian banking", "US banking"),
    ("Malaysian government", "US organizations"),
    ("Malaysian corporate", "US corporate"),
    ("Malaysian market", "US market"),
    ("in Malaysia", "in the United States"),
    ("IT Training in Malaysia", "IT Training in the USA"),
    ("training in Malaysia", "training in the United States"),
    ("Course Malaysia", "Course USA"),
    ("<h4>Academy</h4>", "<h4>EduTech</h4>"),
    ("option>Malaysia — Petaling Jaya (HQ)</option>", f'option selected>United States — Albany, NY</option>'),
    ("option>United States — Albany, NY</option>", "option>United States — Albany, NY</option>"),
    ('<span class="ptag">privacy requirements</span>', '<span class="ptag">Privacy</span>'),
    ("0 _RM_", "0 extra "),
    ("Retake fee if you fail", "retake fee if you fail"),
]


def _round_to_10(n: float) -> int:
    return int(round(n / 10.0) * 10)


def _rm_span_to_usd(match: re.Match) -> str:
    raw = match.group(1).replace(",", "")
    try:
        myr = float(raw)
    except ValueError:
        return match.group(0)
    return f'<span class="price">${_round_to_10(myr * 0.24):,}</span>'


def _rm_orig_span_to_usd(match: re.Match) -> str:
    raw = match.group(1).replace(",", "")
    try:
        myr = float(raw)
    except ValueError:
        return match.group(0)
    return f'<span class="price-orig">${_round_to_10(myr * 0.24):,}</span>'


def transform(text: str) -> str:
    for a, b in LITERAL_PAIRS:
        text = text.replace(a, b)
    for a, b in SALARY_MAP:
        text = text.replace(a, b)

    text = re.sub(
        r'<span class="price">RM\s*([\d,]+(?:\.\d+)?)</span>',
        _rm_span_to_usd,
        text,
    )
    text = re.sub(
        r'<span class="price-orig">RM\s*([\d,]+(?:\.\d+)?)</span>',
        _rm_orig_span_to_usd,
        text,
    )
    text = re.sub(
        r"Expected salary range after [^:]+: <strong[^>]*>RM [^<]+</strong> depending on role and experience in the US market\.",
        "Typical US market pay for this path varies by role, region, and experience — ask us for a career consult.",
        text,
    )
    # Only rewrite salary-style monthly RM ranges — never tuition price= fields
    text = re.sub(
        r"RM\s*[0-9][0-9,]*(?:\s*[–-]\s*RM\s*[0-9][0-9,]*)?(?:/month|/mo)",
        "typical US market range (varies by role)",
        text,
    )

    text = re.sub(
        r'<meta name="google-site-verification" content="[^"]*"\s*/?>\n?',
        "",
        text,
    )
    text = re.sub(
        r'<meta name="facebook-domain-verification" content="[^"]*"\s*/?>\n?',
        "",
        text,
    )
    text = re.sub(
        r'<meta name="fb_admins_meta_tag" content="[^"]*"\s*/?>\n?',
        "",
        text,
    )
    text = re.sub(
        r'<meta property="fb:admins" content="[^"]*"\s*/?>\n?',
        "",
        text,
    )

    text = re.sub(
        r'"streetAddress"\s*:\s*"Unit 313[^"]*"',
        f'"streetAddress": "{ADDRESS_STREET}"',
        text,
    )
    text = re.sub(
        r'"addressLocality"\s*:\s*"Petaling Jaya"',
        f'"addressLocality": "{ADDRESS_LOCALITY}"',
        text,
    )
    text = re.sub(
        r'"addressRegion"\s*:\s*"Selangor"',
        f'"addressRegion": "{ADDRESS_REGION}"',
        text,
    )
    text = re.sub(
        r'"postalCode"\s*:\s*"46350"',
        f'"postalCode": "{ADDRESS_POSTAL}"',
        text,
    )
    text = re.sub(
        r'"addressCountry"\s*:\s*"MY"',
        f'"addressCountry": "{ADDRESS_COUNTRY}"',
        text,
    )
    text = re.sub(
        r'"telephone"\s*:\s*"\+60[^"]*"',
        f'"telephone": "{PHONE_DISPLAY}"',
        text,
    )
    text = re.sub(
        r'"email"\s*:\s*"[^"]*nexpertsedutech\.com"',
        f'"email": "{EMAIL}"',
        text,
    )
    text = re.sub(r'"sameAs"\s*:\s*\[[^\]]*\]', '"sameAs": []', text)
    return text


def noindex_my_only(rel: str, text: str) -> str:
    if rel not in MY_ONLY_FILES:
        return text
    if "noindex" in text.lower():
        return text
    return text.replace(
        "<head>",
        '<head>\n<meta name="robots" content="noindex, nofollow">',
        1,
    )


def iter_files() -> list[Path]:
    out: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name in SKIP_NAMES:
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {"_redirects"}:
            continue
        out.append(path)
    return out


def rebuild_sitemap() -> None:
    path = ROOT / "sitemap.xml"
    text = path.read_text(encoding="utf-8")
    text = text.replace("https://www.nexpertsacademy.com", SITE)
    text = text.replace("nexpertsacademy.com", "nexpertsedutech.com")
    text = text.replace(
        f"{SITE}/fortinet-certified-professional-network-security-course-malaysia",
        f"{SITE}/courses/fortinet-certified-professional-network-security",
    )
    text = text.replace(f"{SITE}/contact", f"{SITE}/contact")

    def drop_url(m: re.Match[str]) -> str:
        block = m.group(0)
        for p in MY_ONLY_PATHS:
            if f"{SITE}{p}" in block:
                return ""
        return block

    text = re.sub(r"<url>\s*<loc>.*?</url>", drop_url, text, flags=re.DOTALL)
    text = re.sub(r"\n{3,}", "\n\n", text)
    path.write_text(text, encoding="utf-8", newline="\n")
    print("Rebuilt sitemap.xml")


def main() -> None:
    changed = 0
    for path in iter_files():
        rel = path.relative_to(ROOT).as_posix()
        original = path.read_text(encoding="utf-8")
        text = transform(original)
        if path.suffix == ".html":
            text = noindex_my_only(rel, text)
        if text != original:
            path.write_text(text, encoding="utf-8", newline="\n")
            changed += 1
            print(f"updated {rel}")
    rebuild_sitemap()
    print(f"Done. {changed} files changed.")


if __name__ == "__main__":
    main()
