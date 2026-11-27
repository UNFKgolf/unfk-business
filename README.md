# business.unfk.golf (UNFK Business)

Static site, no JavaScript, no tracking. Orange #FF7800, black #111111, warm white #F8F6F1;
Anton / Roboto / Lora, self-hosted.

Pages
- /               UNFK Business home page (Cameron's copy, word for word)
- /call/          Private consulting sales page, US$1,000 (Cameron's copy, word for word)
- /call/welcome/  After payment: the questionnaire + when suits for the call (not indexed, not linked)
- /call/thanks/   Where the questionnaire lands after sending (not indexed)

Set the checkout's "after purchase" redirect to https://business.unfk.golf/call/welcome/

The book prints business.unfk.golf and business.unfk.golf/call, so both must be live before it ships.

Before launch, replace these placeholders:
- CALL-CHECKOUT-URL-NEEDED in call/index.html: the US$1,000 checkout link.
- WEB3FORMS-KEY-NEEDED in call/welcome/index.html: the Web3Forms access key (same service as the unfk.golf contact form).
  Submissions email whoever owns that key.
- LETTER-SIGNUP-NEEDED in index.html: the UNFK Business Letter signup link/form.

Deploy (same as unfk.golf):
1. GitHub: new private repo UNFKgolf/unfk-business, upload everything in this folder (index.html at the top level).
2. Cloudflare: Workers & Pages > Create > Pages > Connect to Git > unfk-business. Framework None, build command blank, output dir blank.
3. Custom domains: add business.unfk.golf. unfk.golf is already in Cloudflare, so DNS is set automatically.

_source/ holds the copy and the script/template that build the pages.
