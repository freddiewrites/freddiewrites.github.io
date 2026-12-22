---
layout: post
title: "Style Guide"
excerpt: A comprehensive guide to all styled elements available in posts.
# On the live site this post is only reachable by its direct link.
# It has no category on purpose: adding one creates a public tag page listing it.
sitemap: false
noindex: true
---

This post demonstrates all the typographic and structural elements available for writing. Use it as a reference when composing new posts.

## Headings

Headings help structure content and create a clear hierarchy. Here's how each level looks:

### Third-Level Heading

Use H3 for major subsections within an H2 section.

#### Fourth-Level Heading

H4 works well for smaller groupings of content.

##### Fifth-Level Heading

H5 is useful for minor divisions.

###### Sixth-Level Heading

H6 appears in a muted tone, useful for annotations or minor notes.

## Paragraphs and Inline Elements

Regular paragraph text uses a serif typeface optimized for reading. The line length is constrained to approximately 70 characters for comfortable reading.

You can emphasize text with *italics* or make it **bold** for stronger emphasis. Combine them for ***bold italics*** when needed. You can also use <mark>highlighted text</mark> to draw attention to key phrases.

Links like [this one](#) are bold, italic and underlined, like the details on my business card. The underline gets thicker on hover.

For technical writing, use `inline code` to reference variable names, file paths like `/usr/local/bin`, or short commands. Keyboard shortcuts can be shown as <kbd>Cmd</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd>.

Abbreviations like <abbr title="Hypertext Markup Language">HTML</abbr> show a dotted underline and reveal their meaning on hover.

You can also use <small>small text</small> for less prominent information, and subscripts for chemical formulas like H<sub>2</sub>O. Footnotes[^1] are also supported and appear at the end of the post.

## Lists

### Unordered Lists

Use unordered lists for items without a specific sequence:

- First item in the list
- Second item with more detail
- Third item containing a nested list:
  - Nested item one
  - Nested item two
  - Nested item three
- Fourth item back at the top level

### Ordered Lists

Use ordered lists when sequence matters:

1. First step in the process
2. Second step with additional context
3. Third step that includes sub-steps:
   1. Sub-step A
   2. Sub-step B
   3. Sub-step C
4. Final step to complete the process

## Blockquotes

Use blockquotes for quotations or to highlight important passages:

> Good design is as little design as possible. Less, but better, because it concentrates on the essential aspects, and the products are not burdened with non-essentials.
>
> Back to purity, back to simplicity.

Blockquotes can also include citations:

> The details are not the details. They make the design.
>
> <cite>Charles Eames</cite>

For a pull quote, add `{: .pullquote}` on the line directly after the blockquote:

> In a world where everyone wants everything in its softest, chewiest, easiest-to-swallow form, it’s an act of defiance to roll out a complete meal.
{: .pullquote}

## Code Blocks

For longer code examples, use fenced code blocks:

```css
:root {
  --card-color: #F5CB35;
  --sheet-color: #F9F7F0;
  --card-text: #1D1A10;
}

body {
  font-family: "FH Serif", Georgia, serif;
  line-height: 1.68;
  color: var(--card-text);
  background-color: var(--card-color);
}
```

Code blocks scroll horizontally when content exceeds the container width, which is useful for longer lines.

## Tables

Tables are useful for presenting structured data:

| Feature | Free Plan | Pro Plan | Enterprise |
|:--------|:---------:|:--------:|:----------:|
| Projects | 3 | Unlimited | Unlimited |
| Storage | 1 GB | 100 GB | Custom |
| Support | Community | Email | Dedicated |
| API Access | No | Yes | Yes |
| SSO | No | No | Yes |

Tables use slightly smaller text, with numerals that line up in columns and subtle row separators.

## Images

Images are centered on the page and can be wider than the text:

![A placeholder for demonstration](/assets/images/freddie-portrait.jpg)

For images with captions, use the figure element:

<figure>
  <img src="/assets/images/freddie-portrait.jpg" alt="Descriptive alt text" width="800" height="801" loading="lazy" decoding="async">
  <figcaption>A caption describing the image and providing additional context.</figcaption>
</figure>

## Horizontal Rules

Use horizontal rules to separate major sections:

---

The rule above becomes a bold italic ampersand, a clear break between sections without being too prominent.

## Definition Lists

Definition lists work well for glossaries or term explanations:

<dl>
  <dt>Typography</dt>
  <dd>The art and technique of arranging type to make written language legible, readable, and appealing when displayed.</dd>

  <dt>Kerning</dt>
  <dd>The adjustment of space between individual letter pairs in a piece of text.</dd>

  <dt>Leading</dt>
  <dd>The vertical space between lines of text, measured from baseline to baseline.</dd>
</dl>

## Footnotes

Footnotes are useful for citations, asides, or supplementary information that would interrupt the flow of the main text. They use Kramdown's footnote syntax[^2].

To create a footnote, add `[^identifier]` where you want the reference to appear, then define the footnote content elsewhere in the document with `[^identifier]: Your footnote text here`.

Footnotes can contain multiple paragraphs[^3] and are automatically numbered and collected at the end of the post.

## Combining Elements

Elements work together naturally. For example, a blockquote might contain a list:

> When writing for the web, remember these principles:
>
> 1. Keep sentences short
> 2. Use active voice
> 3. Front-load important information
> 4. Break up long paragraphs

Or a list might contain code:

- Set the card color with `--card-color: #F5CB35`
- Adjust spacing using the `--space-md` variable
- Center text with `text-align: center`

---

This style guide covers the core elements you'll use most often. The styling is designed to be readable, consistent, and visually cohesive across all content types.

[^1]: This is a simple footnote demonstrating the basic syntax.

[^2]: Kramdown is the default Markdown processor used by Jekyll. It extends standard Markdown with additional features like footnotes, tables, and definition lists.

[^3]: Footnotes can span multiple paragraphs by indenting subsequent paragraphs with four spaces.

    Like this second paragraph, which is still part of footnote 3. This is useful for longer explanatory notes or citations that require more context.
