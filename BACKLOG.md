# Backlog

## Waiting for facts (from the smaltino agent)

- [ ] `/download/`: the GitHub Releases link once the first APK release exists; Play Store and App Store links.


## Before going live

- [x] The maintainer's go (2026-12-12). The PAGES_LIVE gate is removed from the workflow.
- [ ] The maintainer: Pages source "GitHub Actions" and the custom domain (the agent's token cannot change Pages).
- [ ] DNS by the maintainer (apex A/AAAA to GitHub Pages, `www` CNAME), domain verified in GitHub, Enforce
      HTTPS. `/` must keep answering 200 (it is the OAuth `client_uri` of the Android and iOS apps) and keep
      `id="inloggen"`. links.smaltino.org stays where it is.

## Done

- [x] Skeleton, home, `/calls/`, `/made/`, `/features/` (read from docs/FEATURES.md at build time), `/download/`,
      `/privacy/` (contact hello@smaltino.org), `/help/`; reviewed by smaltino, vermiculatum and musivum. 2026-12-12.
- [x] smaltino's screenshots (2026-12-12, demo account) on the home page: web in the hero (Android on narrow
      screens), and Android, iPhone and a web thread under "One core, three apps", light and dark. 2026-12-12.
