# Portfolio

A one-page portfolio presenting Ralf's projects, shared as a link with other people.
Live: https://ralf1108.github.io/Portfolio/ (GitHub Pages, branch `main`, folder `/`).

## Requirements

- **Keep it simple.** One static `index.html` with inline CSS. No framework, no build step, no JavaScript.
- **Mobile first.** Most visitors open the link on a phone: cards stacked, large tap targets
  (buttons ≥ 46 px high), no horizontal overflow at 375 px width.
- **Desktop: cards side by side.** From 760 px width two columns (max. page width 1120 px);
  in a row the buttons line up at the bottom of the cards. Below 760 px one column.
- **All visible text in English** (page, alt texts, README). The conversation with Ralf is in German.
- **No email address** or other contact data on the page. Only the link to the GitHub profile.
- Light and dark theme follow the device (`prefers-color-scheme`).

## Structure

| File | Content |
|---|---|
| `index.html` | the page: header (name, one line, with a drawn Claude-style spark after "Claude Code"), one `<article>` card per project, footer with GitHub profile link |
| `img/` | one image per project, ~1000 px wide, WebP (or SVG for a drawn diagram) |
| `README.md` | link to the live page at the top, plus the list of projects; keep it in sync with the page |
| `.nojekyll` | serve the files as they are on GitHub Pages |

## A project card

- **Screenshot**: taken from the project's GitHub README (`docs/...`) or, if the live site has changed since,
  a fresh headless-Edge screenshot of the live site, resized to 1000 px wide and
  converted to WebP. If the repo has no screenshot (e.g. a server), draw a simple SVG in the
  page's colors based on the README's diagram. Set `width`/`height` on the `<img>`.
  The image links to the website, or to the repo if there is none.
  Third-party photos only with a free license, credited in a small line under the tags.
- **Title**, then **2–3 sentences** describing what it is, based on the README.
- **Tags**: languages/topics, e.g. `JavaScript · Emulation · Web`.
- **Dates** under the tags: first and last own commit and the number of own commits
  (`<div class="dates">`), e.g. `Oct 18 – Dec 1, 2026 · 848 commits`. Taken from the local clones in `D:\Projects\<repo>`
  after `git fetch --all`: `git log --all --author=Ralf --format=%ad --date=short` (own commits only, RealmsOfArkaniaMod is a fork).
  Refresh all cards, the "as of" date in the footer and the header line `<p class="span">` (earliest first commit,
  latest last commit, sum of commits, number of projects) whenever the page is updated.
- **Badge** (optional): a green pill next to the title for a standout feature, e.g. `Multiplayer` on Sandbox War, RunThemAll and CouchFight,
  `LAN multiplayer` on BAR Level Editor
  (`<span class="badge">` with a small icon).
- **Buttons**: `Open website` (primary) and `GitHub` if there is a website;
  otherwise only `View on GitHub` (primary).
  Everything playable (Sandbox War, TinkerClick, CouchFight, RunThemAll, Realms of Arkania Mod) say `▶ Play in browser` (green, class `play`) instead of `Open website`.

## Projects

In this order on the page (desktop: two per row), games first: CouchFight | Sandbox War, TinkerClick | RunThemAll,
BAR Unit Comparer | BAR Level Editor, Realms of Arkania Mod (alone, centered), BlindSwitch | BlindSwitchClient.
With an odd number of cards, the lone card gets `class="solo"` (centered, half width on desktop).

| Project | Repo | Website |
|---|---|---|
| CouchFight | https://github.com/Ralf1108/CouchFight | https://ralf1108.github.io/CouchFight/ |
| Sandbox War | https://github.com/Ralf1108/SandboxWar | https://ralf1108.github.io/SandboxWar/ |
| TinkerClick | https://github.com/Ralf1108/TinkerClick | https://ralf1108.github.io/TinkerClick/ |
| RunThemAll | https://github.com/Ralf1108/RunThemAll | https://ralf1108.github.io/RunThemAll/ |
| BAR Unit Comparer | https://github.com/Ralf1108/BARUnitComparer | https://ralf1108.github.io/BARUnitComparer/ |
| BAR Level Editor | https://github.com/Ralf1108/BARLevelEditor | – |
| Realms of Arkania Mod | https://github.com/Ralf1108/RealmsOfArkaniaMod (link to branch `modularisierung`, the adventure project) | https://ralf1108.github.io/RealmsOfArkaniaMod/ |
| BlindSwitch | https://github.com/Ralf1108/Blindswitch | – |
| BlindSwitchClient | https://github.com/Ralf1108/BlindSwitchClient | – |

## Workflow

- Adding a project: read its README (GitHub API, no `gh` CLI installed), pick a screenshot, add a
  card to `index.html`, an entry to `README.md` and a row to the table above.
- Check the desktop layout (`--window-size=1440,1500`) and the phone layout before committing.
  Phone: Edge headless with the page in a 375 px wide iframe
  (a plain `--window-size=390,...` renders wider than 390 px and looks cut off).
- Commit and push to `main`; GitHub Pages publishes within about a minute.
