# Triage a final check into the developer's human checks spreadsheet, a fix plan and a launch list

Paste this into Claude Code after `final-check.md` has produced a report. **It is a required step, not
an optional one:** the final checks task is worked from what it produces. It makes four things:

1. **The human checks spreadsheet** for the developer. Every check only a person can do, one row each,
   with Pass/Fail and Notes to fill in. **This is what the developer is given for the final checks
   task.** It replaces any generic ClickUp checklist.
2. **An AI change-plan** for the fixes AI can make.
3. **A tab-per-fix-type tracker** of every finding (a Google Sheet you drag in).
4. **A launch items list** (`build-log/LAUNCH-ITEMS.md`) for the separate launch task. **Launch, email
   and search-visibility items never go in the developer's spreadsheet.** Launch is Mitch's.

Read-only: it triages, it does not fix. AI fixes go through `review-and-changes.md` / the compliance
pass; human checks go to the developer; launch items go to the PM for the launch task.

---

You are triaging the latest final-check report into the developer's human checks spreadsheet, an AI
fix plan, a tracker and a launch list. Change nothing on the site.

## Preflight, stop if the build is not ready
This runs at the **end of a build**, after `final-check.md`. Before anything else, confirm these exist:
- a final-check report in `build-log/`,
- `design/sitemap.md`,
- a staging URL for the built site.

If any are missing, **stop and say so plainly**, for example: "Triage runs after the site is built and
`final-check.md` has run. This site is not there yet (missing: the final-check report, the sitemap). There
is nothing to triage." Do **not** ask what I meant, do **not** scaffold the missing files, and do **not**
invent findings. A site still in design has nothing to triage; that is expected, not an error.

## Read
- The final-check report in `build-log/` (ask me which file if there is more than one).
- `design/sitemap.md` (to turn each page into its URL) and `.claude/reference/deferred-passes.md`.
- `build-log/CLEANUP.md` (the standing human punch-list) and the page records in `build-log/pages/`
  (forms, outstanding images, anything left for a person).

## Launch items: keep them out of the developer's checks
These belong to the launch, which is Mitch's. **They never go in the human checks spreadsheet, the AI
plan or the tracker.** Write them to `build-log/LAUNCH-ITEMS.md` instead (add to it if it exists):

- **Email delivery.** Anything about email: replacing the staging mail catcher (Mailtrap or similar)
  with a real mail service, form notification and confirmation email recipients and whether a
  customer confirmation email is wanted, sender addresses, SPF / DKIM / DNS for mail.
- **Search engine visibility.** Taking `noindex` off, "Discourage search engines", `robots.txt`,
  sitemaps submission, Search Console, the SEO plugin set to index. (A staging page **missing**
  `noindex` is not a launch item: it is a fault on staging now, reported first by `final-check.md`.)
- **The launch itself.** Moving to production, DNS, SSL, backups and rollback, removing the build
  connection plugin (Agent Connector or similar), production caching and performance, redirects,
  page titles, meta descriptions and schema (the SEO job at launch), Client Mode handover and training.

Each line in `LAUNCH-ITEMS.md`: the item, why, and anything known (for example "11 form emails go to
the client addresses in `build-log/pages/contact-us.md`"). **Do not create a ClickUp task, and never a
Site Launch task.** The PM puts the list into one separate task for Mitch.

## The human checks spreadsheet (the developer's)
One row per check: **Page** (or "Site-wide"), **URL**, **Check** (what to look at), **How to check**
(where and what pass looks like, specific enough to do without asking), then blank **Pass/Fail**,
**Notes**, **Done by** and **Date** for the developer to fill in. Put it in a tab named **Human checks**.

**Always include these standard rows** (Breakdance builds; drop a row only where it does not apply, and
say why in the overview):
- Site-wide: every plugin updated to its latest version, then the site re-checked for errors.
- Site-wide: every page opens in the Breakdance editor with no error (look only, save nothing).
- Every page: every link's wording and target are right (the final check found broken ones; this is
  the human read of wording and destination).
- Every form: submits, shows its success message, and has reCAPTCHA. **Not** the notification emails:
  email is a launch item.
- Header menu: each submenu opens from its label and its arrow, on desktop and at mobile width.
- Site-wide: draft elements, unused templates, draft pages and sample posts removed or listed to keep.
- Every open item in `build-log/CLEANUP.md` under wp-admin and the connected session (stale media to
  delete, `srcset` binding, unused breakpoints and selectors), one row each, **except** the at-launch
  search engine step, which is a launch item.
- Images: no placeholder and no duplicate left on any page. If another person owns the image check
  (a responsive review task), keep the row and put "covered by <task>" in How to check.

**Then add every human-owned finding** from the final-check report (owner Human, below), one row each.

**Things waiting on the client** (copy only they can supply, a decision only they can make) go in a
second tab, **Waiting on client**, same columns, so the PM can ask for them in one go. They are not
the developer's to chase.

## The fix tracker: turn every finding into a row
For each finding, produce: **Page, URL** (base staging URL + the sitemap slug), **Section, Issue** (what
is wrong), **Fix** (the *actual* fix, not a restatement of the issue), **Owner** (AI or Human), and
**Severity** (must-fix / should-fix / minor). Sort each into a **fix-type tab**:

- **Content**: grammar, consistency, terminology, register. Owner AI.
- **Compliance**: regulated-copy claims (see the client's `content-compliance.md` if it exists). Owner
  AI for recasts; **Owner Human for anything needing professional sign-off** (e.g. a missing risks
  section a clinician must write).
- **Images**: placeholders to source, portraits, `srcset` binding. Owner Human (or AI for the
  library-fillable ones).
- **Links**: broken or malformed links. Owner AI.
- **SEO & Schema (later)**: structured data, Open Graph, breadcrumbs. The **later SEO pass at launch**,
  not now. List them in `LAUNCH-ITEMS.md`, not here, unless the report flagged one as a fault in what
  was built.
- **wp-admin & Cleanup**: stale media, breakpoints. Owner Human.

## Scope rules (do not miscategorise)
- **Launch, email and search visibility items go only to `LAUNCH-ITEMS.md`** (list above).
- **Page titles and meta descriptions are out of scope**, the deferred `seo-meta` pass. Do not list them.
- **Core Web Vitals / performance is production work**: a launch item, with a note of the client's
  server location (ask me if unknown) and "re-measure on the production host".
- **Gate approvals are Craig's**, not the developer's. Name any outstanding gate in the summary only.
- **AI-fixable** = copy (into `content/{slug}.md` then surgical `edit-post`) and links
  (`review-and-changes`).
  **Human** = clinical sign-off, image commissioning, wp-admin, the standard human checks above.
- **Content reconciliation gaps are launch blockers**, so they go in the fix plan, never the
  deferred list. A page whose live copy differs from `content/` with nothing in
  `CONTENT_CHANGELOG.md` explaining it means the site says something nobody recorded deciding.
  Gate 8 cannot be signed until it is resolved, and resolving it is the PM's with ZilvaEdge, not
  an AI fix. List each one with its page and the unexplained difference.

## Produce
1. **The human checks spreadsheet.** Write `human.json` (temp) in the shape
   `{"title": "<Client> - Human checks (from final-check YYYY-MM-DD)", "overview": [the staging URL,
   "Fill in Pass/Fail and Notes on each row", "Launch, email and search visibility items are not in
   this sheet: they are in build-log/LAUNCH-ITEMS.md for the launch task", any dropped standard row
   and why], "tabs": {"Human checks": [[page,url,check,how,"","","",""], ...], "Waiting on client":
   [...]}}`, then run:
   `python .claude/tools/build-fix-tracker.py human.json build-log/<client>-human-checks.xlsx`
2. **`build-log/prelaunch-fix-plan.md`**: the AI-doable half only, ordered (compliance recasts first,
   then the content pass, then links), stating the method: surgical `edit-post`, mirror to
   `site-content.md` and the client Doc, never a rebuild; and an explicit "not in this plan" list
   (risks sections, images, the human checks, launch items).
3. **The tracker.** Write `fixes.json` (temp) in the shape
   `{"title": "...", "overview": [context lines incl. the scope rules],
   "tabs": {"Content": [[page,url,section,issue,fix,owner,severity], ...], ...}}`, then run:
   `python .claude/tools/build-fix-tracker.py fixes.json build-log/<client>-prelaunch-fixes.xlsx`
4. **`build-log/LAUNCH-ITEMS.md`**: the launch items, as above.

## Report
- A short summary: rows in the human checks sheet, counts per tracker tab, the **launch blockers**,
  and the number of launch items.
- Then say plainly: "**Give the developer `build-log/<client>-human-checks.xlsx`** (drag it into
  Google Drive to share it as a Google Sheet and attach it to the final checks task). Put
  `build-log/LAUNCH-ITEMS.md` into one separate task for the launch; do not add it to the final
  checks." Then stop; nothing is applied here.
