# Build checklist

Apply this to **every page and every component** (header, footer, menus, sections). This is
the plan, not a nice-to-have. A page or component is not done until every item is met or
consciously waived with a recorded reason. Work through it, do not wait to be asked.

These items enforce the standards in `build-standards.md` — **that file is the single source**;
change a standard there, this is the per-page tick-list.

## Layout and design
- Matches the design frame (screenshot diff via the chrome-devtools MCP, headless).
- Sections sit in the container/grid from the tokens (no edge-to-edge unless the design says so).
- Responsive at every breakpoint from `get-breakpoints` (no invented `@media` queries).
- **The header is sticky, responsive and short on mobile.** Sticky: fixed to the top on scroll,
  above content (z-index), with content offset so nothing is hidden; on mobile follow the design
  for what stays sticky, commonly the main bar sticks and the utility bar scrolls away. Compact
  on mobile, keep the header **as short as possible**: the **main bar is one row** (logo, an
  icon-only CTA shown only on mobile, and the hamburger), and a **top/utility bar, if used, is
  also one row** trimmed to only what fits (phone and hours, drop the address if needed). Neither
  bar may wrap, so the whole header is at most two single rows on mobile.

## Tokens
- Every colour, type and spacing value references a token (`var(--...)`), never a hardcoded value.
- The rendered CSS shows `var(--...)` references, verified, not baked-in numbers.

## Interactive states (menus, buttons, links, dropdowns)
- Menu items change colour on hover.
- Buttons change background or text colour on hover, per the button's styling.
- Dropdown items have a hover treatment, and an arrow or icon in front where the design shows it.
- Links have a distinct hover **and** a visible keyboard focus state (WCAG 2.2 AA).
- Every state comes from a token, and **link hover is distinct from the brand colour**
  (Breakdance derives it from brand otherwise and it loses its distinction).
- **Reveals and toggles work on touch.** Any hover/focus-driven reveal (dropdowns, expanding panels)
  also keys off `:focus`, because a tap fires neither `:hover` nor `:focus-visible`. Keep the
  `:focus-visible` ring separate for keyboard-only.
- **The focus ring is judged by tabbing to the control, never by a script.** A programmatic
  `.focus()` reports `outline: 0px` even when the rule is applying, because a headless window has no
  true focus. Press Tab and read it, or screenshot it. Check the ring's colour against what is
  actually behind it, not just that a ring exists (see `limitations.md`).

## Links and buttons
- **Every external link carries `target="_blank"` and `rel="noopener noreferrer"`; no internal link
  does.** Check the rendered `<a>` tags, not the element tree, so links inside a rich-text field
  (a FAQ answer) are covered.
- **No button label wraps**, at any breakpoint, and no button breaks out of its card, column or
  grid track. Check each button against its container, not just against the viewport.

## Images
- Optimised before upload (sized to display width, compressed); full-width heroes only at ~2500px.
  **Every image, whatever its source** (client gallery, stock, AI-generated), goes through the pipeline.
- **Every image is cropped to the ratio of its box, and the crop is measured, not eyeballed.** For
  each image on the page, read the rendered box (`getBoundingClientRect`) and the file's natural
  dimensions, and work out the percentage of the picture `object-fit: cover` is throwing away:

  ```
  box_ratio = box_w / box_h ; img_ratio = natural_w / natural_h
  lost = 1 - min(box_ratio, img_ratio) / max(box_ratio, img_ratio)
  ```

  **Anything above 0% needs a decision**, not a shrug: re-crop the source to the box ratio and
  re-upload, or set an explicit `object-position` and say why. Above ~15% it is a defect. A default
  `object-position: 50% 50%` on a mismatched box means nothing chose what to keep. Record each
  composed crop in the page record, because a rebuild loses the judgement.
- **No text sits on top of an image or graphic unintentionally**, at any breakpoint. Checking that
  the page does not scroll sideways does NOT catch this: measure element boxes against each other,
  not just against the viewport. Exclude any deliberate overlay by name rather than changing the
  design, and measure the real clearance before calling an overlap a defect.
- **Images not yet worked out use a placeholder block** at the correct display size (`image-placeholder.md`),
  never an invented image or a collapsed slot; each placeholder logged under **Outstanding images** in
  the page record. Sourcing the real image is a post-build pass (`prompts/source-images.md`).
- Descriptive alt on content images, empty alt on decorative; alt verified in the rendered HTML
  (`html-to-page` silently drops alt on URL-sourced images). See `alt-text-guidelines.md`.
- **Alt re-verified after any section rebuild** — re-running `html-to-page` renumbers element ids and
  re-drops alt, so the `edit-post` repair must be re-applied to the new ids (see `limitations.md`).
- SVGs inlined as SVG Icon elements, not uploaded. **Inlined SVGs set fill and stroke explicitly in
  CSS** (Breakdance forces `currentColor` on both and overrides the SVG's own `fill="none"`, so
  stroke-drawn icons otherwise render as solid blobs); an icon inside a button inherits `currentColor`.
- **Images reference the uploaded file** (WebP served, alt set). On the Breakdance beta the MCP
  cannot bind media, so images are URL-referenced; a human binds them in the builder for `srcset` as
  a batch pass. Never an external (Figma) URL.

## Page address
- **The Contact page is `/contact-<business-name>/`** and the About page `/about-<business-name>/`,
  never `/contact-us/`, `/contact/`, `/about-us/` or `/about/` (`build-standards.md`, SEO basics). If
  the page list says otherwise, correct the page list before building. Menus, buttons and links use
  the same address.

## Accessibility
- Heading order is sane; colour contrast meets WCAG 2.2 AA.
- Focus states are visible; images carry the correct alt.

## Editability (a human logs in and edits this)
- **Descriptive, consistent CSS class names** (element names cannot be set over MCP, see
  limitations.md; classes plus Breakdance's content preview carry navigability). Human element names
  are an optional structural-only manual pass.
- **Every class the build wrote carries its scope prefix** per `class-naming.md`: `sw-`, `gb-`,
  `wg-`, `pg-` or `sc-`, state classes `is-` or `has-` and always qualified, never the site's
  `css_prefix`. A `pg-` or `sc-` class is used on no other page. Checked by listing the page's
  classes in the browser, not by eye.
- **Each body block is ONE element** holding all its paragraphs, not one per paragraph: one Fundamental
  Text (`tag=div`) with the `<p>` tags inside and the site's prose/body class (the proven method). Verify
  in `get-post-tree` that a multi-paragraph passage is a single element, since `html-to-page` otherwise
  splits `<p>` tags into separate elements; consolidate if it split (see limitations.md).
- Structure is shallow and sensibly grouped, scannable by a person.
- **Every component Breakdance has a dedicated element for is that element**, read from the element
  tree (`get-post-tree`), not a cluster of Div and Text Link elements styled to look like one: the
  header menu is a **Menu Builder**; sliders, tabs, accordions and popups are their own elements; forms
  are the site's form tool, never a hand-written HTML form (`build-standards.md`, Use Breakdance's
  dedicated element). Then click each submenu's **label**, not only its arrow, on desktop and at
  mobile width: the submenu must open from either.
- **After any template change that applies to pages, one page under it still opens in the builder.**
  The template's content slot is a Template Content Area, never Post Content (`build-standards.md`). Every page can render perfectly while the builder refuses all of them, so
  this is an editor check in the logged-in browser (Claude in Chrome, look only, or the developer),
  like the page editability check below.
- **The page is verified as editable the way the project's builder file says** (for example, on a
  block theme: no invalid-content warning on any block in the editor, and every ACF field showing
  its content; on WPBakery: the page opens in its editor as elements, with no visible `[vc_` text and
  its Design Options styling present). Rendering correctly is not evidence. **It is an editor
  check in the logged-in Chrome window**: Claude opens the page through Claude in Chrome, confirms it
  opens with no error, and saves nothing. If Claude in Chrome is not connected, the developer does it
  in their own logged-in browser.
- **The public page shows the new copy**, checked logged out after the last write, per
  `.claude/CLAUDE.md`.

## Global blocks
- **Every section the register lists as a global block is the inserted block**, read from the page's
  element tree, never a rebuilt or copied lookalike. A template part is not repeated on the page.
- **No repeated section was built inline.** A section that also appears on another page and is not
  in the register means the register is updated first and the section becomes a block.

## Breakdance build rules (`build-standards.md`, Building in Breakdance)
- **No Code Block or HTML Code element**, except the recorded exceptions: a Gravity Forms form in
  the Shortcode element, an image placeholder, an embed the embed element could not show.
- **Every responsive value is on a registered breakpoint**, held on a class or an element's own
  control. No CSS in an element's own Custom CSS box unless it is a developer's hand fix logged in
  `build-log/`.
- **Native controls used** wherever the element has one, before any CSS.
- **No new colour, type or spacing value**, and no invented layout where an existing structure fits.
- **The media library was checked first** for each image slot; placeholders only where nothing fitted.

## Checks this batch
- **Visual check done through the Chrome DevTools connection.** If it was not connected, the build
  stopped until it was; no other browser was used.
- **Editor check done this batch** in the logged-in Chrome window through Claude in Chrome: every page
  and template built opens in the Breakdance editor with no error. Look only, nothing saved. If Claude
  in Chrome was not connected, the developer did it.

## Record
- Page or component recorded in `build-log/`; database writes and uploads logged.
- **Deferred passes recorded, not failed** (`deferred-passes.md`): placeholder images, internal links
  to real-but-unbuilt sitemap slugs, and drafted SEO title/meta go once in the page record's Deferred
  passes section. These do not fail the checklist. A link to an off-sitemap slug or an un-placeholdered
  empty image slot does fail it.
