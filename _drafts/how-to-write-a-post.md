---
title: How to write a post
description: Optional one-liner for search results and link previews. Defaults to the first paragraph.
---

This file is a template. Drafts in `_drafts/` are never published.

To publish a post:

1. Copy this file into `_posts/` and name it `YYYY-MM-DD-short-slug.md`,
   for example `_posts/2026-12-02-clickable-gemara.md`. The date in the name is the post's date.
2. Change the `title` above (and `description`, or delete that line).
3. Write in Markdown and push to `main`. GitHub Pages builds it in about a minute.

It shows up at `/thoughts/2026/12/02/short-slug/` and at the top of `/thoughts/`.

The title is optional. Leave it out and the file name becomes the title (`short-slug` → "Short Slug"). Short is fine; a thought can be two lines.

## Things that work

Headings, *italics*, **bold**, [links](https://example.com), lists, and quotes:

> A quote looks like this.

Code inline, like `three.js`, or in blocks:

```js
const answer = 42;
```

Images go in `items/` and are linked with an absolute path:

![Alt text describing the image](/items/1.png)
