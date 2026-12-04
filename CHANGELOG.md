# Changelog

All notable changes to this project are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [1.0.1] - 2026-12-04

### Fixed
- Offline play: the service worker now finds the app icons, which were listed under `icons/` but sat in the root. Before this, it never finished installing.
- Installing from the browser: the icons are now where `manifest.json` expects them, and the missing 384 px size has been added.

### Changed
- New README with a banner, the six worlds, features and how it's built. Ages are now given as 4 to 11 everywhere, matching the worlds.
- Google Play feature graphic moved to `store/` and the launch checklist to `docs/`.

### Added
- CI check for links and app files, a social preview image, Dependabot for GitHub Actions and this changelog.

## [1.0.0] - 2026-10-26

### Added
- First public release: six worlds from counting to division, adaptive difficulty, Time Trial, review mode, trophy room and offline play.

[1.0.1]: https://github.com/ShazMoghaddam/Math-Adventure/releases/tag/v1.0.1
[1.0.0]: https://github.com/ShazMoghaddam/Math-Adventure/releases/tag/v1.0.0
