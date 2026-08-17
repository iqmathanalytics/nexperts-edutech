# Nexperts EduTech US Website – Rebrand & SEO Implementation

We already have a working website:

**Current website:** https://www.nexpertsacademy.com/
**New US website:** https://www.nexpertsedutech.com/

Rebrand the existing Nexperts Academy website into **Nexperts EduTech**, specifically targeting the **United States market**.

## Important Business Context

* `nexpertsacademy.com` remains the international website.
* Main international market: Malaysia.
* `nexpertsacademy.com` contains the latest/up-to-date international content and is already undergoing SEO.
* `nexpertsedutech.com` is a separate website specifically for the **United States**.
* Do NOT damage, modify, or negatively affect the existing Nexperts Academy SEO implementation.
* Treat Nexperts EduTech as a separate US-focused SEO property.

## Main Objective

Clone the existing site's structure, UI, components, functionality and design where appropriate, then rebrand and localize it for the US market.

Do NOT blindly duplicate the SEO implementation.

### SEO Strategy

Replicate the **technical SEO architecture and best practices** from Nexperts Academy, but create **new US-specific SEO implementation** for Nexperts EduTech.

Implement:

* US-focused page titles
* US-focused meta descriptions
* US-focused H1/H2/H3 structure
* US-focused keyword targeting
* US-specific landing page content
* US-specific internal linking
* US-specific canonical URLs
* US-specific XML sitemap
* US-specific robots.txt
* Open Graph metadata
* Twitter/X metadata
* Structured data / JSON-LD
* Organization schema
* EducationalOrganization schema where appropriate
* Course schema where appropriate
* Breadcrumb schema
* Local/business schema only where genuinely applicable
* Correct `lang="en-US"` configuration
* Proper canonical tags using `https://www.nexpertsedutech.com/`
* Clean, indexable URLs
* Proper 404 handling
* Image alt text
* SEO-friendly image filenames
* Core Web Vitals/performance optimization
* Mobile SEO
* Search Console readiness
* Google Analytics readiness

## Duplicate Content / International SEO

Do not simply copy all Nexperts Academy content word-for-word.

Identify content that can be shared conceptually and content that must be localized.

For equivalent regional pages, evaluate whether `hreflang` is appropriate between:

* Nexperts Academy international/Malaysia pages
* Nexperts EduTech US pages

Ensure `hreflang` references are reciprocal and use the correct regional URLs.

Do not use cross-domain canonical tags merely because content is similar.

Every canonical page on Nexperts EduTech should normally have a self-referencing canonical pointing to its own US URL.

## Brand Rebranding

Replace all Nexperts Academy branding with:

**Nexperts EduTech**

Update:

* Logo
* Brand name
* Favicon
* Page titles
* Footer
* Header
* Navigation
* Contact information
* Social links
* Copyright
* Emails
* CTAs
* Images containing branding
* Metadata
* Structured data
* Schema organization name
* URLs
* Any hardcoded Nexperts Academy references

Search the entire codebase for:

`Nexperts Academy`
`nexpertsacademy.com`
old brand names
old email addresses
old social links
old metadata
old canonical URLs

and replace/update them appropriately.

## US Localization

The new website must clearly target the United States.

Review and localize:

* Courses
* Training programs
* Certifications
* Pricing
* Currency
* Contact information
* Phone number formatting
* Address/location information
* Time zones
* CTAs
* Testimonials
* FAQs
* Course descriptions
* Career-related content
* Industry terminology
* Educational terminology

Do not invent business information. Use placeholders where actual US business information is unavailable.

## SEO Migration Check

Before changing anything, audit the existing Nexperts Academy implementation and document:

* Current routes
* Existing metadata
* Existing canonical tags
* Existing sitemap
* robots.txt
* Schema
* Google Analytics
* Search Console configuration
* Existing redirects
* Internal links
* Image SEO
* Blog/content URLs
* Existing indexed URLs

Create a comparison:

**Nexperts Academy SEO → Nexperts EduTech SEO**

Preserve successful technical patterns but create independent US-specific SEO values.

## Critical Requirement

Do not accidentally:

* point Nexperts EduTech canonicals to Nexperts Academy
* submit Nexperts Academy URLs in the Nexperts EduTech sitemap
* reference the wrong domain in structured data
* leave old domain URLs in internal links
* duplicate Malaysia-specific content unnecessarily
* create incorrect `hreflang`
* block Googlebot
* add accidental `noindex`
* expose staging URLs to search engines
* break existing Nexperts Academy SEO

## Development Workflow

1. Inspect the existing project structure.
2. Identify frontend framework and routing.
3. Identify all reusable components.
4. Identify current SEO implementation.
5. Audit all existing routes.
6. Create a US website route/content map.
7. Clone/reuse the UI architecture.
8. Rebrand to Nexperts EduTech.
9. Localize content for the US.
10. Implement independent US SEO.
11. Implement canonical URLs.
12. Implement sitemap.xml.
13. Implement robots.txt.
14. Implement structured data.
15. Implement appropriate hreflang relationships.
16. Update internal links.
17. Remove old-domain references.
18. Optimize performance and Core Web Vitals.
19. Run a complete technical SEO audit.
20. Build and test production deployment.

## Deliverables

Create/update the project so that:

* Nexperts Academy remains untouched as the international website.
* Nexperts EduTech becomes the US-focused website.
* Branding is completely separated.
* Content is US-focused.
* SEO is independently configured.
* Technical SEO follows the proven architecture of Nexperts Academy.
* No accidental duplicate/canonical/indexing issues exist.
* Production domain is `https://www.nexpertsedutech.com/`.

Before making major changes, inspect the existing codebase and explain the current architecture and SEO implementation. Then proceed with the rebrand systematically.
