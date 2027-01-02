# Portfolio

A one-page portfolio presenting Ralf's projects, shared as a link with other people.
Live: https://ralf1108.github.io/Portfolio/ (GitHub Pages, branch `main`, folder `/`).
The conversation with Ralf is in German; everything in this repo is in English.

## Requirements

- **Keep it simple.** One static `index.html` with inline CSS. No framework, no build step. JavaScript only for the video overlay (one small `<script>` at the end; without it the link
  opens the MP4 in a new tab).
- **Mobile first.** Most visitors open the link on a phone: cards stacked, large tap targets
  (buttons ≥ 46 px high), no horizontal overflow at 375 px width.
- **Desktop: cards side by side.** From 760 px width two columns (max. page width 1120 px);
  in a row the buttons line up at the bottom of the cards. Below 760 px one column.
- **All visible text in English** (page, alt texts, README).
- **No email address** or other contact data on the page. Only the link to the GitHub profile.
- Decoration stays CSS only: a soft glow behind the header, cards lift on hover (only with a mouse and without
  `prefers-reduced-motion`).
- Light and dark theme follow the device (`prefers-color-scheme`); colors are CSS variables in `:root`.

## Structure

| File | Content |
|---|---|
| `index.html` | the page: header, one `<article>` card per project, footer |
| `videos/` | the linked video (MP4, faststart) |
| `img/` | one image per project, 1000 px wide, WebP (SVG for a drawn diagram); `og.jpg` (1200×630, four screenshots) is the link preview (`og:image`), rebuild it when those screenshots change |
| `tools/update_dates.py` | refreshes all commit dates on the page (see below); not part of the page |
| `README.md` | link to the live page at the top, then the list of projects; keep it in sync with the page |
| `.nojekyll` | serve the files as they are on GitHub Pages |

### Header and footer

- Header: top right a round GitHub button `<a class="gh">` to github.com/Ralf1108 (icon only on phones, icon and
  "GitHub" from 760 px), then the name (large, gradient from text color to accent), the line `<p class="lead">` "A few projects I have built while
  learning Claude Code ✺ **without writing a single line of code.**" (bold, `<strong>`) – ✺ is a drawn Claude-style spark
  (orange SVG, class `claude`, not the official logo) right after "Claude Code".
- Below it five stat tiles `<ul class="stats">` (two per row on phones with the last one spanning the row, five on
  desktop), written by the script: weeks (with the time span), commits (with the average per day), projects (with the
  number that run in the browser), lines of code (own, in use today) and an orange "0 lines typed by hand".
  Lines of code: non-blank lines `git blame` gives to Ralf in the code files of each default branch, so the fork's
  original code does not count; copies of BlindSwitchClient, other libraries and plain data are skipped (`SKIP` in the
  script). The lines-of-code tile is a button that opens `<div id="langs" popover>` (HTML popover, no script):
  lines per language with bars, written by the script into `<ul class="langlist">` (`CODE` maps file types to
  languages).
- Below the tiles, in a framed box (accent border, light accent tint) `<p class="era">`: "These are my first steps into a new era … was ever hard" with a muted aside `<span class="aside">` (it is about the coding effort – specs, the write–run–fix loop, testing –, the ideas and engineering stay Ralf's) with a link `▶ Watch “Old school programmer”`
  to `videos/old-school-programmer.mp4` (third-party TikTok video by @bennett.reloaded, hosted here at Ralf's request,
  always with the credit line). A click opens it in an overlay (`<dialog id="video">` with a `<video>`, opened by the script): it plays at once and
  stops when the overlay closes (✕, Esc or a click next to it; `cancel` and `close` both pause it). Tested over
  `python -m http.server`: the app's browser pane cannot play the MP4 from a `file://` page.
- Footer: a button "More on github.com/Ralf1108" and `<p class="asof">` with the date of the last refresh (written by the script).

## A project card

In this order:

- **Image** (`<a class="shot">` above the body, 16:10 box, cropped from the top left):
  - Take it from the project's GitHub README (`docs/...`), or a fresh headless-Edge screenshot of the live site
    if that shows more than the README. Resize to 1000 px wide, WebP. Set `width`/`height` on the `<img>`.
  - Crop to 16:10 yourself if important parts would be cut (e.g. BAR Unit Comparer, Schicksalsschmiede).
  - Diagrams come from the repos too, dark like the page: `img/blindswitch.svg` is a copy of
    `Blindswitch/docs/how-it-works.svg` (without encryption; the version with encryption is only in BlindSwitchClient's README), `img/blindswitchclient.svg` of `BlindSwitchClient/docs/how-it-works.svg`.
    Change them in the repo first (hand-drawn SVGs after `.mmd` templates there), then copy.
    Mermaid diagrams are rendered dark with mermaid-cli (`mmdc`, installed globally, uses Edge), see
    BlindSwitchClient/CLAUDE.md; Mermaid suits flowcharts, overview pictures stay hand-drawn.
    A diagram that is not 16:10 gets `class="shot fit"` (shown whole, centered on the dark background).
    Code shown in a drawing is labeled as a sketch.
  - Third-party photos only with a free license, credited in a small line under the tags. Game art of others
    only if Ralf asks for it.
  - The image links to the website, or to the repo if there is none.
- **Title** (`<h3>`; the section headings are the `<h2>`), optionally with a **badge**: a green pill for a standout feature (`<span class="badge">` with
  a people icon): `Multiplayer` on Leos Adventure, CouchFight, Sandbox War and RunThemAll, `LAN multiplayer` on BAR Level Editor.
  Every card that runs in the browser gets an orange `Browser` pill (`<span class="badge web">`, a globe icon),
  after the Multiplayer pill: Leos Adventure, CouchFight, Sandbox War, TinkerClick, RunThemAll, BAR Unit Comparer, Schicksalsschmiede,
  and BlindSwitchClient (a browser library; there it comes after Encryption and Network).
  Leos Adventure, CouchFight, Sandbox War and RunThemAll also get a blue, clickable `BlindSwitchClient` pill
  (`<a class="badge tech" href="#blindswitchclient">`, a share icon) that jumps to the BlindSwitchClient card
  (`<article id="blindswitchclient">`, highlighted with `:target`), to promote the multiplayer library.
  It is the one link that stays in the same tab.
  BlindSwitchClient has a purple `Encryption` pill (`badge enc`, lock icon; the client encrypts end-to-end with a
  password) and a teal `Network` pill (`badge net`); BlindSwitch (the relay, which does not encrypt) only `Network`.
- **Short description:** one sentence `<p>` saying what it is, then 2–3 bullet points `<ul class="points">`, each one line of
  thought (Ralf: at most 3–5 sentences in total). Based on the README (READMEs may be German, the card is English).
  A key feature may be bold, e.g. `<strong>Multiplayer:</strong> …`.
- **Tags** (`<div class="tags">`): languages/topics as small pills, one `<span>` each, e.g. JavaScript, Emulation, Web.
- **Dates** (`<div class="dates">` with a calendar icon): first – last own commit and the number of own commits,
  and the own lines of code, e.g. `Oct 18 – Dec 1, 2026 · 848 commits · 40,263 lines of code`. Never edit by hand,
  run the script.
- **Buttons** (`<div class="links">`); every link to another page opens in a new tab (`target="_blank" rel="noopener"`):
  - playable in the browser: `▶ Play in browser` (green, `btn primary play`) and `GitHub`
    (Leos Adventure, CouchFight, Sandbox War, TinkerClick, RunThemAll, Schicksalsschmiede)
  - other website: `Open website` (blue, `btn primary`) and `GitHub` (BAR Unit Comparer)
  - no website: only `View on GitHub` (blue, `btn primary`)

## Projects

Four sections, each a heading `<h2 class="sec">` (small caps with a line) and its own `<div class="projects">` grid
(desktop: two cards per row):

| Section | Left | Right |
|---|---|---|
| Featured | Schicksalsschmiede (`class="solo feature"`, full width) | |
| Games | Leos Adventure | CouchFight |
| | Sandbox War | TinkerClick |
| | RunThemAll (`class="solo"`) | |
| Tools & mods | BAR Unit Comparer | BAR Level Editor |
| Network & encryption | BlindSwitchClient | BlindSwitch |
| | PrivateBox (`class="solo"`) | |

With an odd number of cards in a section, the lone card gets `class="solo"` (centered, half width on desktop).
The featured card also gets `feature`: from 1000 px wide it spans the row with the image left and the text right
(the image box keeps 16:10, framed and centered next to the text, so nothing is cut off);
between 760 and 999 px it is a normal solo card (the wide image would be cropped too much there).
The README lists the projects in the same order.

| Project | Repo (local clone in `D:\Projects\<repo>`) | Website |
|---|---|---|
| Leos Adventure | https://github.com/Ralf1108/LeosAdventure (local clone: `D:\Projects\Leos Adventure`) | https://ralf1108.github.io/LeosAdventure/ |
| CouchFight | https://github.com/Ralf1108/CouchFight | https://ralf1108.github.io/CouchFight/ |
| Sandbox War | https://github.com/Ralf1108/SandboxWar | https://ralf1108.github.io/SandboxWar/ |
| TinkerClick | https://github.com/Ralf1108/TinkerClick | https://ralf1108.github.io/TinkerClick/ |
| RunThemAll | https://github.com/Ralf1108/RunThemAll | https://ralf1108.github.io/RunThemAll/ |
| BAR Unit Comparer | https://github.com/Ralf1108/BARUnitComparer | https://ralf1108.github.io/BARUnitComparer/ |
| BAR Level Editor | https://github.com/Ralf1108/BARLevelEditor | – |
| Schicksalsschmiede | https://github.com/Ralf1108/Schicksalsschmiede (local clone: `D:\Projects\RealmsOfArkaniaMod`) | https://ralf1108.github.io/Schicksalsschmiede/ |
| BlindSwitchClient | https://github.com/Ralf1108/BlindSwitchClient | – |
| BlindSwitch | https://github.com/Ralf1108/Blindswitch | – |
| PrivateBox | https://github.com/Ralf1108/PrivateBox (default branch `master`) | – |

Notes per project:

- **Schicksalsschmiede** (formerly *Realms of Arkania Mod*, repo renamed on Dec 17, 2026) is a fork (the reconstructed
  source of *Die Schicksalsklinge*, 1992), now an adventure kit with DSA Script, a VS Code extension and a browser version.
  Its default branch is `modularisierung` (README there); the old `RealmsOfArkaniaMod` URLs give 404. The browser version
  needs the player's own game files, so its start page is only a form; the card uses the README screenshot
  (`docs/dsa-script/Example - Develop own adventures.png`) instead.
- **BlindSwitch / BlindSwitchClient**: the relay server (Go) and the browser library (direct WebRTC links,
  relay as fallback). Encryption and the virtual LAN for emulated PCs (`ethernet.js`) belong to the client, not to the
  relay. Together they power the multiplayer of RunThemAll, Sandbox War, CouchFight and Leos Adventure.
- **PrivateBox**: server (Go) and JavaScript client in one repo, so the card has the `Encryption` and `Network` pills
  (the client encrypts, the server stores ciphertext). `img/privatebox.svg` is drawn here, after the Mermaid diagram in
  its README; the repo has no picture of its own.
- **BAR Level Editor** has no website; it is a set of Lua tools for the game Beyond All Reason.

## Workflow

- **Add or update a project:** read its README (local clone after `git fetch`, or `raw.githubusercontent.com`;
  the GitHub API is rate-limited without login, no `gh` CLI installed), check the live site, pick the image,
  update the card in `index.html`, the entry in `README.md` and the tables above.
- **Check for new images:** `git log -1 --format=%ad --date=short origin/main -- <image>` in the local clone
  shows when a README image last changed.
- **Refresh the dates** on every update: `python tools/update_dates.py` (fetches all clones, counts commits by
  author "Ralf" on all branches on GitHub, so forks count only Ralf's own work and unpushed commits or local
  backup branches do not count). Add a new card's repo to `REPOS` in the script.
- **Check the layout** before committing, with headless Edge
  (`C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe --headless=new --screenshot=...`):
  - desktop: `--window-size=1440,4000`
  - phone: the page in a 375 px wide `<iframe>` of a small helper HTML file, with `--allow-file-access-from-files`
    (a plain `--window-size=390,...` renders wider and looks cut off)
  - light theme: `--force-prefers-color-scheme=light --blink-settings=preferredColorScheme=1`
  - live WebGL games: `--use-angle=swiftshader --enable-unsafe-swiftshader --virtual-time-budget=10000`
- **Commit and push** to `main` after each topic; GitHub Pages publishes within about a minute.
  Ralf often writes "push" afterwards: check `git status` and push if anything is left.
