window.NEXPERTS_ENQUIRY_CONFIG = {
  /** "brevo" for Netlify + Brevo on real deploys; overridden to apps_script on local hosts. */
  provider: "brevo",

  /** US EduTech Apps Script — set after creating a dedicated sheet. Do not use Academy. */
  webAppUrl: "",

  /** Same value as BREVO_ENQUIRY_SECRET on the EduTech host. Leave empty until configured. */
  secret: "",

  /** General enquiries — must match BREVO_INTERNAL_TO on the EduTech host. */
  teamInbox: "info@nexpertsedutech.com",
};
