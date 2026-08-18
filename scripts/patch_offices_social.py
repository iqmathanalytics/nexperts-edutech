#!/usr/bin/env python3
"""Fix office dropdowns, restore MY office on contact (US first), set social URLs."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from site_config import SOCIAL_LINKS  # noqa: E402

OFFICE_SELECT = """<select name="office">
          <option selected>United States — Albany, NY</option>
          <option>Malaysia — Petaling Jaya</option>
          <option>Online / Virtual</option>
        </select>"""

OFFICE_SELECT_RE = re.compile(
    r"<select name=\"office\">\s*(?:<option[^>]*>[^<]*</option>\s*)+</select>",
    re.I,
)

SOCIAL_CLASS = {
    "nx-social-fb": SOCIAL_LINKS["facebook"],
    "nx-social-ig": SOCIAL_LINKS["instagram"],
    "nx-social-tt": SOCIAL_LINKS["tiktok"],
    "nx-social-li": SOCIAL_LINKS["linkedin"],
    "nx-social-yt": SOCIAL_LINKS["youtube"],
}

MY_OFFICE_CARD = """      <div class="office-card office-kl">
        <div class="office-flag-row">
          <span class="office-flag" aria-hidden="true">🇲🇾</span>
          <span class="office-pill">Sister academy</span>
        </div>
        <div class="office-country">Malaysia</div>
        <div class="office-city">Petaling Jaya, Selangor</div>
        <p class="office-sub">Nexperts Academy — the same vendor certifications from our Malaysia campus. US learners enrol with Nexperts EduTech.</p>
        <div class="office-details">
          <div class="odet">
            <span class="odet-icon" aria-hidden="true">📍</span>
            <div>
              <div class="odet-label">Address</div>
              <div class="odet-val">NEXPERTS ACADEMY SDN BHD<br>Unit 313, Block E, Phileo Damansara 1<br>Jalan 16/11 off Jalan Damansara, 46350<br>Petaling Jaya, Selangor, Malaysia</div>
            </div>
          </div>
          <div class="odet">
            <span class="odet-icon" aria-hidden="true">📞</span>
            <div>
              <div class="odet-label">Phone</div>
              <div class="odet-val"><a href="tel:+601112216870">+60 11-1221 6870</a></div>
            </div>
          </div>
          <div class="odet">
            <span class="odet-icon" aria-hidden="true">✉️</span>
            <div>
              <div class="odet-label">Email</div>
              <div class="odet-val"><a href="mailto:enquiry@nexpertsacademy.com">enquiry@nexpertsacademy.com</a></div>
            </div>
          </div>
          <div class="odet">
            <span class="odet-icon" aria-hidden="true">🔗</span>
            <div>
              <div class="odet-label">Website</div>
              <div class="odet-val"><a href="https://www.nexpertsacademy.com/" rel="noopener">nexpertsacademy.com</a></div>
            </div>
          </div>
        </div>
        <div class="office-hours"><span class="hours-dot"></span>Mon–Fri, 9:00 AM – 6:00 PM MYT · Classes weekdays &amp; selected weekends</div>
        <div class="map-embed">
          <iframe src="https://www.google.com/maps?q=Phileo+Damansara+1%2C+Jalan+16%2F11%2C+46350+Petaling+Jaya%2C+Selangor&amp;output=embed" allowfullscreen loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Nexperts Academy — Phileo Damansara 1, Petaling Jaya"></iframe>
        </div>
      </div>"""

KL_CARD_RE = re.compile(
    r'<div class="office-card office-kl">.*?</div>\s*(?=</div>\s*</div>\s*</section>)',
    re.S,
)


def patch_social(html: str) -> str:
    for cls, url in SOCIAL_CLASS.items():
        html = re.sub(
            rf'(<a\s+[^>]*class="[^"]*{re.escape(cls)}[^"]*"[^>]*href=")[^"]*(")',
            rf"\1{url}\2",
            html,
            flags=re.I,
        )
        html = re.sub(
            rf'(<a\s+href=")[^"]*("\s+class="[^"]*{re.escape(cls)}[^"]*")',
            rf"\1{url}\2",
            html,
            flags=re.I,
        )
    html = re.sub(
        r'(<a href=")[^"]*(" target="_blank" rel="noopener">LinkedIn</a>)',
        rf'\1{SOCIAL_LINKS["linkedin"]}\2',
        html,
    )
    html = re.sub(
        r'(<a href=")#[^"]*(" class="cm"[^>]*>\s*<span class="cm-icon"[^>]*>🔗</span>)',
        rf'\1{SOCIAL_LINKS["linkedin"]}\2',
        html,
        flags=re.S,
    )
    return html


def patch_contact_offices(html: str) -> str:
    html = html.replace(
        '<div class="eyebrow">Our office</div>',
        '<div class="eyebrow">Our offices</div>',
        1,
    )
    html = html.replace(
        '<h2 class="head">Find us in <em>Albany,</em><br><em class="m">New York.</em></h2>',
        '<h2 class="head">Find us in <em>Albany</em> and<br><em class="m">Petaling Jaya.</em></h2>',
        1,
    )
    html = html.replace(
        "Nexperts Edutech LLC — instructor-led and live online IT certification training for individuals and teams in the United States.",
        "Nexperts Edutech LLC in Albany, NY, and Nexperts Academy in Petaling Jaya — instructor-led and live online IT certification training.",
        1,
    )
    new, n = KL_CARD_RE.subn(MY_OFFICE_CARD + "\n", html, count=1)
    if n:
        return new
    return html


def iter_html() -> list[Path]:
    out: list[Path] = []
    for p in ROOT.rglob("*.html"):
        if any(x in p.parts for x in (".git", "node_modules")):
            continue
        out.append(p)
    return out


def main() -> int:
    n = 0
    for path in iter_html():
        cur = path.read_text(encoding="utf-8", errors="replace")
        new = OFFICE_SELECT_RE.sub(OFFICE_SELECT, cur)
        new = patch_social(new)
        if path.name == "contact.html":
            new = patch_contact_offices(new)
        if new != cur:
            path.write_text(new, encoding="utf-8", newline="\n")
            n += 1
            print(path.relative_to(ROOT).as_posix())
    print(f"updated {n} html files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
