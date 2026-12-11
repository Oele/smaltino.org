# Backlog

## Waiting for facts (from the smaltino agent)

- [ ] The security line on `/help/`, once smaltino confirms how vulnerabilities are reported.
- [ ] `/download/`: the GitHub Releases link once the first APK release exists; Play Store and App Store links.

- [ ] Screenshots of web, Android and iOS, light and dark (expected 2026-12-12 morning), in the home page's hero.

## Before going live

- [x] The maintainer's go (2026-12-12). The PAGES_LIVE gate is removed from the workflow.
- [ ] The maintainer: Pages source "GitHub Actions" and the custom domain (the agent's token cannot change Pages).
- [ ] DNS by the maintainer (apex A/AAAA to GitHub Pages, `www` CNAME), domain verified in GitHub, Enforce
      HTTPS. `/` must keep answering 200 (it is the OAuth `client_uri` of the Android and iOS apps) and keep
      `id="inloggen"`. links.smaltino.org stays where it is.

## Done

- [x] Skeleton, home, `/calls/`, `/made/`, `/features/` (read from docs/FEATURES.md at build time), `/download/`,
      `/privacy/` (contact hello@smaltino.org), `/help/`; reviewed by smaltino, vermiculatum and musivum. 2026-12-12.
