# Final check (pre-launch QA)

Paste this into Claude Code (in the client folder) for a thorough pre-launch sweep of the built site:
broken links, spelling, grammar, consistency, house style, measured layout checks (image crop loss,
text over graphics, buttons breaking their container), and accessibility sanity (headings,
landmarks, alt, canonical, image weight), across every page. It does **not** check page titles, meta
descriptions, schema / structured data, or cache / performance, which are all done **after** the build
and are never launch blockers. **Read-only** — it reports, it does not fix. Copy fixes go onto the site
and into `content/{slug}.md`; build fixes go through `review-and-changes.md`. Run it when the pages are
built and before launch, **then always run `triage-final-check.md`**: it turns this report into the
developer's human checks spreadsheet and keeps launch, email and search visibility items out of it.

---

You are doing the pre-launch final check on the built **staging** site. **Read-only, change nothing.**

## Read and set up
- `design/sitemap.md` (all pages and slugs), `content/` (the approved copy, one file per page),
  `CONTENT_CHANGELOG.md` (every copy change made during the build), and the `STAGING_URL`.
  `content/_facts.md` is optional: where it exists it holds the facts that must match everywhere.
  Where it does not, check cross-page consistency against the approved copy and say the facts file
  was not supplied, rather than reporting nothing to check.
- `.claude/reference/deferred-passes.md`, so you separate expected-deferred work from real problems.
- Crawl every built page with the chrome-devtools MCP (headless). **Extract prose from the rendered
  `innerText`, not `textContent`** — `textContent` glues a label to its body across block boundaries
  (`display:block`) and includes hidden responsive labels (`display:none`), which produces false
  run-together findings like "Referral-Based CareA current referral...". Verify any run-together or
  doubled-word hit against the rendered DOM before reporting it.

## First, the staging noindex check
Read the raw source of the home page and two other pages. Each must carry a robots `noindex` tag
(standard: WPCode Lite's Header & Footer Header box, menu "Code Snippets",
`<meta name="robots" content="noindex, nofollow">`). If any page lacks it, report it as the first
**must-fix before launch** item: staging is open to Google right now. Do not fix it yourself and do
not report a `noindex` as a fault: taking it off is a launch step a person does on the live site.

## Second, the Contact and About addresses
The Contact page must be at `/contact-<business-name>/` and the About page at
`/about-<business-name>/` (`build-standards.md`, SEO basics). Open both, then search the rendered
source of every page, header, footer and mobile menu included, for links to `/contact-us/`,
`/contact/`, `/about-us/` or `/about/`. A page at one of those addresses, or any link to one, is
**must-fix before launch**, even where the sitemap, page list or an earlier review allows it. Do not
report it as a question for Craig. List every page and link that has to change. Then open the
client's current live site: if its Contact or About page has a different address, add the 301
redirect (old address to new) to the report for the launch list. **Skip this section on an existing
live site we did not build**, where addresses are never renamed.

## Check, and report findings grouped by these headings

1. **Broken links.** Every internal and external link on every page. An internal link that 404s to a
   **real-but-unbuilt** sitemap slug is expected-deferred, report it separately, not as broken. A link
   to a slug **not** in the sitemap, a typo'd URL, or a dead external link IS broken. List each: page,
   link text, target, verdict.
2. **Spelling.** British and Australian English. Flag misspellings and US spellings (color, center,
   and -ize where -ise is house style). Give the page and the word.
3. **Grammar.** Obvious errors, sentence fragments, doubled words, wrong homophones. Page and sentence.
4. **Consistency.** The site facts must be identical everywhere: opening hours (per `site-facts.md`),
   phone, address, business name. Also terminology (one name per thing), button labels, heading
   capitalisation, and date formats. Flag every mismatch with both variants and where each appears.
5. **House style.** No em dashes, en dashes, double hyphens or emojis in visible copy.
6. **Rendered-layout checks. Measure these, do not review them by eye.** Three classes of defect
   that a visual review reliably misses, and that a "does the page scroll sideways" check does not
   cover. Run each at every breakpoint the site registers.

   - **Image crop loss.** For every image, read the rendered box and the file's natural dimensions
     and compute how much of the picture `object-fit: cover` is discarding:
     `lost = 1 - min(box_ratio, img_ratio) / max(box_ratio, img_ratio)`. Report a table of page,
     image, box, ratio, per cent lost, and the `object-position` in force. **Anything above 0% is a
     finding**; above ~15% it is must-fix. A default `object-position: 50% 50%` on a mismatched box
     means nothing chose what to keep, so the framing is an accident. On Skills Beyond the two an
     operator noticed by eye were the 25% and 23% cases; the 37% and 35% cases were worse and only
     measuring found them.
   - **Text or content sitting on a graphic.** Measure element boxes against each other, not against
     the viewport. Exclude any deliberate overlay by name (chips designed to sit on a map, a caption
     over a hero) and measure the real clearance before calling an overlap a defect.
   - **Buttons and labels breaking their container.** A button that fits the page but spills out of
     its card, footer column or grid track still reads as broken, and a zero-minimum grid track
     (`minmax(0, <fr>)`) will squeeze one until it does.

   Also confirm **every menu, slider, tab set, accordion and form is Breakdance's dedicated element**
   (Menu Builder for the header menu, the site's form tool for forms), read from the element tree with
   `get-post-tree`, not a lookalike built from Divs and Text Links. Click each submenu's label, not only
   its arrow, on desktop and at mobile width: it must open from either. A lookalike is must-fix.

   Also confirm **every external link opens in a new tab** (`target="_blank"` plus
   `rel="noopener noreferrer"`) and no internal link does, reading the rendered `<a>` tags so links
   inside FAQ answers and other rich-text fields are covered.

7. **Accessibility sanity** (light pass). Check only the signals that are ready by build time: one H1
   per page, sensible heading order, semantic landmarks, alt text on content images, `lang` set, a
   canonical per page, and images sized and optimised (flag an obviously oversized image).

   **A missing `main` landmark is fixed with a page template, and that fix has its own check.** The
   template wraps the page in a container tagged `main` around a Template Content Area, never Post
   Content, and a person then opens one page under it in the builder (`build-standards.md`). Post
   Content renders every page perfectly and locks them all out of the builder.

   **Judge a focus ring by tabbing to the control, never by a script.** A programmatic `.focus()`
   reports `outline: 0px` even when the rule is applying, because the headless window has no true
   focus, and `:focus-visible` still matches, so the reading looks trustworthy. Press Tab and read
   it, or screenshot it. Check the ring's colour against what is behind it, not just that a ring
   exists. If the rule is in `selectors.css` with the right values and nothing competes with it,
   suspect the measurement before reporting a defect.

   **Done after the build, never a launch blocker. Do NOT check these, do NOT attempt them, and do NOT
   flag their absence:**
   - **Page titles and meta descriptions** (the deferred `seo-meta.md` pass).
   - **Schema / structured data** of any kind: JSON-LD, breadcrumbs, MedicalClinic / Physician /
     FAQPage / Article, og:image. This is the later SEO pass and is often a wp-admin / plugin job.
     **Do not try to add or inject it**, and do not report that it is missing.
   - **Cache, Core Web Vitals and performance tuning.** Production work, set up after launch.

   If you notice any of the above missing, that is expected, say nothing and move on. When these passes
   are actually scheduled, the separate agents handle them: full WCAG (Gate 5) `accessibility-auditor`,
   technical SEO `seo-optimizer`, performance (Gate 6) `performance-tuner`.

8. **Content reconciliation.** A launch-gate item, not a nicety. Compare what the site actually says
   against `content/` and `CONTENT_CHANGELOG.md`, and report:
   - **A difference between the live site and the Google Doc is EXPECTED during a build and is not a
     finding. Do not report it.** The site owns page copy while the build is live, so the Doc is meant
     to be behind; the PM brings it back into line at launch. The same goes for copy that has moved on
     from the approved file in `content/` where the changelog explains it.
   - **The one thing to report: live copy with no entry in `CONTENT_CHANGELOG.md` explaining it.** It
     means the site says something nobody recorded deciding, and the client's Google Doc is about to
     be refreshed to the wrong thing. Report it, do not fix it, and do not guess at the reason.
   - Whether `content/_live/` exists and is current. **Run `prompts/export-content.md` first if it
     is missing or stale**, because that is what makes this check verified rather than
     self-reported. If it cannot be run, say so plainly and state that this check ran on the repo
     alone. Breakdance keeps live copy in the database, so without the export there is no proof.

   **Report, do not fix.** An unexplained difference is the PM's to resolve with ZilvaEdge, and
   guessing at the reason is how a wrong explanation ends up in the record.

## Report
- Grouped by the eight headings. For each finding: page, what is wrong, the fix. Mark severity:
  **must-fix before launch**, **should-fix**, or **minor**.
- Keep **expected-deferred** items (links to pages not built yet) in their own short list, so the
  scheduled passes are not counted as failures. **Page titles, meta descriptions, schema / structured
  data, and cache / performance are all out of scope** (done after the build), so do not flag them and
  do not attempt them. The accessibility signals above ARE in scope.
- End with a plain verdict: **is the site launch-ready**, and the short list of must-fix items.
- **Change nothing.** Copy fixes go onto the site and into `content/{slug}.md` (the Gate 7 content
  rule); build fixes go through `review-and-changes.md`. Reconciliation gaps go to the PM, who
  runs ZilvaEdge's content reconciliation before Gate 8.
