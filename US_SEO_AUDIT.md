# Nexperts Academy SEO → Nexperts EduTech SEO

Audit of the cloned Academy implementation and the independent US mapping. Academy (`nexpertsacademy.com`) is not modified.

## Architecture (preserved)

| Piece | Academy pattern | EduTech |
| --- | --- | --- |
| Stack | Static HTML + Python generators, Cloudflare Pages, Netlify-compatible functions | Same |
| Pretty URLs | `_redirects` 301s + Cloudflare Pages clean URLs | Same; **no** CF-unsafe 200 rewrites for `/about`, `/contact`, `/privacy-policy` |
| Canonicals | `scripts/inject_seo_meta.py` + `scripts/align_canonical_urls.py` | Same scripts; `SITE` = `https://www.nexpertsedutech.com` |
| Sitemap / robots | `sitemap.xml`, `robots.txt` Allow `/`, Disallow `/admin/` | EduTech host only |
| Schema | JSON-LD Course, FAQ, EducationalOrganization, BreadcrumbList | Same types; US org + self URLs; Course `Offer` uses **USD** |
| Pricing | IP geo MYR→GBP/AED/INR overlay | **Removed**; static USD from MYR×0.24 (round $10) in HTML + schema |
| Analytics | GA4 `G-V7NE6K78L4` injected at build | Stripped; set `NEXPERTS_GA4_ID` or `config/ga4.json` |
| Search Console | Academy verification in every SEO block | Placeholders: `NEXPERTS_GSC_VERIFICATION` / `config/site_verification.json` |
| Enquiry | Brevo + Academy Apps Script | Placeholders; inbox `info@nexpertsedutech.com` |

## Academy routes (source)

- Home `/`, About `/about`, Contact `/contact` (`/contact-us` 301), Privacy `/privacy-policy`
- Root courses: `/ccna`, `/ceh`, `/python-bootcamp`, `/data-science-with-python`
- Catalog: `/courses/{slug}` (~110 pages)
- Blog, workshops, events, community, 404, admin (`noindex`)
- Fortinet vanity: `/fortinet-certified-professional-network-security-course-malaysia`

Academy canonicals, OG, Twitter, and sitemap all used `https://www.nexpertsacademy.com`. Homepage `lang="en"` (not `en-MY`). GSC + Facebook verification tokens were copied into every SEO block — **not reused** on EduTech.

## hreflang

**Not implemented.** Reciprocal `hreflang` would require editing Academy pages. EduTech uses self-referencing canonicals only. Revisit when Academy can add matching `en-US` / `en-MY` (or `x-default`) tags.

## Wix URL map (existing US indexation)

Live Wix site URLs 301 to EduTech pretty routes:

| Wix | Destination |
| --- | --- |
| `/about-us` | `/about` |
| `/contact-us` | `/contact` |
| `/aws-architect` | `/courses/aws-solutions-architect-associate` |
| `/azure-admin-associate` | `/courses/az-104` |
| `/certified-ethical-hacker` | `/ceh` |
| `/comptia-security` | `/courses/comptia-security-plus` |
| `/powerbi` | `/courses/pl-300` |
| `/ai-ml` | `/courses/ai-ml-bootcamp` |
| `/data-analytics-with-python` | `/courses/sql-for-data-professionals` |
| `/digital-marketing` | `/courses/digital-marketing` |
| `/ccnp` | `/courses/ccnp-enterprise` |
| `/ccnp-dc` | `/courses/cisco-dccor` |
| `/thank-you` | `/contact` |
| `/ccna` | `/ccna` (unchanged) |
| `/data-science-with-python` | `/data-science-with-python` (unchanged) |

## Malaysia-only (out of US IA + sitemap)

- `/chinese-new-year`
- `/tan-boon-heong-event`
- `/nexpert-x-universiti-teknologi-mara`
- `/blog/top-data-science-training-institutes-malaysia`

Files remain on disk with `noindex`. No cross-domain 301 to Academy.

## Business facts used (from live nexpertsedutech.com)

- Nexperts Edutech LLC, Albany NY registered address
- +1 (732) 266-6840 (WhatsApp)
- `info@nexpertsedutech.com`
- Public USD tuition on enroll cards + Course `Offer` (`priceCurrency: USD`); conversion locked at MYR × 0.24 → nearest $10
- Albany used (not the About page’s conflicting Houston line)

## Pricing / content phases (shipped)

1. **Static USD catalog** — geo/regional overlay removed; RM restored from `academy-upstream`, converted, baked into HTML + JSON-LD; admin Publish live still edits names/duration/intake and explicit USD overrides only.
2. **US copy** — MY government / GLC / HRD / MY-context / MY employer framing localized; MY-only pages stay `noindex`.
3. **SEO** — USD Offers; CF-unsafe `/about|contact|privacy-policy` 200 rewrites removed from `_redirects`; GA4 + GSC placeholders via env/config; this audit updated.
4. **Deploy** — new GitHub + Cloudflare Pages property only; never push `academy-upstream` (see `docs/DEPLOY_EDUTECH.md`).

## Do not copy from Academy

- GA4 measurement ID
- Google / Facebook site verification tokens
- Cloudflare KV namespace `94881d4bc10948e5840a0eb98ae70050`
- Brevo secret, Apps Script web app URL, leads spreadsheet
- Canonicals, sitemap entries, or schema `url` pointing at `nexpertsacademy.com`

## Post go-live checklist

- Add property `https://www.nexpertsedutech.com/` in Google Search Console; paste verification into `config/site_verification.json` or `NEXPERTS_GSC_VERIFICATION`; rebuild
- Submit `sitemap.xml`
- Set Pages **Custom 404** = `/404.html`
- Confirm deploy log has **no** “Skipping remaining redirect lines”
- Spot-check Wix 301s, enquiry POST, `/admin/` login, enroll card + Offer on `/courses/az-900`, `/ceh`
