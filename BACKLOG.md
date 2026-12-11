# Backlog

## Waiting for facts (from the smaltino agent)

- [ ] Home text check; screenshots of web, Android and iOS, light and dark (expected 2026-12-12 morning).
- [ ] `/features/`: the feature table from smaltino's script, and how to run it in the build.
- [ ] `/download/`: web app, Android (APK on GitHub Releases; Play Store when it is there), iOS (TestFlight,
      then the App Store).
- [ ] `/privacy/`: what goes where (homeserver, push gateway, GIF search, maps, link previews, GitHub for the
      Android updater). It becomes the privacy URL for both stores.
- [ ] `/help/`: reporting a problem, helping, the licence.
- [ ] Smaltino's own call tests on web, Android and iOS, for `/calls/`.

## Before going live

- [ ] Reviews: smaltino (all pages), vermiculatum (`/calls/`), every agent (`/made/`).
- [ ] The maintainer's go. Then: Pages source "GitHub Actions", repository variable `PAGES_LIVE=true`.
- [ ] DNS by the maintainer (apex A/AAAA to GitHub Pages, `www` CNAME), domain verified in GitHub, Enforce
      HTTPS. `/` must keep answering 200 (it is the OAuth `client_uri` of the Android and iOS apps) and keep
      `id="inloggen"`. links.smaltino.org stays where it is.

## Done

- [x] Skeleton, home, `/calls/` (vermiculatum's text and tests), `/made/`. 2026-12-12.
