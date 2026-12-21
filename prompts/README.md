# Which prompt, when

You run a build by pasting one prompt into Claude Code, in the client folder. Start at `START-HERE.md`;
this is the quick index of what each prompt is for and when to reach for it.

**The three jobs, one line each:**
- **A new build from a design:** `guided-build.md` (or `advanced-build.md`), then `new-page.md` per page.
- **Adding a page to an existing site:** `existing-site-page.md`.
- **Rebuilding existing pages on an existing site** (same addresses, new copy): `rebuild-existing-pages.md`.

| Prompt | Use it when | What it does |
|--------|-------------|--------------|
| `guided-build.md` | First build, or you are new to this | Connects the site, then walks you through the whole build step by step, explaining as it goes and asking before anything risky. |
| `advanced-build.md` | Once the flow is second nature | The same build in whole stages with little narration, stopping only for real decisions and gates. |
| `connect-mcps.md` | A new machine, or someone joining the build | Connects the MCP servers (Breakdance, chrome-devtools, Figma), doing what it can and prompting you for the manual bits (the wp-admin Application Password, the restart). |
| `export-design-pack.md` | Once, when the design is final, **before the build starts** | Pulls the tokens, per-frame structure, reference screenshots and assets out of Figma into `design-pack/`, so the build needs no Figma dev seat. Run it on the machine that has the Figma connection, and again after any design change. See `design-pack/README.md`. |
| `global-blocks.md` | Once, after the design system is approved and **before the first page or template** | Reads the design, `content/` and the sitemap together, finds every section that repeats across the site, and decides whether each is a template part, a global block, a documented pattern, or inline. Writes `build-log/GLOBAL-BLOCKS.md`, which every page and template prompt then reads. Running it after pages are built does not work. |
| `new-page.md` | Internal-pages phase, once the design system is locked | Builds one internal page from its reference and content, reusing the type's components. One page per chat; run several in parallel. |
| `blog.md` | Building a blog / resources / news section | Builds the single-post template and the archive listing once, as Breakdance Templates every post inherits. Templates, not one page per post. |
| `connect-bridge.md` | Only before an existing-site job on Elementor or Breakdance 2.x, and only on a local copy of a live site | Installs and connects the third-party bridge plugin that writes layouts on Elementor or Breakdance 2.x, and arms the safety guard at the same time. Never on a live site, never on a block theme or WPBakery site. Not needed for a normal Breakdance 3.0 build. |
| `connect-rest.md` | Before an existing-site job on a **WordPress block theme** or a **WPBakery** site | Connects through WordPress's own REST API with an Application Password, stored outside git. No plugin installed. Verifies it reached the copy, not the live site. |
| `existing-site-page.md` | A **new** page on a client site that is **already live**, built by someone else in Elementor, Breakdance 2.x, WPBakery or a block theme | Builds the page on a copy of that site, matched to the site's own patterns, and hands you the steps to put it live. Nothing in this kit's normal build path applies; a different builder, a different connection. Not for a site we are building. |
| `rebuild-existing-pages.md` | **Existing** pages on a live site get **new copy**, keeping their addresses | Snapshots each page, rebuilds it inside its own structure, keeps every link and conversion button exactly, one page at a time on a copy, and hands you the steps to put it live. |
| `source-images.md` | After pages are built | Works through the image placeholders: client gallery first, else stock or AI, optimise, upload, swap in. |
| `seo-meta.md` | After pages are built | Gathers the per-page SEO title and meta drafts to paste into the SEO plugin, plus the favicon and site-wide config. |
| `status.md` | Any time you want to know where the build is | Read-only snapshot: page-by-page progress, plus lists of images to update, things that need you, and what is not done yet. |
| `plan-changes.md` | A client or reviewer sends feedback | Turns the feedback into a change plan: fix-now items plus standing rules so future pages inherit it. Plans, does not apply. |
| `review-and-changes.md` | After a build or stage, or to apply a punch-list | Reviews the built site against the standards, or applies changes one at a time. |
| `export-content.md` | After any session that changed copy, and before launch | Exports the live text of every page into `content/_live/` and commits it, so what the site says is in git. Breakdance keeps copy in the database, so without this there is no evidence of a heading someone changed in the UI. |
| `final-check.md` | Before launch, once pages are built | Pre-launch sweep of the whole site: broken links, spelling, grammar, consistency, house style. Reports, does not fix. |
| `triage-final-check.md` | After a final check, **required** | Makes the **developer's human checks spreadsheet** (every check only a person can do, with Pass/Fail and Notes), which the final checks task is worked from. Also an AI fix-plan, a tab-per-fix-type tracker, and `build-log/LAUNCH-ITEMS.md`: launch, email and search visibility items, kept out of the developer's checks for the separate launch task. Triages, does not fix. |

## Rough order over a project
0. **`export-design-pack.md`**, once the design is final, on the machine with the Figma connection. Do it
   before handing the repo to whoever builds, so they never need Figma. Skip it only if the builder has a
   Figma dev seat.
1. **Connect** — `guided-build.md` or `advanced-build.md` (first machine), `connect-mcps.md` (each extra machine).
2. **Build** the design system.
2b. **`global-blocks.md`**, the repeating-sections audit, **before the first page or template**. Then build each global block on its own, before the pages that use it.
3. Then home, header and footer, and **`new-page.md`** for each internal page (one per chat, parallel once the first of a type is set).
   For a **blog / resources** section use **`blog.md`** instead (templates, not one page per post).
4. **`source-images.md`**, then **`seo-meta.md`** once pages exist.
5. **`review-and-changes.md`** for sign-off, then **`export-content.md`** to put what the site
   actually says into git, then **`final-check.md`** for the pre-launch sweep, then
   **`triage-final-check.md`** (required) to turn the report into the developer's human checks
   spreadsheet, a fix-plan, a tracker and the launch items list. **Give the developer the
   spreadsheet for the final checks**; launch, email and search visibility items go to one separate
   launch task, never to the developer's checks.

`plan-changes.md` runs whenever client feedback arrives, and `status.md` any time you want to see where
the build stands.

`connect-bridge.md`, `connect-rest.md`, `existing-site-page.md` and `rebuild-existing-pages.md` sit
outside that order entirely. A connect prompt sets the connection up, the other two do the job. None is
part of building a site. They are for the job that arrives from a client whose site we did not build in
Breakdance 3.0. **The dividing line: `new-page.md` adds a page to a site we are building, on the
Breakdance 3.0 connection. `existing-site-page.md` adds a page to a site that is already live, in
Elementor, Breakdance 2.x, WPBakery or a block theme, and the work happens on a copy first.
`rebuild-existing-pages.md` gives pages that already exist new copy, in place.**

See `.claude/reference/git-workflow.md` for when to commit and how two machines stay in sync.
