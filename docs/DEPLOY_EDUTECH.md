# Deploy Nexperts EduTech (new property — not Academy)

This workspace is an **EduTech-only** checkout. Do **not** push to Academy (`iqmathanalytics/nexperts_website` / `nexpertsacademy.com`).

The fetch remote may still be named `academy-upstream` for reading RM list prices; **push URL is DISABLED**. EduTech ships only to [iqmathanalytics/nexperts-edutech](https://github.com/iqmathanalytics/nexperts-edutech).

## 1. GitHub repository

Repo: `https://github.com/iqmathanalytics/nexperts-edutech.git`

```bash
git remote add origin https://github.com/iqmathanalytics/nexperts-edutech.git
# Confirm Academy cannot be pushed:
git remote get-url --push academy-upstream
# → should be DISABLED or unset

git push -u origin main
```

Never: `git push academy-upstream`.

## 2. Cloudflare Pages

| Setting | Value |
|--------|--------|
| Project name | `nexperts-edutech` |
| Build command | `npm run build` |
| Build output directory | `/` |
| Python | `3.11` (`.python-version` / `PYTHON_VERSION=3.11`) |
| `wrangler.toml` `name` | `nexperts-edutech` (already set) |

Connect the **new** GitHub repo — not the Academy repo.

## 3. DNS & HTTPS

1. Attach custom domain **`www.nexpertsedutech.com`** on the Pages project.
2. On the Cloudflare **zone** (not in `_redirects`): Redirect Rules for **apex → www** and ensure **HTTP → HTTPS** / Always Use HTTPS.
3. Wait for active HTTPS before smoke tests.

## 4. Custom 404

Pages → **Settings** → Custom domain / 404 → set **`/404.html`**.

## 5. KV (course overrides)

1. Create a **new** KV namespace (e.g. `nexperts-edutech-course-overrides`).
2. Paste the namespace id into `wrangler.toml`:

```toml
[[kv_namespaces]]
binding = "COURSE_OVERRIDES"
id = "YOUR_NEW_NAMESPACE_ID"
```

3. Do **not** reuse Academy KV `94881d4bc10948e5840a0eb98ae70050`.
4. Commit + redeploy.

## 6. Production environment (encrypted)

| Variable | Notes |
|----------|--------|
| `BREVO_API_KEY` | Same Brevo account as Academy is OK for sending |
| `BREVO_SENDER_EMAIL` | `info@nexpertsedutech.com` — must be **verified in Brevo** (not `info@nexpertsai.com`) |
| `BREVO_SENDER_NAME` | `Nexperts EduTech` |
| `BREVO_INTERNAL_TO` | `info@nexpertsedutech.com` (not `enquiry@nexpertsacademy.com`) |
| `BREVO_ENQUIRY_SECRET` | Must match `secret` in `js/enquiry-config.js` |
| `ADMIN_USER` / `ADMIN_PASS` | `/admin/` login |
| `APPS_SCRIPT_ENQUIRY_URL` | Leave unset until EduTech has its own sheet — **never** the Academy script URL |
| `NEXPERTS_GA4_ID` | Optional until GA4 property exists |
| `NEXPERTS_GSC_VERIFICATION` | Optional; or fill `config/site_verification.json` |

Do **not** copy Academy sender, Academy inbox, Academy Apps Script URL, or GA4 `G-V7NE6K78L4`. If Cloudflare Pages already has Academy values, **edit Production env and redeploy**.

## 7. Smoke tests (after HTTPS)

- `/` homepage
- `/contact` and `/about` (Pages clean URLs — no 200 rewrites in `_redirects`)
- `/ceh`, `/courses/az-104` — enroll card shows **USD** (`$…`), JSON-LD `priceCurrency: "USD"`
- One Wix 301: `/about-us` → `/about`
- Enquiry POST (Brevo)
- `/admin/` login + draft save (Publish live needs KV)

## 8. Google Search Console

1. Add `https://www.nexpertsedutech.com/`
2. Verify (meta tag via `config/site_verification.json` / env, then `npm run build` + deploy)
3. Submit `https://www.nexpertsedutech.com/sitemap.xml`

## 9. Deploy log

Confirm **no** “Skipping remaining redirect lines”. If present, fix `_redirects` (dynamic budget / invalid status codes) before launch.

## 10. Academy

Keep Academy live and unmodified. This property is independent.

Also see: `docs/DEPLOY_CLOUDFLARE.md`, `US_SEO_AUDIT.md`.
