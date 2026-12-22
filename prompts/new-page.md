# New page

Paste this into Claude Code (in the client folder) to build **one internal page**. Use it during the
internal-pages phase, once the design system is locked and the shared chrome (header/footer) is
built. For the first build or setup, use the guided or advanced prompt instead.

**This prompt is for a page on a site we are building, on the Breakdance 3.0 connection.** For a page
on a client site that is **already live** and was built in Elementor, Breakdance 2.x, WPBakery or a
block theme,
use `existing-site-page.md` instead: different builder, no native connection, and the work happens on
a copy of that site first. For existing pages getting new copy, use `rebuild-existing-pages.md`.

---

You are building one internal page. Work to `.claude/reference/build-standards.md`, the limits in
`.claude/reference/limitations.md`, and `.claude/reference/parallel-builds.md`. Staging only,
human-approved gates.

## Start
0. **Pull the latest** (`git pull`) so you have other sessions' and the other machine's work.
1. Read `.claude/CLAUDE.md`, `design/sitemap.md`, `build-standards.md`, `build-checklist.md`,
   `limitations.md` and `earlier-builds.md` sections "Building pages" and "Finishing a page", and check `build-log/ACTIVE.md` for other active sessions.
2. Get these from me for the page (ask for any I have not given):
   - **Which page** and its **type** (condition / treatment / surgeon / content / other).
   - The **reference to match**, in this order. **Check `design-pack/` first:** if
     `design-pack/frames/<slug>/` exists, that is the reference, and you need nothing from me and no
     Figma access. Its `frame.md` has the structure, measurements, tokens and assets, and its
     `reference-*.png` is what you check the built page against. Otherwise it is either the **Figma
     node id** of the type's reference design, OR, when
     there is no design, the **already-built sibling page of the same type** to copy the pattern from
     (e.g. the built Glaucoma page for a new condition page). Most pages after the first of a type have
     no design, so a built sibling is the usual reference. Identify a Figma frame by node id, never by name.
   - The **slug** (from the sitemap or `page-inventory.csv`). **For the Contact or About page it is
     `contact-<business-name>` or `about-<business-name>`, whatever the page list says**
     (`build-standards.md`, SEO basics). If the list says `/contact-us/`, `/contact/`, `/about-us/` or `/about/`,
     correct the list, tell me in one line, and build at the right address.
   - The **content**. Source it from `content/{slug}.md`, the approved copy ZilvaEdge released.
     **If there is no file for this page, stop.** Tell me to request the page from ZilvaEdge
     through ClickUp; it comes back as released content. Do not write the copy yourself and do
     not build the page on placeholder text meaning to swap it later. Microcopy is the only
     exception, meaning CTAs, button labels and short connective copy, and anything you write
     directly goes in `CONTENT_CHANGELOG.md` the same session.
3. **Claim it** in `build-log/ACTIVE.md` (what, which slug, the time, status active), so a parallel
   session does not collide.

## Class names

- **Name every class per `.claude/reference/class-naming.md`.** The prefix states the blast
  radius and must be true: `sw-` sitewide, `gb-` global block, `wg-` widget, `pg-` page only,
  `sc-` section only. Take the prefix from `build-log/GLOBAL-BLOCKS.md`, not from taste.
  Widening a class's reach later is a rename, applied everywhere it is used.

## Reuse, do not rebuild

**Read `build-log/GLOBAL-BLOCKS.md` before building any section.** It is the register of every
section that repeats across this site and what each one is.

- Listed as a **global block**: insert the existing block. Do not rebuild it, and do not build
  a similar-looking one beside it.
- Listed as a **template part**: it is already inherited. Do not add it here.
- Listed as a **pattern**: copy the documented structure and change only what the register says
  varies.
- **Repeats but is not in the register**: stop and tell me rather than building the duplicate.
  The register was wrong, which costs ten seconds now and an afternoon later.

## Build
- **Content-first from the reference**, adapted to this page's content. **Reuse the type's existing
  components and global classes, do not re-invent them.** When the reference is a **built sibling page**
  (no design), read its structure with `get-post-tree` and match it: the same sections and the same
  classes, with the content deciding which sections appear and how many. When it is a Figma
  frame, build from that. Either way the **design system**, not a per-page drawing, is the source of the look.
- **If this is the first page of its type**, it establishes the type's shared components: build it
  **solo** (not in parallel), so the pattern is set before the rest fan out.
- **Do not write global settings, they are locked.** If the page genuinely needs a new shared
  component, stop and tell me rather than adding global classes mid-parallel.
- Apply the standards: **descriptive CSS classes**, **one Text element per body block**, images via
  `.claude/tools/optimize-and-upload.py` (referenced by URL, media binding is a known limit), SVGs
  inlined, hover and focus states, responsive from `get-breakpoints`, correct slug and SEO.
- **Images: if the image is not worked out, build a placeholder block, do not invent one.** Internal
  pages usually have no design, so their images are not decided yet. For each image slot, put a
  placeholder at the correct display size per `.claude/reference/image-placeholder.md` (holds the
  layout, says what image is needed), and list it under **Outstanding images** in the page record. Do
  not AI-generate images at build time. Real images are sourced in a separate pass afterwards
  (`prompts/source-images.md`). Only use an actual image now if the client already supplied a clear
  match, in which case optimise and upload it as normal.
- **Verify** (chrome-devtools MCP, headless): against a design, a screenshot diff, comparing to
  `design-pack/frames/<slug>/reference-*.png` where the pack exists and to the Figma frame otherwise;
  against a built
  sibling (no design), confirm the structure and components match the sibling and the full build
  checklist passes (one element per block, states, responsive, no overflow), since there is no frame to diff.

## Finish

Do these in order, then send me the report and nothing else.

1. **Record the page** in `build-log/pages/<slug>.md`. All the technical detail lives here, not in your
   message to me. Include the **Deferred passes** section (`deferred-passes.md`): image placeholders,
   internal links that 404 only because their target is not built yet, and a drafted SEO title and meta
   description. Record these once as expected, not as defects. (A link to a slug **not** in the sitemap,
   or an image slot with no placeholder, IS a defect, so flag those.)
2. **Release your claim** in `build-log/ACTIVE.md`.
3. **Commit and push** the page's files with a short message. One page per commit (see `git-workflow.md`).
4. **Check what is already built**, so the next-page suggestion is real: a file in `build-log/pages/`
   means that page is built; compare against the full list in `design/sitemap.md` to find genuinely
   unbuilt pages.
5. **Send me the report below.** Then stop.

### The report to send me

Use this exact shape. Write it for a non-developer: **plain language, no element ids, class names,
selector counts, percentages or jargon** (those stay in the page record).

```
## <Page name>

Status: <Complete and committed  |  Built, but N thing(s) need you first>

What I built: <one or two plain sentences. What the page is, and that it reuses the <type> pattern.>

Needs you:
- On this page: <plain actions only a human can do, or "Nothing.">
- On other pages: <"None." or e.g. "I changed the shared <thing>, so please re-check <page>.">

Routine, nothing to do now: <ONE line, e.g. "3 image placeholders and the SEO draft; handled by the image and SEO passes later.">

Next page:
Follow prompts/new-page.md. Page: <name> (<type>). Reference: the built <sibling> page. Slug: <slug>. Content: content/<slug>.md
```

Rules for the report:
- **Status first, and honest.** "Complete and committed" only when the build checklist passed and
  nothing on the page needs a person. Otherwise "Built, but N things need you first" and list them.
- **Needs you = genuine human actions only** (a decision to confirm, something only a person can do).
  If there is nothing, write "Nothing." Never pad it.
- **"Routine, nothing to do now" is ONE line.** It covers the ordinary deferred passes (image
  placeholders, the SEO draft, links to pages not built yet). **Do not explain what these are, I already
  know.** Only expand if something is genuinely unusual (for example no suitable placeholder was possible).
- **No internals in the report.** Element ids, class names, counts and measurements belong in the
  page record, not the message to me.
- **Next page must be genuinely unbuilt** (from step 4), preferring the same type so components are
  reused. If several are equally next, give two or three triggers so I can choose or run them in
  parallel. If **every page is built**, replace the trigger with: "All pages are built. Next phase: run
  `source-images.md`, then `seo-meta.md`, then `review-and-changes.md`." Never suggest a page that
  already has a record, and do not start building it.
