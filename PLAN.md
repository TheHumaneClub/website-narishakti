# narishakti.in: WordPress to static site migration plan

Source: `narishakti.WordPress.2026-12-08.xml` (30 MB) and the live site, checked 8 December 2026.

## 1. Recommendations

| Question | Recommendation |
|---|---|
| Generator | **Hugo**: one binary, fast, built-in RSS, sitemap, aliases and image processing |
| Source of truth | GitHub repository `TheHumaneClub/website-narishakti`: **private while building, public at launch** (decided) |
| Hosting | **GitHub Pages**, built and deployed by GitHub Actions (decided) |
| Not needed | Comments, search, commerce and login (decided) |
| Media | **All** library images imported, converted to WebP and stored in the GitHub repository; originals stay in S3 |

## 2. What is on the site

| Type | Published | Draft | Live URL pattern |
|---|---|---|---|
| Posts | 147 | 8 | `/slug/ID/` |
| Pages | 69 | 7 | `/slug/`, `/parent/slug/` |
| Reusable blocks ("evergreen notes") | 257 | 13 | `/evergreen-notes/slug/` |
| Events | 20 | 0 | `/event/slug/` |
| Products | 10 | 0 | `/product/slug/` |
| Aggregations (external links) | 24 | 0 | None on this site; they point elsewhere |
| Media library | 1,644 | | `/wp-content/uploads/sites/9/YYYY/MM/file` |

Also: 36 categories, 60 tags, 15 authors, 10 menus, 509 comments, 85 internal-link rules (Internal Link Juicer).

Recipes have no post type of their own. There are 46 recipe cards, all inside evergreen notes.

**Live URL check (504 internal URLs):** 499 returned 200. `/health-evergreen-notes/` redirects (301), `/login/` redirects (302), and `/orders/`, `/payment-history/`, `/wish-list/` return 500.

**Plugins and code seen:** theme `hc-supernormal`; Humane plugins (`hc-composer`, `humane-guten-editor`, `humane-acquire`, `humane-evidence`); All in One SEO; Ultimate Blocks; WPZOOM Recipe Card; My Sticky Sidebar; WP Rocket; Google Analytics `G-PHX25TTVFE`; Tag Manager `GTM-TBWVBJRM`.

## 3. Hosting: GitHub Pages

A push to `main` runs GitHub Actions: Hugo build, URL checks, deploy. DNS for `narishakti.in` then points to GitHub Pages, with HTTPS enforced.

What this means:

| Constraint | Effect and handling |
|---|---|
| Free only from a **public** repository (private needs a paid plan) | If public: no drafts, XML, emails or order data in Git. Sabi's content is readable in the repository and its history |
| No server redirects | Hugo `aliases` write small redirect pages (instant meta refresh plus canonical link). Fine for visitors and generally for search engines |
| Only HTML pages can forward visitors | An old `.jpg` or XML address cannot forward to a new file (see section 6) |
| About 1 GB site size and 100 GB bandwidth a month (confirm current limits) | Expected size is well within this |

**Public repository rules** (apply from the first commit, because private history becomes public too)
- Add `*.xml`, drafts, `reports/` and any exports to `.gitignore` before the first commit.
- No IP addresses, order or subscriber data, or commenter emails anywhere in the repository. Email addresses already shown on published pages stay (decided).
- Review Sabi's pages **before** their first commit, because deleting later leaves them in Git history.
- `scripts/verify.py` fails the build if a new email address appears beyond those already approved.

## 4. Repository layout

```text
narishakti/
├── metadata.yml                 # site-wide metadata
├── posts/yyyy/yyyy-mm-dd-slug.md
├── pages/
│   ├── slug.md
│   └── parent/slug.md           # needed: 4 slugs repeat under different parents
├── notes/slug.md                # evergreen notes, including recipes
├── events/slug.md
├── products/slug.md             # information pages only, no price or buy button
├── data/
│   ├── aggregations.yml         # 24 external links
│   └── listings.yml             # what each playlist shows, in order (from the live site)
├── media/yyyy/mm/name.webp
├── layouts/  assets/  static/   # theme, CSS, favicon, CNAME, robots.txt
├── scripts/                     # convert, media, verify
├── reports/                     # converter output for review
├── hugo.toml                    # maps the folders above into Hugo ("module mounts")
└── .github/workflows/deploy.yml
```

The XML export is **never committed**. It holds email addresses and commenter details.

## 5. Metadata

### metadata.yml
Site title, tagline, base URL, language, authors (slug and display name only, no emails), category tree with each category's URL, tags, writing formats, menus, social links, analytics IDs.

### Front matter

```yaml
---
title: "How To Teach K-5 Math to Children (Age 4-7)"
seo_title: ""
date: 2024-05-01T10:00:00+05:30
lastmod: 2026-04-25T12:00:00+05:30
slug: how-to-teach-k-5-math-to-children-age-4-7
url: /how-to-teach-k-5-math-to-children-age-4-7/14540/
wp_id: 14540
type: posts
author: author-slug
categories: [early-childhood, parenting, stem-parenting]
tags: [featured, maths]
excerpt: ""
description: "..."
image: /media/2024/12/20200218_210111.webp
aliases: []              # old slugs
---
```

Extra fields by type: events (address, map link, start, end, time zone, video); products (specifications); series (previous, next, from 54 "guided tour" links); breadcrumbs (66 custom trails, written as `[post-ID]` and `[cat-ID]`, to be resolved); `hide_cover` (65 items).

`url` is always written out, so folders can be reorganised without changing addresses.

## 6. Keeping URLs

| URL | Handling |
|---|---|
| Posts, pages, notes, events, products | `url` in front matter |
| `/parenting/` and other category landing pages | These are pages that double as categories. Build one page each; turn off Hugo's own taxonomy pages |
| `/category/x/`, `/tag/x/`, `/author/x/`, date archives | Category, tag and author samples return 404 today, so don't create them |
| `/page/2/` | Hugo pagination on the home page |
| `/acknowledgements-🙏/15395/` | Emoji in the URL; test both encoded and plain forms |
| Old slugs (111) | Redirect pages via `aliases` |
| Post URL without the ID (`/slug/`) | Works today; 147 redirect pages |
| `/health-evergreen-notes/` | Redirect page |
| `/sitemap.xml`, `/sitemap_index.xml`, `/sitemap.rss` | Generate real files at these paths |
| `/feed/` | Write the RSS to `feed/index.xml` and test that GitHub Pages serves it at `/feed/`. If not, publish `/feed.xml` and update anything that reads it |
| `/category/x/feed/`, `/comments/feed/` | Dropped |
| `/?p=ID` | Not possible |
| Old image URLs | **Will stop working**; pages use the new `/media/...webp` addresses |
| PDF, video and audio URLs | Unchanged: files are published at the same path |
| `/search/`, `/login/`, `/checkout/`, `/confirmation/`, `/orders/`, `/payment-history/`, `/billing-and-plans/`, `/pricing/`, `/wish-list/` | Removed, with redirect pages to the home page |

**Why old image and feed addresses cannot be redirected.** GitHub Pages only hands out files and has no redirect rules. The one workaround is a small HTML page that tells the browser to go elsewhere. A request for `photo.jpg` is answered as a picture, so HTML saved under that name would show as a broken image. A feed reader likewise expects XML and will not follow such a page. An old address keeps working only if a real file of the right kind stays there. Keeping JPEG and PNG copies at the old paths would do that, at the cost of a larger repository.

## 7. Content conversion

All 53 block types found in published content are covered below. The converter reads each block, uses pandoc for ordinary HTML, and writes a report line for anything it does not recognise. Counts are number of uses.

### Straight to Markdown
| Content | Handling |
|---|---|
| paragraph (3,861), list, list-item (1,011), heading (959), quote | Markdown. Demote the in-body `h1` headings (in 42 items) to `h2` |
| separator (197), `ub/divider` (110) | `---`, collapsing repeats |
| spacer (256) | Drop |
| group (198), column/columns (916), `humane-blocks/container` (112), `super-normal/humane-container` (40) | Unwrap. Keep columns as a `columns` shortcode only where they hold images or cards side by side |
| Inline styles (207 items), stray `meta`, `link`, `style`, decorative `svg` | Strip |
| Hidden editor labels such as "Block Pattern: Regular" | Strip |
| Reusable block references, `block` (123) | Copy the content into the page. Notes also keep their own page |
| Classic editor content (7 items) | Straight HTML to Markdown |

### Needs a shortcode or template
| Content | Handling |
|---|---|
| image (886), captions (150) | Markdown image, or `figure` shortcode when captioned or linked |
| gallery (14), media-text (16), cover (2) | `gallery`, `media-text`, `cover` shortcodes |
| table (17, in 12 items) | Markdown table; keep HTML for merged cells or formatted cells |
| code (29, in 13 items) | Several are activity "mission cards", not code, with bold text inside. Convert those to a `card` shortcode so formatting survives |
| button (74), buttons (51) | `button` shortcode |
| `ub/styled-box` and its two inner types (110) | `callout` shortcode |
| `ub/content-toggle` and panel (6) | HTML `<details>` |
| pullquote (4), highlighted text (`mark`, 14) | Blockquote class; keep `mark` |
| video (1), file (1), PDF `object` | `video` and `file` shortcodes |
| `wpzoom-recipe-card` (46) | Content is stored only in block settings. Build a `recipe` shortcode from structured front matter and emit Recipe structured data |
| `cognitively-blocks/testimonial` (1) | `testimonial` shortcode from block settings |
| `humane-blocks/people` (4) | `people` shortcode; names, bios and photo links are inside the block |

### Embeds and scripts
| Content | Handling |
|---|---|
| Custom HTML blocks, `html` (24) | Sort by content: the embeds, forms and search code below, plus Creative Commons badges and plain lists, which become a `license` shortcode and Markdown |
| YouTube (102) | Lightweight, lazy-loaded `youtube` shortcode |
| Twitter/X (5) | Hugo's `x` shortcode; fall back to a quoted link if the post is gone |
| Instagram `blockquote` and `embed.js` (7, in 6 items) | `instagram` shortcode; load the script once |
| Datawrapper iframes (10) and resize script (10), one post | `datawrapper` shortcode; load the script once |
| Embeds of your own posts (2) | Internal link card |
| Brevo signup forms (2 Home OS posts) | `brevo` shortcode; they work on a static site |
| Google Custom Search on `/search/` | Remove |

### Dynamic blocks (rebuilt as Hugo templates)
| Block | Handling | Data in export? |
|---|---|---|
| `humane-blocks/automated` (56), `subcategories` (23) | `listing` shortcode reading `data/listings.yml` | The export tags many more items than the site shows, so membership and order come from `scripts/live-lists.json`, captured from the live site on 8 Dec 2026. Recapture it before launch if lists change |
| `humane-blocks/carousel` (42), `topten` (1) | Card row from the listed post IDs | Yes |
| `query`, `post-template`, `post-title`, `post-date`, `post-featured-image`, `post-excerpt`, `post-author`, four `query-pagination` blocks | Hugo list template using the query's categories and count | Yes |
| `humane-blocks/preview` (20) | Likely an editor placeholder; compare with the live page, then drop | Nothing stored |
| `humane-blocks/tenthousand` (5) | See edge case 2 | **No**, only a name and ID |
| `humane-blocks/contact` (1) | Tally or Google Form on `/contact-us/` | **No** form fields |

### Shortcodes
Seven are real: `humane_login`, `humane_payment_history`, `humane_orders`, `humane_checkout`, `humane_subscription_confirmation`, `humane_subscriptions`, `humane_wish_list`. All belong to login or commerce and are removed with their pages. `[strogness]` in one item is ordinary text, so leave it.

## 8. Edge cases and open risks

Each needs a decision or a manual check.

1. **Playlists 447, 468, 387, 388** (10-12 Preteens, Thinking, Parenting Events, Civic Participation Evergreen Notes) are empty on the live site too, so they show nothing.
2. **"Ten thousand" collections** (Hygiene Cards and others, 5 uses) live in a plugin database. Ask the theme's maintainers for an export, or copy by hand.
3. **Listing order, pinning and filters** are not in the export. Default to newest first.
4. **31 published pages are nearly empty** in the export. Review each against the live page.
5. **Theme-generated sections** (header, footer, sidebar, related items, share buttons, table of contents) are not in the XML and must be rebuilt.
6. **Block 9479** is referenced twice but missing.
7. **Images hosted on `humane.club`** (31) belong to a separate site. Download copies, with permission if it isn't yours.
8. **Basecamp links** (9) need a login, so visitors likely cannot open them. Replace the files.
9. **Google Drive links** (3): check sharing settings.
10. **Library gaps and odd filenames:** 10 images referenced by published content are not in the library, and 9 image URLs contain unusual characters (such as a special space in screenshot names). Verify each and recover from S3.
11. **One media item** has no recorded size and may be missing.
12. **Third-party PDFs** (about 33 links) may have moved. Run a link check.
13. **Video and audio:** 3 `.mov` files need converting to MP4; check the `.ogg` and `.mp4` play.
14. **Animated GIFs** (18) become animated WebP; check each still plays.
15. **Old image links** from Google Images, other sites or past social shares will break. Social previews use WebP from now on; test one on LinkedIn and WhatsApp.
16. **Internal Link Juicer** adds links at display time. None appeared on the one post I checked. If it is active elsewhere, add those links during conversion.
17. **WPCode snippets** are referenced by the export but their code is not in it. Copy them from WordPress admin.
18. **Tag Manager** may load other tags. Review the container.
19. **Widgets and sticky sidebar** settings are not in the export.
20. **JavaScript-built screens** use images that the export does not link to (410 images). When rebuilding those screens, map each to its new file and check none is missing.
21. **SEO titles with placeholders** (`#separator_sa #site_title`) must be expanded.
22. **Sabi's content:** the site includes a child's blog. Decide deliberately what stays public, including bios and photos.
23. **Mixed or broken HTML** from pasting: the converter reports any file with leftover tags.
24. **Unknown unknowns:** anything unrecognised goes to `reports/unhandled.tsv`; the build fails while unreviewed rows remain.

## 9. Images and media

**Image usage, from the export** (1,637 images in the library):

| Status | Images | Action | List |
|---|---|---|---|
| Used by published content | 1,159 | Import | |
| Used only by drafts or other unpublished items | 68 | Import | `reports/draft-only-images.csv` |
| No reference found in the export | 410 | Import: the site's JavaScript-built screens use them | `reports/unused-images.csv` |

**Getting the files** (the XML has links only):
1. `aws s3 sync` from your bucket (read-only credentials, run on your computer).
2. Compare with the XML's file list.
3. Fill gaps from WP Engine's backup or SFTP.

**Conversion:** every library image (JPEG, PNG, GIF) becomes WebP: width limited to 1600 px, quality about 78, lossless where that is smaller, location data stripped, GIF animation kept. Files go to `media/yyyy/mm/`; if `a.jpg` and `a.png` would collide, the second gets a suffix. Links in Markdown are rewritten, and `reports/image-map.csv` records old and new names. Images hosted on `humane.club` are downloaded and converted too (`reports/humane-club-images.csv`).

Only WebP files are committed, so originals never enter Git history. I estimate 150 to 300 MB; measure in the first run. Nothing is deleted from S3.

## 10. Other features

| Feature | Plan |
|---|---|
| SEO | Carry over titles, descriptions, canonical URLs, Open Graph and Twitter tags |
| Structured data | BlogPosting, BreadcrumbList, Organization, WebSite, Recipe, Event |
| Sitemap, RSS, `robots.txt`, `llms.txt`, 404 page | Generate or copy; submit the new sitemap in Search Console |
| Analytics | Keep the existing GA4 and Tag Manager IDs |
| Menus | Rebuild header, footer and section menus from the export into `metadata.yml` |
| Products (10) | Keep as information pages so their addresses work; no price, cart or buy button |
| Events | Static pages, split into upcoming and past |
| Share buttons | Plain links, no tracking scripts |
| Email subscribers | Confirm they are held in Brevo before closing WordPress |
| Writing new posts | `hugo new`, edit in VS Code or GitHub's web editor |

**Design** is the largest piece of work. The current theme cannot be reused in Hugo.

## 11. Steps

| Phase | Work | Done when |
|---|---|---|
| 0. Safeguard | Full WP Engine backup; export orders and customer records (for your own files), subscribers, snippets; screenshot main pages | Stored outside WordPress |
| 1. Decide | Settle section 12 | Answers recorded |
| 2. Convert | `scripts/convert.py`: XML to Markdown, data files, reports | Counts match section 2, less removed pages; unhandled report reviewed |
| 3. Media | `scripts/media.py`: sync, match, compress, rewrite links | No missing-image rows |
| 4. Build | Templates, shortcodes, listings, menus, SEO | Local site builds without warnings |
| 5. Verify | `scripts/verify.py`: every old URL returns 200 or a redirect page to the right target; link check; phone layout | Zero unexplained failures |
| 6. Preview | Run locally, or deploy to the repository's `github.io` address with that base URL, hidden from search engines; you review | You approve |
| 7. Launch | Freeze WordPress edits, final export, convert, switch DNS | Live URL check passes |
| 8. After | Watch Search Console and 404s; keep WP Engine 4 weeks | Then cancel |

Commit after each phase. A test conversion on 8 December turned all 527 published items into files without script errors; it was a prototype, not the full handling described here.

## 12. Decisions

**Made:** GitHub Pages; repository private until launch, then public; WebP images in the repository; no comments, search, commerce or login.

**Open:**
1. Keep all 257 evergreen notes, 20 past events and 24 aggregations?
2. Recreate the current design, or start from a clean Hugo theme (faster)?

## 13. Not verified

- Live listing pages and feed contents: Cloudflare began challenging automated requests during the audit.
- Media sizes are partly from the export's records, not measured from each file.
- Your S3 bucket's layout and completeness.
- Hosting limits are from my background knowledge; confirm before relying on them.
