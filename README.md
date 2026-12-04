# Aanchal Sharma, portfolio

A single-page portfolio for Aanchal Sharma, brand and content strategist. Plain HTML, CSS, and JavaScript, with Three.js for the two 3D stages. No build step.

## Files

- `index.html`: the page markup and styles; the design tokens sit in the `:root` block at the top
- `DESIGN.md`: the design system, with every token and the component patterns
- `app.js`: page behaviour (reveals, count-ups, panel deck, project dialogs)
- `scene.js`: the two Three.js stages, built after the page has painted; the creator wall is built only when scrolled near
- `three.min.js`: Three.js r128, bundled locally
- `img/`: photos used in the page (WebP)
- `media/`: reel posters (WebP) and 8-second muted preview loops
- `vercel.json`: cache headers for the static assets and the ignored build step
- `scripts/ignore-build.sh`: skips preview builds for docs-only pushes
- `scripts/check_version.py`: fails when a change to the page does not raise the footer version
- `CLAUDE.md`: instructions Claude Code reads when working in this repository
- `Aanchal-Sharma-CV.pdf`: the CV served by the Download CV button
- `.claude/settings.json`: turns on the Cartographer plugin, which brings Rahul's shared rules and skills
- `.claude/skills/`: agent skills used only for this site
- `.claude/rules/project-rules.md`: rules that apply only to this site
- `docs/bugs.md` and `docs/roadmap.md`: known bugs and the plan

## Design system

Colours, type, spacing, radii, and motion are CSS custom properties declared once in `index.html` and documented in `DESIGN.md`. Change a value there and it reaches the whole site. The `portfolio-design-system` skill tells Claude Code to follow it.

## Run it locally

Any static file server works. With Python installed:

```
python3 -m http.server 8000
```

Then open http://localhost:8000 in a browser.

## Checks

The footer shows the site version (for example v1.0.0). Any pull request that changes what visitors see raises it: the last number for a fix, the middle for a feature, the first for a redesign. Run `python3 scripts/check_version.py` to check.

Before merging a change, run Lighthouse and an axe scan against a local server (the `webapp-testing` skill describes the Playwright setup). The site should keep accessibility, best practices, and SEO at 100 and zero axe violations, including colour contrast at WCAG AA.

## Deploy

The site is live at https://www.aanchalll.com. Vercel publishes every merge into `main` and builds a preview for other branches. Previews are skipped when a push changes only `.md` files or `docs/` (see `scripts/ignore-build.sh`, set as `ignoreCommand` in `vercel.json`); production always builds.

## Releasing a script change

`app.js` and `scene.js` are cached by browsers for an hour (`vercel.json`). When you change either file, bump the `?v=` value on its `<script>` tag in `index.html` so every visitor gets the new code on their next visit rather than after the cache expires. Images and videos are cached for a year; give a changed media file a new name.
