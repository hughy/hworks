---
name: demo-video
description: Record or recut a narrated or silent web or CLI demo, or check screenshots for overflow.
---

Resolve scripts from this skill. Set `PLAYWRIGHT_FROM` to a project package.json that resolves Playwright, playwright-core or @playwright/test. The scripts use installed Chrome by default. Set `PLAYWRIGHT_CHANNEL=bundled` for Playwright's browser.

For a video, follow [the recording guide](references/video.md). Screenshots need only Node and Playwright.

```sh
node scripts/shot.mjs http://localhost:3000 --path / --path /settings \
  --viewports 1280x800,390x844 --wait-for '[data-testid="app"]'
```

Each JSON line gives the screenshot path, dimensions, overflow and console errors. Check the images and any failures. See `--help` for storage, timed actions and output options.
