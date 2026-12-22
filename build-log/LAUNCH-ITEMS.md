# Launch items

Everything the launch needs that is **not** part of the developer's final checks: email delivery,
search engine visibility and the launch itself. The launch is Mitch's. `prompts/triage-final-check.md`
fills this list; the PM puts it into **one separate task** for the launch. These items never go in the
developer's human checks spreadsheet, and no agent creates a Site Launch task.

Add a line the moment one is found, with why and anything known. Tick and date each as it is done.

## Email delivery
- [ ] **Replace the staging mail catcher** (Mailtrap or similar, in the SMTP plugin) with a real mail
  service, or no form enquiry reaches the client.
- [ ] **Form notification recipients** set to the client's addresses, and a decision on whether a
  customer confirmation email is wanted.

## Search engine visibility (on the live site only, never on staging)
- [ ] **Take `noindex` off**: remove only the noindex line from WPCode Lite's Header & Footer Header
  box (menu "Code Snippets"), leaving any tracking code, untick "Discourage search engines" if it was
  ticked, then check the live home page source no longer shows `noindex` and `robots.txt` does not
  block the site.
- [ ] **SEO at launch**: page titles, meta descriptions, site title template and description, schema,
  redirects.

- [ ] **301 redirects from the old Contact and About addresses** on the client's current site to
  `/contact-<business-name>/` and `/about-<business-name>/`. Fill in the old and new addresses.

## The launch
- [ ] **Remove the build connection plugin** (Agent Connector or similar) from the live site.
- [ ] Backup, rollback plan, production move, DNS and SSL.
- [ ] Production caching and performance, re-measured on the production host.
- [ ] Client Mode handover and training.
