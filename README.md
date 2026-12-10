# The Sound of My Years

**What if my music remembers more than I do?**

*An immersive, data-driven music time capsule.*

The Sound of My Years is an interactive information-design project that explores the relationship between personal memory and recorded music-listening history. Instead of recreating a conventional yearly statistics dashboard, it invites visitors to travel through a cinematic time capsule, discover patterns in my Spotify listening behaviour, and compare what I thought I knew with what the data actually shows.

The site is desktop-only. The experience focuses on **2026**, with historical Spotify records from **2018-2026** providing context for changing listening habits, rediscovered songs, and a dedicated chapter about RAYE.

> **Status (10 December 2026):** Final version. Seven data worlds plus an opening portal and a closing tape archive, built with Svelte 5. Published via GitHub Pages from `main` after the final review.

## The idea: Liquid Memories

The visual direction, **Liquid Memories**, combines midnight-purple backgrounds, iridescent glass, lavender, magenta, pink, orange and gold highlights, bold editorial typography, delicate serif memory fragments, and carefully paced motion.

The experience begins with a question: *What if my music remembers more than I do?* As visitors scroll, a liquid-glass portal expands into an apparent tunnel. Personal assumptions emerge inside the tunnel, then give way to exploratory, data-driven music worlds.

The aesthetic takes inspiration from cinematic digital experiences and expressive music storytelling, including Spotify Wrapped, while developing an independent visual language and data narrative. Motion should reveal meaning, never replace it.

## The journey

| World | Title | Question it answers |
| --- | --- | --- |
| 01 | The Portal | Entry: what if my music remembers more than I do? |
| 02 | A day measured in music | When do I listen, and how long do songs survive? |
| 03 | Artist gravity | Which artists pull hardest, and who always shows up together? |
| 04 | The eras I never named | How did my taste change over eight years? |
| 05 | Back again | Which songs keep coming back? |
| 06 | The one who stayed | RAYE: the artist behind 16 % of my minutes |
| 07 | The rabbit hole | What do my 2026 listening sessions look like? |
| 08 | What I expected | Seven guesses, checked against the data |

At the end, the seven worlds appear as cassettes in an archive.

## Technology

| Tool | Purpose |
| --- | --- |
| Svelte 5 + JavaScript | Components, interface and interactive state |
| Vite | Local development and production builds |
| Three.js + GLSL | Liquid-glass portal rendering |
| GSAP + ScrollTrigger | Scroll-driven transitions and memory reveals |
| Tailwind CSS v4 + custom CSS | Layout, design tokens and visual styling |
| SVG | First radial chart prototype and future data visuals |
| D3.js | Installed for upcoming data-driven interactive visualisations |
| Python | Local Spotify data aggregation scripts and review checks |

## Run locally

### Requirements

- **Node.js** compatible with Vite 7: **20.19+ or 22.12+** (or a newer compatible version).
- **npm** (included with Node.js).
- A modern browser with WebGL support for the animated portal; a static fallback is available.

### Install and start

Clone the repository if it is not already on your computer:

```bash
git clone https://github.com/Annika-Ostendorp/the-sound-of-my-years.git
cd the-sound-of-my-years
```

If you already have the project open in VS Code, stay in its root folder instead of cloning it again.

Install the dependencies and launch the local development server:

```bash
npm install
npm run dev
```

Open the local address printed by Vite, usually **http://localhost:5173/**.

### Checks and production preview

```bash
npm run check     # Check Svelte components and JavaScript/TypeScript configuration
npm run build     # Generate a production build in dist/
npm run preview   # Preview the production build locally
```

Run these checks after significant code changes. The build output in `dist/` is generated and should not be committed.

#### Recommended browser

The site is designed for **desktop Safari** and is tested the same way in current **Google Chrome**. Both show all covers and play every song through the embedded Spotify player. **Firefox** (with Enhanced Tracking Protection) can block the Spotify embed and remote cover images, so some songs and covers may be missing there. For the full experience:

- use Safari or Chrome on a desktop or laptop (the site is not built for phones),
- allow audio/autoplay for the page and click *Sound on* once,
- stay logged in to Spotify in the same browser to hear full songs instead of 30-second previews.

### Common troubleshooting

- **`npm` not found:** install or update Node.js, then reopen the terminal.
- **Port already in use:** use the alternative local URL shown by Vite.
- **Blank/slow portal:** check browser WebGL support and the assets under `public/portal/`. Test in an up-to-date Chrome or Safari browser.
- **No animation:** check the system's *Reduce Motion* setting, which activates the static alternative.

## Project structure

```text
.
├── docs/            log/ (daily implementation logs), etappen/ (early build steps), audits/ (design and text audits)
├── public/          portal images, previews, RAYE concert media
├── schemas/         JSON schemas for the published data files
├── scripts/         Python: data aggregation, covers, previews, validation
├── src/
│   ├── lib/
│   │   ├── components/
│   │   │   ├── shared/      BeatScreen, ChapterMark, WorldEntrance, world.css
│   │   │   ├── worlds/      one folder per world: rhythm, gravity, eras, returning, raye, rabbit, expectation
│   │   │   ├── portal/      portal journey, world pack, exit
│   │   │   ├── site/        header, navigation, footer
│   │   │   ├── archive/     cassette archive
│   │   │   └── hardware/    shared controls, trading card, sound effects
│   │   ├── data/            reviewed JSON aggregates
│   │   └── portal/          shaders
│   ├── App.svelte
│   ├── app.css
│   └── main.js
├── .github/workflows/deploy-pages.yml
└── index.html, package.json, vite.config.js
```

## Data scripts

Raw Spotify exports stay on my computer and are never committed. Python scripts in `scripts/` turn them into the small JSON files in `src/lib/data/`:

```bash
python3 scripts/build_spark_picker.py "<path to Spotify Extended Streaming History>"
python3 scripts/build_sessions_2026.py "<path>"
python3 scripts/fetch_track_covers.py      # song covers
python3 scripts/fetch_world_images.py      # artist and album images
python3 scripts/fetch_previews.py          # 30-second previews
python3 scripts/validate_public_data.py    # check before publishing
```

The fetch scripts need internet access to Apple and Spotify.

## Deployment

`.github/workflows/deploy-pages.yml` builds the site and publishes it to GitHub Pages on every push to `main` (or manually via *Actions → Run workflow*). It stops if a data file still contains `REVIEW_REQUIRED`. In the repository settings, *Pages → Source* must be set to **GitHub Actions**.

## Project links

- **Source code:** [github.com/Annika-Ostendorp/the-sound-of-my-years](https://github.com/Annika-Ostendorp/the-sound-of-my-years) (branch `main`)
- **Live site:** https://annika-ostendorp.github.io/the-sound-of-my-years/

## Data ethics and privacy

The final website uses **Spotify Extended Streaming History** as its sole published data source. Earlier research also explored YouTube and Google Search, but these are not part of the final website.

- Original personal data exports, private spreadsheets and sensitive records must **never** be committed, even to a private repository.
- Raw data is processed separately and locally, with Python generating only the necessary reviewed aggregates.
- Audio dramas and other explicitly excluded spoken-word records are filtered according to documented rules.
- Recorded playback is evidence of **listening activity**, not proof of emotions, real-life events, or the first time I heard a song.
- Missing periods and partial-year coverage must be made clear. A first **observed** play is not necessarily a first-ever listen.
- The source material covers 2018-2026, but the semester project's main analytical focus is 2026.
- Data coverage runs from 2018-02-09 to 2026-11-17; 2026 is incomplete.

The imagery used in the portal also requires a rights review before a public website release. The GitHub repository is already public, so code and existing assets must also be reviewed.

## Design process and documentation

This is a semester project for **Information Design, Winter Semester 2026/27**. The development process is documented in an accompanying **English Design Diary** (maintained separately), covering:

1. Initial hypotheses and personal-data exploration.
2. Inspiration, visual research and the **Liquid Memories** moodboard.
3. An eight-scene storyboard and Figma wireframes/high-fidelity studies.
4. Rejected procedural Blender experiments and the successful Claude-assisted shader prototype.
5. Svelte implementation, design iterations, testing, privacy and final reflection.

The diary distinguishes **conceptual visuals**, **working prototypes**, and **verified data visualisations**. Chapter 07, *Implementation & Iteration*, records code changes, problems, solutions and screenshots as development progresses.

**Design file:** [The Sound of My Years - Information Design (Figma)](https://www.figma.com/design/u40lUNvKgNeEqdSLlo4XMx/The-Sound-of-my-Years---Information-Design?node-id=13-2)

### AI-assisted development

Claude supported the standalone Three.js/GLSL portal prototype. ChatGPT supported research, data processing, design iteration, Blender experimentation and integration into the initial Svelte application. Design choices, testing, interpretation and responsibility for the final outcome remain part of the documented student process.

---

*An independent educational project, not affiliated with or endorsed by Spotify.*