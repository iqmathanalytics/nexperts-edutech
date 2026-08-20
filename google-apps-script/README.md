# Website enquiries → Google Sheet (Apps Script)

This folder contains **Google Apps Script** bound to your **Google Sheet**. The current `EnquiryWebhook.gs` **only appends a row** for each POST — it does **not** send email. Use **Brevo + Netlify** (below) for student and team emails.

## What the Apps Script does

1. Accepts `POST` with the same JSON payload as the website (`first`, `last`, `email`, …).
2. Optionally checks `ENQUIRY_SECRET` (must match `secret` in `js/enquiry-config.js` if set).
3. **Appends one row** to the **`Enquiries`** sheet (cells use **text** number format `@`, and values that start with `+`, `=`, `-`, or `@` are prefixed so Sheets does not treat them as formulas).

## One-time setup

1. Open the **Google Sheet** that should store leads (or create a new one).
2. **Extensions → Apps Script** → paste **`EnquiryWebhook.gs`** (project must stay **bound** to that spreadsheet).
3. Run **`setupSheetHeaders`** once → **Run** → approve permissions (creates/clears the `Enquiries` tab and headers).
4. *(Recommended)* **Project Settings → Script properties** → add:
   - `ENQUIRY_SECRET` = a long random string (same value as `secret` in `js/enquiry-config.js` if the site POSTs to this web app).
5. **Deploy → New deployment** → **Web app**
   - **Execute as:** *Me*
   - **Who has access:** *Anyone*
6. Copy the **Web App URL** into `js/enquiry-config.js` → `webAppUrl` **only if** you set `provider: "apps_script"` to log rows via Google (see note below).

## Testing the sheet

- In the script editor, run **`testAppendSampleRow`** once, then open the **`Enquiries`** tab — you should see a sample row.
- Or POST from the site with `provider: "apps_script"` and a valid `webAppUrl`, then confirm a new row appears.
- After each web POST, check the **`WebhookLog`** tab (same spreadsheet). If rows are missing but Executions show **Completed**, look at the **Error** column — common values:
  - **`forbidden`** — `ENQUIRY_SECRET` in Script properties does not match `secret` in `js/enquiry-config.js` / `BREVO_ENQUIRY_SECRET` on hosting. Fix the value or **delete** `ENQUIRY_SECRET` to disable the check.
  - **`empty_payload`** — POST body not parsed; redeploy Web app and confirm URL ends with `/exec`.
  - **`no_spreadsheet`** — set Script property **`SPREADSHEET_ID`** to your sheet ID (default in code: master leads sheet).

## Script properties (recommended)

| Property | Purpose |
|----------|---------|
| `SPREADSHEET_ID` | Google Sheet ID to write rows (defaults to `1vuZbvwAkuwIFU1F-CLjz8xMOKRXpJp0vqKCGbiZt0PE` if unset) |
| `ENQUIRY_SECRET` | Optional; must match website `secret` and hosting `BREVO_ENQUIRY_SECRET` |

## Security (practical)

- **Set `ENQUIRY_SECRET`** in production to the **same string** as `secret` in `js/enquiry-config.js` and as `BREVO_ENQUIRY_SECRET` on Netlify (the Netlify function overwrites `secret` on the sheet payload from those env vars when set). If you see **`forbidden`** from the web app, this property is missing or wrong — either fix it to match or **remove** the `ENQUIRY_SECRET` property entirely to disable the check.
- Apps Script has execution time and URL fetch quotas; sheet-only usage is light.

### Using Brevo for email and Apps Script for the sheet

With **`provider: "brevo"`** in `js/enquiry-config.js`, the **`enquiry-brevo`** server function sends email via Brevo, then **POSTs** to your Apps Script web app so **`EnquiryWebhook.gs`** can append a row. By default it uses the same URL as **`webAppUrl`** in `js/enquiry-config.js`; set **`APPS_SCRIPT_ENQUIRY_URL`** in hosting env only to override. The function uses **`redirect: follow`** (Node keeps the POST through Google’s 302 to `googleusercontent.com`). The payload **`secret`** sent to Apps Script is taken from **`APPS_SCRIPT_ENQUIRY_SECRET`** or **`BREVO_ENQUIRY_SECRET`** when set, so it matches **Script properties → `ENQUIRY_SECRET`**. **Redeploy** the Apps Script **Web app** after changing `EnquiryWebhook.gs`. A successful API response may include **`sheetLogged: true`**; if the sheet step fails, check **`sheetError`** / **`sheetHint`** in the JSON. Restart **`netlify dev`** after editing `.env`.

---

## Alternative: Brevo (transactional email via Netlify)

If **Google / Apps Script mail is not reaching inboxes** (spam, Workspace routing, or group rules), use **Brevo** instead. The browser calls a **Netlify serverless function**, which sends two emails through Brevo’s API (same content as this script: student acknowledgement + internal lead to `info@nexpertsedutech.com`).

### What you need to provide

1. **Brevo account** — [brevo.com](https://www.brevo.com/) (free tier includes transactional sends).
2. **Brevo SMTP API key** — Dashboard → SMTP & API → API keys → create a key with permission to send transactional emails.
3. **A verified sender in Brevo** — Domains & senders → add and verify the domain (or verify a single sender email). You will send **from** this address (e.g. `noreply@yourdomain.com` or a verified mailbox).
4. **Netlify** — Site must be deployed on Netlify (same site that serves `/.netlify/functions/enquiry-brevo`).

### Netlify environment variables

In **Site configuration → Environment variables**, add:

| Variable | Required | Description |
|----------|----------|-------------|
| `BREVO_API_KEY` | Yes | Your Brevo API key (never put this in the frontend). |
| `BREVO_SENDER_EMAIL` | Yes | Verified sender email in Brevo. |
| `BREVO_SENDER_NAME` | No | Display name (default: `Nexperts EduTech`). |
| `BREVO_INTERNAL_TO` | No | Inbox for lead notifications (reply-to on student mail + internal `to`). Same value as `teamInbox` in `js/enquiry-config.js`. **Aliases:** `BREVO_ENQUIRY_TO`, `NEXPERTS_ENQUIRY_EMAIL`, `ENQUIRY_EMAIL` (first non-empty wins). **Multiple:** comma- or semicolon-separated list. |
| `BREVO_ENQUIRY_SECRET` | Recommended | Same string as `secret` in `js/enquiry-config.js` to block random POSTs. |
| `BREVO_ALLOWED_ORIGINS` | No | CORS `Access-Control-Allow-Origin` (default `*`). Set to your site origin if you lock it down. |
| `NEXPERTS_PUBLIC_SITE_URL` | No | Base URL for CTA links in emails (default `https://www.nexpertsedutech.com`). |
| `NEXPERTS_LEADS_SHEET_URL` | No | Google Sheet link shown on the internal lead email (defaults to your shared Enquiries sheet). |
| `APPS_SCRIPT_ENQUIRY_URL` | No | Google Apps Script **web app** URL (`…/macros/s/…/exec`). When set, each successful Brevo enquiry is forwarded to the script for **sheet logging**. Aliases: `NEXPERTS_APPS_SCRIPT_WEBAPP_URL`, `GOOGLE_APPS_SCRIPT_ENQUIRY_URL`. |
| `APPS_SCRIPT_ENQUIRY_SECRET` | No | If set, overrides `secret` on the payload sent **only** to Apps Script (use when `ENQUIRY_SECRET` in Script properties must differ from the browser). Otherwise `BREVO_ENQUIRY_SECRET` or the client `secret` is used. |

Redeploy the site after changing env vars.

### Frontend config (`js/enquiry-config.js`)

```js
window.NEXPERTS_ENQUIRY_CONFIG = {
  provider: "brevo",
  brevoEndpoint: "/.netlify/functions/enquiry-brevo",
  secret: "same-as-BREVO_ENQUIRY_SECRET",
  teamInbox: "same-as-BREVO_INTERNAL_TO",
  webAppUrl: "https://script.google.com/macros/s/…/exec", // copy to APPS_SCRIPT_ENQUIRY_URL on Netlify for sheet logging
};
```

For local testing with `netlify dev`, the function URL is the same path on `http://localhost:8888` (or whatever port Netlify prints).

### Local machine (`netlify dev`)

1. Copy `.env.example` → `.env` and fill `BREVO_API_KEY`, `BREVO_SENDER_EMAIL` (must be **verified** in Brevo for your domain, e.g. `noreply@nexpertsedutech.com`), optionally `BREVO_INTERNAL_TO`, and optionally **`APPS_SCRIPT_ENQUIRY_URL`** (same as `webAppUrl` in `enquiry-config.js`) to test sheet logging locally. The file `.env` is **gitignored** — do not commit it.
2. In `js/enquiry-config.js` set `provider: "brevo"`.
3. From the repo root: `npm install` then `npm run dev` (or `npx netlify dev` if you prefer not to install deps).
4. Open the URL Netlify prints (often `http://localhost:8888`) and submit **contact.html** or the home “Enquire” modal. Watch the terminal for function logs if something fails.

### Files involved

- `netlify/functions/enquiry-brevo.mjs` — handler that calls `https://api.brevo.com/v3/smtp/email` twice.
- `netlify.toml` — sets `functions` directory and `publish = "."` (adjust if your publish directory differs).
- `js/enquiry-submit.js` — chooses Apps Script vs Brevo from `provider`.
