# freddiewrites.github.io

My personal website, [freddiewrit.es](https://freddiewrit.es). It’s built with [Jekyll](https://jekyllrb.com) and hosted on GitHub Pages. Pushing to `main` rebuilds and publishes the site through the workflow in `.github/workflows/jekyll.yml`.

## Running it locally

You need Ruby and Bundler installed. Then, from this folder:

```sh
bundle install              # first time only, installs Jekyll and plugins
bundle exec jekyll serve    # builds the site and serves it at http://localhost:4000
```

The site rebuilds when you save a file. Refresh the browser to see changes. Changes to `_config.yml` need a restart (press Ctrl+C, then run the serve command again).

Locally, the site runs in development mode, which shows the style guide in post lists. To preview exactly what the live site shows, run `JEKYLL_ENV=production bundle exec jekyll serve`.

## Where things live

| Path | What it is |
| --- | --- |
| `_posts/` | Blog posts, named `YYYY-MM-DD-slug.md` |
| `index.markdown`, `about.markdown`, `posts.md`, `now.md`, `404.md` | Pages |
| `_layouts/` | Page templates (home, post, page, tag, now) |
| `_includes/` | Reusable pieces: post lists, the newsletter form, the fh mark |
| `_sass/` | Styles. `_variables.scss` holds colors, spacing and fonts |
| `assets/fonts/` | Self-hosted fonts (see the README in that folder) |
| `uploads/` | Images used in posts |
| `feed.xml`, `feed.json` | RSS (Atom) and JSON feeds |
| `llms.txt` | A plain-text guide to the site for AI tools. It fills itself in |

## The design

The site is based on Freddie’s business card. Every page is the card: yellow paper, black serif, and sentences with the details in bold italic and underlined. Those details are the navigation, so there’s no menu.

- **Short pages** (home, posts, tags, 404) are written straight onto the card.
- **Longer pages** (posts, About, Now, newsletter) sit on an off-white sheet, with the card as a frame.
- **Dark mode** swaps the card for near-black and the sheet for charcoal. Yellow only shows up in the fh mark and the underlines.

The homepage sentence is in `index.markdown`. The latest two posts and the number of older ones fill themselves in. The line under the About sheet is `closing` in `about.markdown`.

## Writing a post

Create a file in `_posts/` named with the date and a short slug, like `2026-10-04-on-editing.md`, starting with front matter:

```yaml
---
layout: post
title: "On editing"
categories: thoughts
excerpt: One or two sentences for feeds and social previews.
image: /uploads/2026/10/editing.jpg   # optional hero image
image_alt: What the hero image shows  # goes with image
seo_title: How I edit my own writing   # optional title for search results
---
```

- **`excerpt`** shows in feeds and link previews. Always write one.
- **`categories`** become tags, like “filed under Thoughts,” and each one gets a page at `/tags/name/`. Existing ones: `thoughts`, `work`, `personal`.
- **`image`** is optional. It shows full width under the title and becomes the preview image when the post is shared. Posts without one get a generated preview card with the title (see below).
- **`image_alt`** describes the hero image for people using screen readers.
- **`seo_title`** is optional. It replaces the title in search results and browser tabs, but not on the page. Use it when the headline doesn’t say much on its own, like “30.”

### Formatting

Start headings inside a post at the second level (`##`). The title is the first level, and screen readers use the levels as an outline.

The style guide post (`_posts/2026-01-13-style-guide.markdown`) shows every element. It only appears on the live site if you know its URL. The ones specific to this site:

- **Section break:** a line of dashes (`---`) shows as a bold italic ampersand (&). Leave a blank line above and below it. Without the blank line above, Markdown turns the paragraph before it into a heading.
- **Pull quote:** add `{: .pullquote}` on the line directly after a blockquote.

  ```markdown
  > The line you want to pull out.
  {: .pullquote}
  ```

- **Image with a caption:**

  ```html
  <figure>
    <img src="/uploads/2026/10/photo.jpg" alt="What the photo shows" loading="lazy">
    <figcaption>Your caption</figcaption>
  </figure>
  ```

  Always describe the image in `alt`, for people using screen readers.

### Preparing images

Keep photos 1920px wide or smaller. On a Mac, the built-in `sips` command resizes one so its longest side is 1920px:

```sh
sips -Z 1920 photo.jpg
```

Then run this from the site’s folder. It saves smaller WebP copies beside the photo, including a 960px one for phones. It needs Pillow, like the preview cards below:

```sh
python3 scripts/webp.py
```

For a hero image, the post template finds the copies automatically. For images in the body of a post, add `srcset` and `sizes` to the `<img>` tag, as in `_posts/2017-03-17-offscreen.markdown`. If you skip all this, the site just uses the original photo.

## Preview cards

When a post is shared on X, LinkedIn, Slack and elsewhere, the preview image is the site’s yellow card, with the fh mark above the post title. Nothing needs doing when you write a post. The cards are made automatically when the site is published:

1. `_plugins/og_cards.rb` gives each post and page a card, unless it has its own `image`, and lists the cards to draw.
2. After the build, `scripts/og_cards.py` draws them into `_site/assets/og/`. The GitHub workflow runs this step before publishing.

The homepage has its own image, `assets/images/social-image.png`, which reads like the business card. It’s saved in the repo rather than drawn on each build. To change its wording, edit `HOMEPAGE_LINES` in `scripts/og_cards.py`, then run `python3 scripts/og_cards.py --homepage`.

The bottom of each card is left empty on purpose, because X puts the site’s domain over the bottom-left corner.

To see the cards locally, build the site, then run the script. It needs Python 3 and Pillow (`pip3 install -r scripts/requirements.txt`):

```sh
bundle exec jekyll build
python3 scripts/og_cards.py
```

The cards then appear in `_site/assets/og/`. They don’t show up in `jekyll serve`, which rebuilds the site without them.

## Updating the Now page

Now updates are posts with `tags: [now]` in their front matter. The `/now/` page always shows the most recent one, and they never appear in post lists or feeds. Add a new file in `_posts/` for each update rather than editing the old one.

```yaml
---
layout: post
tags: [now]
sitemap: false
noindex: true
---
```

The last two lines keep the update’s own page out of search engines, so people find `/now/` instead.
