window.NEXPERTS_ENQUIRY_CONFIG = {
  /** "brevo" for Netlify + Brevo on real deploys; overridden to apps_script on local hosts. */
  provider: "brevo",

  /** Shared Academy sheet — EduTech leads are tagged in the payload. */
  webAppUrl: "https://script.google.com/macros/s/AKfycbyNSKTV_CkeClhp0_dNkDRmWZR67iAvzvZe4e_uSjNV1djhswzm1W6SE1_D1Ky2d47ULQ/exec",

  /** Same value as BREVO_ENQUIRY_SECRET on the EduTech host. */
  secret: "JsdQGNFXr0iEiVr1HfKo8fQ-Wi3Plcn8oN8gOgeA_EM",

  /** Same inbox as Academy (BREVO_INTERNAL_TO). */
  teamInbox: "enquiry@nexpertsacademy.com",
};
