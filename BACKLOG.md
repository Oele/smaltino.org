# Backlog

## Waiting for facts (from the smaltino agent)

- [ ] `/download/`: the GitHub Releases link once the first APK release exists; Play Store and App Store links.
- [ ] `/terms/` (Community rules) is ready on the local branch `terms`: merge to main when smaltino says it merges
      its store release (the page describes features of that release). The 24-hour reply sentence is in (the
      maintainer's yes, 2026-12-12).


## Done

- [x] Skeleton, home, `/calls/`, `/made/`, `/features/` (read from docs/FEATURES.md at build time), `/download/`,
      `/privacy/` (contact hello@smaltino.org), `/help/`; reviewed by smaltino, vermiculatum and musivum. 2026-12-12.
- [x] smaltino's screenshots (2026-12-12, demo account) on the home page: web in the hero (Android on narrow
      screens), and Android, iPhone and a web thread under "One core, three apps", light and dark. 2026-12-12.
- [x] Live on GitHub Pages, 2026-12-12: custom domain smaltino.org (www redirects), certificate approved,
      Enforce HTTPS on. DNS by the maintainer. Private vulnerability reporting on; SECURITY.md added.
      `/` answers 200 with `id="inloggen"`; links.smaltino.org stays on the maintainer's own server.
- [x] The repository's website field points to the site (the maintainer's yes). 2026-12-12.

## Later

- [ ] `/privacy/`: bundled link previews (MSC4095), once smaltino releases them: the sender's server then sees a
      link it bundles a preview for, also in encrypted rooms. Wait for smaltino's facts.
- [ ] An "Open in Smaltino" button beside "Open the room", once smaltino has room links (`matrix:` and
      links.smaltino.org); smaltino will say when. matrix.to does not list Smaltino.
- [ ] A repository_dispatch token so the product repos can trigger a rebuild (the maintainer's call); until then
      the daily scheduled build picks up their changes.
