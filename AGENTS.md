# Agent guide

Freddie Harrison’s personal site, [freddiewrit.es](https://freddiewrit.es). Jekyll 4.3, hosted on GitHub Pages. Pushing to `main` builds and deploys it through `.github/workflows/jekyll.yml`. There’s no test suite. A clean build is the check.

`README.md` is the human-facing guide (running locally, writing posts, images, preview cards, the Now page). Read it when a task touches those areas. This file covers what an agent needs on top of that.

## About the owner

Freddie is a writer and marketer learning to code. Explain what you changed and why in plain language. Ask before structural changes (new layouts, plugins, dependencies, build steps).

## Map

| Path | What it is |
| --- | --- |
| `_config.yml` | Site settings, permalinks (`/journal/:year/:slug/`), plugins, `exclude` list |
| `_posts/` | Posts, `YYYY-MM-DD-slug.md` or `.markdown` |
| `index.markdown` | Homepage sentence (layout `home`). Post titles and counts fill in through Liquid |
| `about.markdown`, `posts.md`, `now.md`, `404.md`, `newsletter.html` | Pages |
| `feed.xml`, `feed.json` | Hand-written Liquid feeds, not a plugin |
| `llms.txt` | Guide to the site for AI tools, filled in through Liquid |
| `_layouts/` | `default` wraps everything; `home`, `post`, `page`, `tag`, `now` extend it |
| `_includes/` | Footer mark, post lists, newsletter form, email link, logo SVG |
| `_sass/` | `_variables.scss` (colors, spacing, fonts, dark mode), `_base`, `_layout`, `_components` |
| `assets/css/main.scss` | Entry point that pulls in the partials |
| `assets/js/newsletter.js` | Form validation for the newsletter |
| `assets/js/email.js` | Adds the address to email links when someone uses them |
| `_plugins/` | `hero_images.rb` (hero size, alt and srcset), `og_cards.rb` (preview card list), `topic_pages.rb` (search titles for `/tags/` pages, from `topics` in `_config.yml`) |
| `scripts/og_cards.py` | Draws preview cards after the build (Python + Pillow) |
| `scripts/webp.py` | Makes WebP copies of photos in `uploads/`. Run by hand after adding one |
| `favicon.svg`, `favicon.png`, `apple-touch-icon.png` | Tab icon (swaps with light and dark mode), its backup for older browsers, and the phone home screen icon, which needs a solid background |
| `uploads/YYYY/MM/` | Post images, with WebP copies (`photo.webp`, `photo-960.webp`) |

## Build and check

```sh
bundle install
JEKYLL_ENV=production bundle exec jekyll build   # what the live site builds
python3 scripts/og_cards.py                       # optional, needs: pip3 install -r scripts/requirements.txt
```

Output goes to `_site/` (gitignored, as are `.jekyll-cache/` and `vendor/`). After a change, build in production mode and inspect the relevant HTML in `_site/`. For visual changes, serve `_site/` and screenshot it with Playwright if available, checking both light and dark mode and a phone width.

In the Claude Code cloud container, `bundle exec jekyll` can fail with “command not found: jekyll” even after `bundle install`. This works instead:

```sh
JEKYLL_ENV=production bundle exec ruby -e 'load Gem.bin_path("jekyll","jekyll")' build
```

## Rules that aren’t obvious from one file

- **Card and sheet.** The body is the yellow “card”. Short pages use layout `default` and put a `.sentence` straight on it. Longer ones (`post`, `page`, `now`) and `newsletter.html` wrap their text in `.sheet` and follow it with a `.closing` line. There’s no menu: links inside the sentences are the navigation, so every page needs a way back to `/`.
- **The fh mark** sits above the sentence on the homepage (`home.html`) and below the text everywhere else (`footer.html`).
- **Hidden posts.** Now updates (`tags: [now]`) never appear in lists or feeds. The “Style Guide” post is hidden in production only. It has no category (so no tag page lists it), and `sitemap: false` and `noindex: true` in its front matter keep it out of search engines. Now updates have `sitemap: false` and `noindex: true` too. This filter is repeated in `_includes/visible-posts.html` and `feed.xml`, and `_layouts/tag.html`, `_layouts/now.html` and `_plugins/og_cards.rb` check for `now` too. Change them together. Use `{% include visible-posts.html %}` for any new post list, as `feed.json` and `llms.txt` do.
- **Categories are tags.** `categories:` in front matter drives the “filed under Thoughts” links and the `/tags/name/` pages (jekyll-archives). Existing ones: `thoughts`, `work`, `personal`. `tags:` is only used for `now`.
- **Every post needs `excerpt`.** It shows in feeds and link previews. `seo_title` is optional and only changes the `<title>`.
- **Headings in posts start at `##`.**
- **Images.** `image:` in front matter becomes the hero and the share image. Without one, `og_cards.rb` assigns a generated card. Always write `alt` text for body images, and `image_alt` for a hero.
- **Social preview defaults** are in `_config.yml` under `defaults`. jekyll-seo-tag renders the meta tags from `{% seo %}` in `_includes/head.html`.
- **Styles.** Use the CSS custom properties in `_variables.scss`. Don’t hardcode colors or spacing. Any new color needs a dark-mode value in the `prefers-color-scheme: dark` block. In dark mode, yellow is for the fh mark, underlines and rules, never text. The stylesheet link is cache-busted automatically.
- **Movement.** Pages fade into each other, underlines ease, and links and buttons respond to a press. Keep animations inside `prefers-reduced-motion: no-preference` and hover styles inside `hover: hover`. Freddie turned down a version where the fh mark glided between pages.
- **Fonts.** `_fonts.scss` scales Georgia, Noto Serif and Liberation Serif to match FH Serif’s width, so lines don’t rewrap when the font loads. If the font files or the size of `.sentence` change, measure the scales again. The files only hold weights 400 to 700.
- **Feeds** rewrite root-relative URLs to absolute ones through `_includes/absolute-urls.html`. Keep links and image paths in posts root-relative (`/uploads/...`).
- **Newsletter** posts to Buttondown and opens in a new tab. The form is `_includes/newsletter-fields.html`, used on `/newsletter/`.
- **The email address** is kept out of every page and feed to deter scrapers. `assets/js/email.js` adds it to any link marked `data-email-link` when someone uses the link, and `default.html` loads the script on pages that have one. The homepage’s link is `_includes/email-link.html`. In a post, write `[email me](/){:data-email-link="true"}`, so feed readers get a link to the homepage. On the homepage, clicking the link also offers “Copy my address.” Never write an address in plain text, in the site or the repo.
- **New repo-only files** (docs, scripts) must be added to `exclude` in `_config.yml` so they aren’t published. Jekyll already skips dotfiles and `_`-prefixed paths.
- **Don’t edit `Gemfile.lock` by hand.** Use `bundle` commands.

## Content and copy

- Posts are Freddie’s own writing. Don’t reword them unless asked. When asked to proofread, fix errors and leave the voice alone.
- Use curly quotes and apostrophes (’ “ ”) in copy, as the existing content does.
- The site is set to `en-GB` and older posts use British spelling. Don’t change spelling in existing content without asking.

## Git and PRs

- Work on a branch and open a PR into `main`. PRs are squash-merged, so `main` reads as one commit per change.
- Commit titles are short, plain-English, imperative sentences that describe the visible result, like “Shrink footer text slightly” or “Add a newsletter signup page linked from the footer.” Use the body to explain why.
- Merging to `main` deploys the live site. Never push straight to `main`.
