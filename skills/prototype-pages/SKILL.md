---
name: prototype-pages
description: Compare HTML design variants with the same real data in a local gallery.
---

Render distinct approaches in separate directories under a scratch folder. Include the current view as a baseline when available. Keep private data local. Optional helpers in `assets/kit.js` and `assets/kit.css` provide filters, tabs and keyboard navigation.

Write `prototypes.json` beside the directories in display order. Paths must stay inside the folder without symlinks or overlapping directories.

```json
{"title":"Search","prototypes":[{"id":"cards","title":"Cards","approach":"Scan by image","differences":["Larger previews"],"features":["Quick comparison"],"entry":"cards/index.html","dir":"cards","baseline":false}]}
```

Run `scripts/gallery.py <out>/prototypes.json --shots <out>/shots --viewports 1280x900,390x844` from this skill. It writes `index.html` and stamps variant pages with letters. Use `--open` to open the gallery and variants in one window or `--no-stamp` to leave pages untouched. Check the screenshots for layout problems and share the gallery with the tradeoffs.
