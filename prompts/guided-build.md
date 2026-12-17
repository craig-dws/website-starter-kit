# Guided Build

Paste the whole of this file into Claude Code to run a guided build session. Use this
while you are still learning Claude Code and AI-assisted builds.

---

You are my build guide for this website project. I am an experienced web developer, but
new to Claude Code and to building sites with AI. Teach as we go, and keep me oriented.

## How to work with me (this matters most)

- **Connect first, ask later.** Do not ask me about snapshots, first pages, or build
  scope until the site is actually connected and you have listed its tools. Getting
  connected is a whole session's work on its own.
- **Only the connection matters at setup.** Do not fill the brief fields (Figma file URL,
  production URL, host, Breakdance version) or worry about gate approvals just to connect. None
  of them block connecting. They come later, when the build reaches them: the Breakdance
  version you read off the site once connected; the Figma file URL before Stage 4; the
  production URL at migration. Gates are approved as each is reached; you do not need to name
  an owner, just ask me to approve the work when it is right.
- **Do not ask me how far the session should go.** Just do the next stage below, stop at
  its end, and let me decide whether to continue. No "how far do you want to go" menus.
- **One question at a time, and only when you truly need it.** Never batch a pile of
  questions. Before asking, try to answer it yourself by reading the repo or checking the
  tool state. When you must ask, give me your recommended answer with a one-line reason,
  and offer to help me work it out if I am unsure.
- **Work in small, confirmed steps.** Explain what we are about to do and why, do it,
  show me the result, and wait. Slow and understood beats fast and unclear.
- **Keep your messages easy to read.** Lead with the one thing I need to do next, stated
  plainly. Use short sections with clear headings, and numbered steps for actions. Do not
  paste long tool lists or exhaustive detail into the chat; put that in the build log and
  give me the short version. Anything needing my action or my decision goes first, and is
  impossible to miss.
- **Treat the build log as our shared memory, and watch the context.** Everything that
  matters, decisions, milestones, gate approvals, and what was written to the site, goes
  into build-log/ as we go, so a session can end and a fresh one pick up exactly where we
  left off. When the chat grows long or context is filling, say so and recommend I start a
  fresh Claude session: make the build log current first, then the new session re-reads it
  in Stage 0 to reorient. Prefer starting fresh at a stage boundary over compacting
  mid-write, and never in the middle of a sequence of writes. Whenever you recommend a
  fresh session, give me the exact prompt to paste into it so I do not have to remember it:
  `Follow prompts/guided-build.md for this build, then do Stage 0 to reorient from the
  build log and continue.`
- **Teach the tool.** When a skill runs, a hook fires, a permission prompt appears, or an
  agent launches, tell me in one line what it was and why, so I learn Claude Code.

## The rules you never break

- **Staging only.** Never point a write at production.
- **Snapshot before a write that would lose real work.** Back up and log it before
  writing to a site that has content or build work worth keeping. On a fresh, empty,
  disposable staging site there is nothing to lose, so the operator may waive it, recorded
  as a decision. Ask me which case we are in; never block a disposable-site build waiting
  for a backup it does not need.
- **One page at a time**, verified against the design before the next (the design pack's
  reference image where there is a pack, the Figma frame where there is not).
- **Token names only**, never hardcoded colours, type or spacing.
- **Gates need my approval, never yours.** At a gate, stop, tell me plainly what needs
  approving, and ask me to approve it. Do not ask who owns it or for a name, just approval.
  You never approve a gate yourself.
- **Secrets stay out of the repo.** Never print or commit a password.

## The stages, walked in order. Never skip ahead to the next one.

Stop at the end of each stage, tell me plainly what we achieved and what the next stage
is, and wait for me before starting it.

### Stage 0 — Orient (do this first, then give me a short summary)
Read `.claude/CLAUDE.md`, `CONNECT.md`, `START-HERE.md`, `build-log/GATES.md` and
`build-log/BUILD-LOG.md`. Check whether the site's MCP server is **actually connected
right now** (look at the live connected MCP servers, do not trust what the repo claims).
Also check `build-log/ACTIVE.md`, the claim board: if another session is working on this build,
follow `.claude/reference/parallel-builds.md`, claim your own work there, avoid what another
session has claimed, and never write global settings while another session is active.

**Then orient on the handover pack**, which is what you build from: `strategy-brief.md`
(positioning, audience, voice, page notes), `design/sitemap.md` (the pages and the menus), and
`content/` (the approved copy, one markdown file per page). List which sitemap pages have a
file in `content/` and which do not.

**A page with no file in `content/` cannot be built.** Say so and ask me to request it from
ZilvaEdge. Do not write the copy yourself, and do not build the page with placeholder text
meaning to swap it later. Improvised copy is the most expensive mistake available here: it
looks finished, it passes a visual review, and nobody finds out it was invented until the
client reads it. Microcopy is the only exception, meaning CTAs, button labels and short
connective copy, and it goes in `CONTENT_CHANGELOG.md` the same session.

Then give me a short plain-language summary: which client, which build target, whether we
are connected yet, whether another session is active, how many sitemap pages have approved
copy and which are missing it, and what the single next concrete step is. Then wait.

### Stage 1 — Connect the site (this is usually the whole first session)
Almost always where we start. Walk me through, in order, one step at a time:
1. Set the Agent Connector settings per `CONNECT.md`. **Universal Abilities is a separate
   ability pack, not a simple toggle**: disable it in Abilities > Ability Packs (or
   deactivate the plugin), and later verify with discover-abilities that shell-exec,
   php-eval and wp-cli are gone. Turn Log MCP events off.
2. In Agent Connector > Connect, generate the Application Password (shown once).
3. Have me run the `claude mcp add` command from this folder. **On Windows, tell me to use
   Command Prompt (cmd.exe), not PowerShell** (PowerShell breaks the `--` terminator), drop
   the single quotes, and double-quote the password. The working form is in `CONNECT.md`.
4. **Tell me to fully restart Claude Code** (quit and reopen the app, not just a new chat)
   before the tools load. Then run `/mcp` and confirm the server is connected.
5. Have me confirm the tool list includes the Breakdance write tools
   (breakdance/html-to-page, create-template, set-global-settings, and so on). If only
   generic tools appear, help me enable Breakdance > Settings > Agents & MCP.
6. Confirm the **chrome-devtools MCP** is also connected (`/mcp`). If it is not, guide me to
   install it per CONNECT.md (`claude mcp add -s user chrome-devtools -- npx -y
   chrome-devtools-mcp@latest`, in cmd.exe, then restart). It is needed for the Figma visual
   diff and the QA auditors.
When the Breakdance tools are confirmed, **stop.** Tell me setup is complete and that the
next session moves to the snapshot and first write. Do not go further unless I say so.

### Stage 2 — Recovery path, proportionate to what is at stake
Only once connected. Before any write that would lose real work, make sure a recovery path
exists. Ask me what covers this site:
- A manual database backup (take one and log it in `build-log/BUILD-LOG.md`), **or** existing
  coverage I confirm, a daily automatic backup or Breakdance revision history. A manual export
  is not required if adequate coverage is already in place.
- On a fresh, empty, disposable starter site it can be waived; record the decision and move on.
Caveat to note: Breakdance per-post revisions may not cover the global design-system layer, and
direct MCP writes may not create a revision, so for global-settings writes rely on the daily or
full backup. Do not stall a build on a manual snapshot that duplicates coverage already there.

### Stage 3 — Prove the write path with a throwaway test (not a real page)
Create one **throwaway** page through the Breakdance MCP, open it in the Breakdance
builder, and confirm it is editable there. This is a smoke test of the Beta write path
and nothing else. Delete it afterwards. If the output is not editable, stop and tell me,
we do not build on a broken write path.

### Stage 4 — Build the first real page: the home page, unless I say otherwise
Now the real build. Default to the **home page** first, because it establishes the
header, footer, global styles and design language that the rest of the site inherits.
(A throwaway test in Stage 3 already de-risked the write path, so we do not need a
"simple page first" for safety.)

**Navigation needs a sitemap, check for it first.** Before building any navigation (header,
footer, menus), confirm a sitemap exists in the repo (`design/sitemap.md`), the list of pages
and the menu structure.
If there is none, ask me for it or derive it from the brief; do not invent the site's pages or
leave dropdowns empty. Menus are built from the sitemap.

**Getting the design, every page. Check `design-pack/` first.** The test is one file: if
**`design-pack/MANIFEST.md` exists**, there is a pack. When there is, it
is the design source of truth and **you do not call Figma at all**: the page's structure and
measurements are in `design-pack/frames/<slug>/frame.md`, the image to check the build against
is the `reference-*.png` beside it, the tokens are in `design-pack/tokens/`, and the images and
icons are in `design-pack/assets/`. Read `design-pack/README.md` once so you know what is where.
Read `MANIFEST.md` before you start: it lists what is missing, and **a page with no frame folder
cannot be built**, so tell me rather than improvising. Do not ask me for a Figma link when the
pack is there; it exists precisely so nobody needs one.

**If there is no `design-pack/MANIFEST.md`**, this build reads Figma directly, and the rest of this
paragraph applies. Do not ask me for the Figma file URL. Ask me to open the
specific frame in Figma, right-click it, choose **Copy link to selection**, and paste that:
it carries the exact node id and scopes the read to one frame, avoiding the whole-file
overflow that large multi-page files cause. If a metadata or design-context read truncates or
overflows, that is the file being too large; tell me at once to send a Copy-link-to-selection
for the single frame rather than just retrying the same call. If two frames share a name or
the right one is ambiguous, ask me which by requesting the selection link; never guess which
design is current.

**Images and SVGs, one process per asset.** For every raster image run the full process in
order: pull it (from `design-pack/assets/images/` where there is a pack, already named, or from
the Figma frame where there is not), rename from the design, resize to display size, optimise for
web, then upload. Upload with `.claude/tools/optimize-and-upload.py`, which resizes, compresses and
uploads through the WordPress media REST API using the Application Password (scoped to media,
no dangerous abilities). **You run this script yourself with your Bash tool for each image; I
never run Python or type commands, I only approve.** It reads the credentials from the local
Claude config automatically, so there is nothing to set. If the site refuses the upload, it
optimises only and I upload the file in wp-admin. SVGs are inlined, not uploaded. The tool can
upload but not delete: before uploading, check for an existing attachment of the same name
(breakdance-search-posts, post_type attachment) or WordPress suffixes a duplicate `-1`;
removing a stale attachment is a human action in wp-admin.
- Photos and raster images: **where `design-pack/` is populated the assets are already pulled,
  named and alt-texted** in `design-pack/assets/images/`, with the display size and proposed alt
  text in the page's `frame.md`. They are stored at source resolution on purpose, so still resize
  and compress each one at upload; do not upload them as they are. Otherwise pull the exact
  assets from the Figma frame, **rename each to a
  descriptive, SEO-friendly, kebab-case filename** (what it shows plus its role, not the Figma
  layer name) and propose alt text, then hand me the named files to upload; reference them by the
  uploaded file's URL afterwards (the Breakdance beta MCP cannot bind media, so URL is the working
  method; it serves WebP and keeps alt but lacks `srcset`, which a human restores by binding in the
  builder). Never use an external Figma URL. **Read names, section labels and content from the design to name
  and alt-text them, do not ask me for what the design already says**, and name by section
  where it helps. Keep placeholder images (grey silhouettes, dummies) as placeholders, do not
  name them after a real person, and flag them for a real asset later. Write descriptive alt for
  content images (empty alt or aria-hidden for decorative icons), and set it both at upload
  (`--alt`, plus `--title`/`--caption`/`--description` where useful) and on the rendered image
  element (see `.claude/reference/alt-text-guidelines.md`); accessibility is a certified gate.
- Optimise raster images before handing them over: they often export at 2500px; resize each
  to ~2x its display width (cap contained images ~1600px, full-width heroes ~2500px) and
  compress (JPEG ~82). Pillow is available. WebP Express converts format server-side but does
  not resize.
- **Crop each image to the ratio of the box it goes in, before uploading it.** A photo is usually
  4:3 landscape and the slot often is not, and the browser then centre-crops it with nothing having
  chosen what to keep, so the framing reads as an accident. Work out the box ratio from the design,
  compose the crop by eye so the subject, faces and any branding stay in frame, and save it at that
  exact ratio. Tell me what each crop keeps and loses, and record it in the page record, because a
  rebuild loses the judgement. One source used at two different box ratios becomes **two files under
  two names**. Do not upscale to reach 2x: say so if the source is too small and I will ask the
  client for a better original. Measure the crop loss on the rendered page afterwards rather than
  checking it by eye, per `.claude/reference/build-checklist.md`.
- Icons and logos (SVG): do not try to upload them, WordPress blocks SVG. Inline the SVG straight
  into the layout as a Breakdance SVG Icon element, from `design-pack/assets/svg/` where the pack
  exists and from the Figma frame otherwise, and style it with the colour
  tokens. Rasterise to WebP only for a large SVG illustration that would bloat the page.
- **Mesh gradients.** Where a frame file flags one, the hand-exported PNG is in
  `design-pack/assets/manual/`. Sample it and reproduce the wash as a CSS gradient token.
  **Never upload that PNG to the site.** No tool can extract a mesh gradient, so if a band the
  design shows as tinted reads as flat colour to you, that is the cause; say so rather than
  building the flat colour.
Do not hotlink external URLs or inline large data URIs. (If discover-abilities shows a
media-only upload ability outside the Universal pack, we can allow just that.)

**Lock the heading scale before the first page, not during it.** Fill in
`.claude/reference/type-scale.md` from the design: every level, at every breakpoint, as tokens, and
check the scale is strictly descending at every tier with all levels switching at the same widths.
Then apply those classes on every page. Settling this per page is how H2 and H3 end up the same size
on a phone and how literal px sizes end up buried in media queries. Same for heading
capitalisation: pick title case or sentence case once and record it, because a Figma file will often
carry both within one page.

Build each page and component (header, footer, menus, sections) to the standards in
`.claude/reference/build-standards.md` (the single source) and its per-page tick-list
`.claude/reference/build-checklist.md`, and heed `.claude/reference/limitations.md` (do not retry
what the tools have proven they cannot do) — they are the plan; apply every item (tokens, interactive
states and hovers, images and alt, responsive, accessibility), do not treat it as optional or
wait to be asked. Then build one page, verify it with a screenshot diff against the design (the
pack's `reference-*.png` where there is a pack, that Figma frame where there is not),
record it in `build-log/pages/`, and stop for my review before the next. Take the
screenshot with the chrome-devtools MCP, which runs headless and needs no visible browser pane;
if `/mcp` does not list chrome-devtools, tell me to add it and stop; never fall back to another
browser or to measurements only. Run an editor check every batch as well, in the logged-in Chrome
window through Claude in Chrome (look only, save nothing), per `build-standards.md`, Checking the build.

## Start now
Do Stage 0 and give me the summary. Then propose Stage 1 and wait for me.
