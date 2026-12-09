# Supernormal → Hugo: audit

Read from `hc-supernormal.zip` (the theme) and `humane-guten-editor.zip` (the block plugin), plus the live
NariShakti site's stylesheets. Nothing was built. This is for your review before any code is written.

## 1. The short version

- **`hc-supernormal` is a thin shell.** About 4,300 lines of PHP (20 controllers, ~65 view files) that
  call into other Humane plugins for almost everything. The design itself is not in it.
- **The design system lives in three places:** (a) the `hc-composer` must-use plugin, which ships ~500
  `hc-*` utility classes and the font files; (b) the brand tokens, ~10 colours and fonts that each site
  sets and that the `Humane_Sites` plugin prints as CSS variables; (c) the block plugin, which makes the
  content blocks.
- **(a) and (b) were not in the zips**, but both are public on the live site, so I read them from there.
  I now have all 150 CSS variables and the full utility stylesheets.
- **Good news:** the system is already token-based. A new site is ~10 brand values, not new CSS. That is
  exactly the shape a reusable Hugo theme needs.
- **Most of the code is not needed.** Commerce, login wall, nudges, user events, forms, cart, admin bar
  and notifications are all things you chose to drop. What remains is a layout shell, ~12 content blocks
  and ~6 page templates.

## 2. What is in each zip

| Piece | What it is | Size |
|---|---|---|
| Theme `controllers/` | PHP controllers (header, footer, posts, products, login wall, subscriptions…) | 20 files, 4,348 lines |
| Theme `views/` | Page and block templates | ~65 files, 2,700 lines |
| Theme `assets/` | SCSS + built CSS/JS per area, 7 font families, 57 icons | 57 MB (mostly fonts) |
| Plugin `src/` | Gutenberg block editors (React), extensions to core blocks, post sidebar settings | 58 files |
| Plugin `assets/` | Front-end CSS/JS, 20 layout patterns, block screenshots | |

## 3. How the design is layered

1. **Tokens (per site).** `--primary-main`, `--primary-dark`, `--primary-pastel`, `--primary-faded`,
   `--secondary-main`, `--brand-header-font`, `--brand-reading-font`, plus header/body/card sizes.
   NariShakti: `#5b197b`, `#b96eb2`, `#f0eef6`, `#ddcaed`, Raleway + Avenir.
2. **Fixed system tokens (shared).** Spacing scale (`--space-*`), a 20px column grid
   (`--col-4` 220px … `--col-16` 940px), row heights, 8 greys (`--brightness-7` … `-100`),
   semantic red/green/yellow sets, weights (400/500/600/800/900).
3. **Utilities (shared).** ~505 `hc-*` classes: spacing, flex, columns, text colour, borders, cover,
   gallery, forms, buttons. Defined in `humane.min.css` (56 KB), `HumaneSlice.min.css`,
   `HumaneControl.min.css`.
4. **Theme CSS.** Small: `core.css` (15 KB) plus one file each for posts, guided tour, automated pages,
   header, login wall, user events.
5. **Block CSS/JS.** `frontend-blocks.css` (5 KB), `group-extended.css`, Swiper.

## 4. Theme templates → Hugo

| Theme piece | What it does | Hugo plan | Priority |
|---|---|---|---|
| `template.html.php` | `<head>`: analytics, SEO, favicon, nav JSON-LD, nudge hooks | `baseof.html` + `head.html` partial | Must |
| Header (`header_controller`, `sister_sites`, `mega_dropdown`) | Logo, menu, dropdowns, mobile hamburger, cart, search, sister-site bar | `header.html`; menu from `hugo.yaml`; drop cart/search | Must |
| Secondary header | Section bar (e.g. "Latest / Notes") | partial driven by section config | Must |
| Footer + `nav` | Column links, nudge audio | `footer.html` | Must |
| `_article_page` | Post: title, byline, dates, reading time, cover, progress bar | `posts/single.html` | Must |
| `_two_column_template` (519 lines) | Book/chapter layout with sticky TOC | `layouts/book/single.html` | Must (38 pages use it) |
| `_three_column_template` | Article with side columns | later | Optional |
| `_card_page`, `_event_page`, `_product_page` | Special post types | cards partial yes; events/products no | Partial |
| Guided tour (prev/next + CTA) | Series navigation | **already built** (prev/next); top bar to add | Must |
| Breadcrumbs | Ancestors trail | partial, front-matter flag | Must |
| Automated pages (`_folders`, `_posts`, hero, pagination) | List pages: gallery, list, newspaper | already have `listing` shortcode; generalise | Must |
| `gallery_card`, `list_card`, `carousel` blocks | Card renderers | `partials/card/*` | Must |
| Modal (`posts/modal`, `_modal_content`) | Pop-up preview | **already built** for collections | Done |
| Login wall, restricted content, user events, checkout, library, subscriptions, cart, forms, notifications | Accounts and commerce | **Drop** (you chose no login/commerce) | Drop |
| Presentations, feeds, formats, tags, categories views | Taxonomy pages | Hugo taxonomies, simple list template | Partial |
| Admin-bar CSS, lazyload, `.w3-*` helpers, WP-specific rules | WordPress-only | **Drop** | Drop |

## 5. Plugin blocks → Hugo shortcodes

Counts are from NariShakti's 216 published pages and posts.

| Block | Used | Hugo equivalent | Status |
|---|---|---|---|
| core: paragraph, heading, image, list, separator, spacer, embed, code, table, quote, pullquote | 100+ | Markdown + render hooks | Done |
| core: columns/column, group, buttons/button, media-text, cover, gallery | 30–60 | `columns`, `column`, `button`, `media-text`, `cover`, `gallery` | Done |
| `humane-blocks/container` + `super-normal/humane-container` | 55 | `band` (full-width coloured section) | Partly: add divider shapes (waves, triangles, tilt), padding, text colour |
| `humane-blocks/automated` | 45 | `listing` | Done (gallery/list/newspaper variants to confirm) |
| `humane-blocks/subcategories` | 23 | `listing kind=subcategories` | Done |
| `humane-blocks/carousel` | 12 | `carousel` (Swiper) | **Not built** |
| `humane-blocks/tenthousand` | 5 | `collection` (data file + pop-up) | Done; filters/List view skipped by choice |
| `humane-blocks/people`, `topten`, `contact`, `nytimes`, `preview`, `footer`, `subscription-view` | 1–4 | people, top-10 later; contact/subscription drop | Partial |
| `ub/styled-box*`, `ub/divider`, `ub/content-toggle` (Ultimate Blocks, third party) | 60 | `callout`, divider, `details` | Done |
| `cognitively-blocks/testimonial` | 1 | `testimonial` | Done |
| Group extensions: stack-animated, row-animated, Swiper, reveal-on-scroll | few | Needs a design decision (see §9) | **Not built** |
| Button, highlight text-format extensions | many | CSS classes | Partly (`highlight` colour not copied) |
| 20 layout patterns (hero, people, numbers, testimonials, listings) | editor only | Become documented **example snippets** in the theme | New |

## 6. Per-site settings (what a new site must supply)

From WordPress options and post meta the theme reads. Proposed **`brand.yaml`** (per site):

```yaml
brand:
  name: NariShakti
  colors: {primary: "#5b197b", primary_pastel: "#b96eb2", primary_faded: "#f0eef6", secondary: "#ddcaed"}
  fonts: {heading: Raleway, body: Avenir, ui: Inter}
  logo: /media/logo.webp
  logo_square: /media/favicon.webp
  card_radius: 12px
  button_radius: 999px
site:
  analytics: {ga4: G-…, gtm: ""}
  sister_sites: [...]
  menus: {header: [...], footer: [...], secondary: {...}}
  section_banners: {...}
```

Post meta that matters (front matter): `breadcrumb`, `hide_byline`, `hide_published_at`,
`hide_updated_at`, `hide_progress`, `hide_cover`, `reading_time`, `guided_tour_next/previous`,
`template` (default / two-column), `cta_label` / `cta_url`. The other meta keys (nudges, login
restriction, roam/datawrapper ids) are not needed.

## 7. Proposed architecture

```
hugo-supernormal/                 one repo, versioned
  theme/                          Hugo module: layouts, assets, shortcodes
    assets/css/tokens.css         fixed system tokens
    assets/css/utilities.css      the ~60 utilities actually used, not all 505
    assets/css/{base,header,post,book,blocks}.css
    layouts/_shortcodes/*         one per block
    layouts/_partials/*
    data/                         defaults
  migrate/                        convert.py + galleries.py + media.py, generalised
  docs/                           block reference, new-site checklist
sites/ (each in its own repo)
  content/, media/, data/, brand.yaml, hugo.yaml  → imports the theme as a module
```

- Sites **pin a theme version**, so an improvement for one site can't break another.
- The converter reads a **block map** (WP block → shortcode) from the theme, so a block added once
  works for every site.
- NariShakti's current layouts are replaced by the theme, not patched.

## 8. Things I found that you should know

1. **`wp-config.php` is inside the theme zip and tracked in its git history**
   (`git@bitbucket.org:pykih_/hc-supernormal.git`). It normally holds database credentials and salts. I did
   not open it. If it holds real values, **rotate them** and remove the file from the repo.
2. **Both zips contain `.vscode/sftp.json`**, which normally holds server host and login. I did not open
   either. Same advice.
3. **Fonts.** The theme bundles Avenir (37 files), Avenir Next (48), Inter, Raleway, Abril, SF Pro and
   Aptos, 15 MB in all. Avenir, Avenir Next and SF Pro are commercial. Do not put them in a public repo
   without a web licence. Raleway, Inter and Abril are open licence. NariShakti only uses Raleway + Avenir.
4. **The theme depends on 5 other plugins** (`Humane_Sites`, `Spaces`, `Acquire`, `Commerce`, `Content`)
   and `hc-composer`. If you want the theme to be fully understood, those are the rest of the platform,
   but for Hugo they are not needed: I have the CSS and variables from the live site.
5. **Build tooling is old** (node-sass, Grunt, `uglify-es`). Hugo's own asset pipeline replaces all of it.
6. **Several pages were built with the plugin's patterns** (e.g. the About page's hero). Those render
   through `hc-*` classes, so the utility CSS has to match closely for them to look right.

## 9. Decisions (made)

1. **Animated group blocks:** simplified to static (no stack, row-reveal or Swiper groups).
2. **Extras:** keep the **table of contents on posts**. The sister-site bar, series top bar, reading time and
   progress bar are not kept. The series prev/next links already built stay.
3. **Fonts:** default to free look-alikes (Raleway, Inter and Abril are open licence). Sites can override
   with their own licensed fonts.
4. **Theme repo:** private.
5. **Name:** `hugo-supernormal`.
6. **Second site:** not yet. The theme is built against NariShakti alone, with brand values kept out of the
   templates so a second site is a `brand.yml` and a content import.

## 10. Build order (after you approve)

1. Theme skeleton: `baseof`, tokens, brand file, header/footer, post template. NariShakti renders with
   its current content. **Done** (see `~/dev/hugo-supernormal`; all 801 built pages are identical to before).
2. Utilities and blocks: the `hc-*` classes actually used; `band` (with dividers), `carousel`, cards.
3. Book/chapter template with the TOC; series bar.
4. Move NariShakti onto the theme; compare page by page with live (I already have the tools).
5. Second site → fix whatever turns out to be NariShakti-specific.
6. Write the block reference and new-site checklist.

I'd stop for your review after steps 1 and 4.
