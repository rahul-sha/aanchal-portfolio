# Bugs

Last full check-up: none yet

Known bugs and gaps in this project, newest first. The Cartographer weekly review reads this file, so the helper can answer "any open bugs?" from any project. Add bugs here, not in GitHub issues; a copy in Trilium is for safekeeping only.

The "Last full check-up" line is set by each full check-up (343 Guilty Spark); a monthly run skips the project when it is 14 days old or less.

Move a bug to "Fixed" when its fix is merged, and add one line on what fixed it.

## Open

| Found | Bug | Where | Notes |
| --- | --- | --- | --- |
| 2026-12-04 | Drafting notes are visible to visitors in the project dialogs (for example "Written from the CV..."), and one says the films play in place when they link out to YouTube | `index.html`, `<p class="note">` lines in the dialogs | Remove once Aanchal confirms the steps. Found by the shared-rules check |
| 2026-12-04 | Some process steps state specifics that may not be in her CV ("tested against three alternatives", "first six hours", "no crew", "weekly"), and the 2M Short dialog shows "2M+" and "2,000+" | `index.html`, dialogs `#proj-short`, `#proj-ugc`, `#proj-sg` | Aanchal to confirm or cut each; check the plus signs against the CV |
| 2026-12-04 | Preview videos, studio markers, and creator wall phones work only with a click, not the keyboard | `index.html`, `app.js`, `scene.js` | Needs a plan: a real play button for videos, and a list alternative for the 3D stages |
| 2026-12-04 | The CV PDF is cached for a year under a fixed name, so an updated CV would not reach returning visitors | `vercel.json` | Drop `pdf` from the year-long cache rule |
| 2026-12-04 | Colours and sizes written outside the tokens (inline `#fff`, SVG `fill="#0E0E1A"`, raw `rgba` in `.stage::after`, inline 44 px and 48 px) | `index.html` | Use tokens, and `currentColor` on the SVGs |
| 2026-12-04 | Reduced motion does not stop the `.card` pop animation or the button hover moves | `index.html`, reduced-motion block | Add them to the block |
| 2026-12-04 | Touch targets under 44 px: nav (40 px), phone CV button (36 px), contact links, and "Watch on" links; the email is plain text, not a `mailto:` link | `index.html` | Use `min-height: var(--tap)`; make the email a link |
| 2026-10-27 | The process steps in the text views for the Student Creator Program, 2M Short, Takami, and Singapore work were written from the CV and have not been checked by Aanchal | `index.html`, dialogs `#proj-ugc`, `#proj-short`, `#proj-takami`, and `#proj-sg` | A content gap, not a code bug. Aanchal to read and correct |

## Fixed

| Fixed | Bug | What fixed it |
| --- | --- | --- |
| 2026-11-02 | In the studio hero the boom mic arm floated, the lights pointed away from the creator, and the chair faced away from the desk | [#11](https://github.com/rahul-sha/aanchal-portfolio/pull/11): props aim at `HEAD`; joints built with `rod` and `legs` |
| 2026-10-27 | Visitors kept old copies of `app.js` and `scene.js` after a release | [#10](https://github.com/rahul-sha/aanchal-portfolio/pull/10): `?v=` on the script tags, bumped on each release |
| 2026-10-27 | Menu links landed in the wrong place because of the sticky panels | [#3](https://github.com/rahul-sha/aanchal-portfolio/pull/3): `app.js` scrolls in-page links itself |
| 2026-10-27 | Several colours were hard to read (ink on coral, low opacities, the nav pill) | [#3](https://github.com/rahul-sha/aanchal-portfolio/pull/3): contrast raised to WCAG AA, zero axe violations |
| 2026-10-27 | The page turned dark and hard to read when the system was in dark mode | [#3](https://github.com/rahul-sha/aanchal-portfolio/pull/3): the brand palette in every colour scheme (`color-scheme: light`) |
