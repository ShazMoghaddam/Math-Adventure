<a href="https://shazmoghaddam.github.io/Math-Adventure/"><img src="assets/readme/banner.png" alt="Math Adventure. Help Benny the bunny hop home with maths. Ages 4 to 11. Free on Google Play and in your browser." width="100%"></a>

[![Check](https://github.com/ShazMoghaddam/Math-Adventure/actions/workflows/check.yml/badge.svg)](https://github.com/ShazMoghaddam/Math-Adventure/actions/workflows/check.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-22a55a)](LICENSE)
[![Google Play](https://img.shields.io/badge/Google_Play-free-34A853?logo=googleplay&logoColor=white)](https://play.google.com/store/apps/details?id=com.shazmoghaddam.mathadventure)
[![Play in browser](https://img.shields.io/badge/play-in_browser-fbbc04)](https://shazmoghaddam.github.io/Math-Adventure/)

# Math Adventure

Help Benny the bunny hop home by solving maths puzzles. A maths game for children aged 4 to 11, with six worlds that grow from counting to division. It's free, with no ads, no accounts and no data collected.

<a href="https://play.google.com/store/apps/details?id=com.shazmoghaddam.mathadventure"><img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" alt="Get it on Google Play" height="80"></a>

**[Play in your browser →](https://shazmoghaddam.github.io/Math-Adventure/)**

## Worlds

| World | Topic | Ages |
| --- | --- | --- |
| Clover Meadow | Counting and subitising | 4 to 6 |
| Sunflower Fields | Addition | 5 to 7 |
| Autumn Forest | Subtraction | 6 to 8 |
| Crystal Peak | Mixed and place value | 7 to 9 |
| Number Mountain | Times tables | 8 to 10 |
| River Divide | Division | 9 to 11 |

Each round has 5 questions, and every world has its own badge to collect. An optional Time Trial mode adds extra challenge.

## Features

- **Adaptive difficulty:** questions get harder or easier depending on how the player is doing
- **Lots of question types:** dice patterns, number lines, arrays, word problems, missing numbers, estimation, fact families, place value, and division with remainders
- **Streaks:** build combos for score multipliers and Benny animations
- **Review mode:** see the questions you missed after each level
- **Trophy room:** collect badges and carrots across sessions
- **Works offline** and installs like an app on any phone or tablet
- **Accessible:** screen reader announcements, ARIA live regions and reduced-motion support

## How it's built

Plain HTML, CSS and JavaScript with no build step. It's a Progressive Web App (PWA), packaged for Google Play with [PWABuilder](https://www.pwabuilder.com/).

| File | What it does |
| --- | --- |
| `index.html` | Page layout and screens |
| `script.js` | All game logic |
| `style.css` | All styles |
| `manifest.json` | App name, colours and icons for installing |
| `sw.js` | Service worker that caches the game for offline play |
| `icons/` | App icons from 72 to 512 px |
| `privacy-policy.html` | Privacy policy, linked from the Play Store listing |
| `store/`, `docs/` | Google Play feature graphic and launch checklist |

Progress is saved in `localStorage` on the player's device only.

## Run it locally

The service worker needs a local server, so `index.html` won't fully work if you open it straight from disk.

```bash
git clone https://github.com/ShazMoghaddam/Math-Adventure.git
cd Math-Adventure
python3 -m http.server 8080
```

Then open <http://localhost:8080>.

**Releasing an update:** change `CACHE_VERSION` in `sw.js` (for example `math-adventure-v3`) so returning players get the new version instead of the cached one.

**Renaming the repo:** `start_url` in `manifest.json` includes `/Math-Adventure/`, so update it to match the new name.

## Roadmap

- iOS App Store release (via Capacitor)
- Spanish and French translations
- A progress dashboard for parents and teachers

## Privacy

Math Adventure collects nothing. There are no accounts, analytics, ads or tracking, and progress never leaves the device. See the [privacy policy](https://shazmoghaddam.github.io/Math-Adventure/privacy-policy.html).

## Licence

[MIT](LICENSE). See [CHANGELOG.md](CHANGELOG.md) for what's changed.

---

Created by **Shaz Moghaddam** · London\
[Website](https://shazmoghaddam.github.io/) · [LinkedIn](https://www.linkedin.com/in/shazmoghaddam/)
