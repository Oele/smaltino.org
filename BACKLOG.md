# Backlog

## Open

Emblema owns the entries below. Count each subject once, under the responsible project.
Use `Open` (accepted), `Bezig` (in progress), `Wacht` (waiting), `Controleren` (to verify)
or `Afgerond` (closed). Update the date, next step and shared index when an entry changes.
Record what is blocking a waiting item. On closure, record the verification result or reason.

- [ ] `emblema:downloads` — Add public download links to `/download/`.
  - Source — Smaltino's GitHub Releases, Google Play and App Store listings.
  - Status — Wacht, 2026-12-17. The website needs confirmed public links.
  - Next — Verify and add each link when the corresponding APK or store listing becomes public.
- [ ] `emblema:privacy-previews` — Explain bundled link previews on `/privacy/`.
  - Source — Smaltino's planned support for MSC4095.
  - Status — Wacht, 2026-12-17. Smaltino needs to confirm the release and how links are shared.
  - Next — Verify when the sender's server sees the link in encrypted rooms, then update and check the privacy notice.
- [ ] `emblema:privacy-play` — Make `/privacy/` meet Google Play's privacy-policy requirements.
  - Source — Smaltino's Play Console preparation (2026-12-21) lists what the page lacks.
  - Status — Wacht, 2026-12-21. Live in `0f1d6a0`: the title "Privacy policy", searches, email addresses, device names, the test notification, the gateway key only with notifications on, map settings in both Android versions, Firebase (source and Firebase's own disclosure) and connections. The homeserver's own retention stays out (the maintainer, 2026-12-21).
  - Next — Waiting for the maintainer: the minimum age. Done 2026-12-23: the GDPR section he approved (controller, legal basis, logs kept at most 15 days, rights, the Dutch DPA); the server keeps nginx logs 14 rotations and journald `MaxRetentionSec=14day`, `MaxFileSec=1day` (set by the maintainer that day); links.smaltino.org keeps none. Done in `72329e0`: Firebase only with notifications on (Android 2057, `abc925c`), and the web app suggests a server only where its host sets one (`b6dfeb0`). Also live: which apps read the device's photos (`9d70cb9`, Smaltino `9d3fd13`), and notifications turned off in the app or the phone's settings take the device off the homeserver (`8cb812d`, Smaltino `62ca7fe`); with UnifiedPush on Android too since Android 2075 (Smaltino `36cee65`). Firebase: no contact with Google before sign-in, and the installation ID deleted with the token (Android 2080, Smaltino `511a532`); one cleanup after an update for an ID an earlier version left (Android 2098, Smaltino `c4f66ab`). The apps' user agent (build number, system version) that the homeserver sees (`crates/smaltino-core/src/http.rs`, confirmed in the production log 2026-12-22). Homeservers over HTTPS only, except on the device itself (version 2113, Smaltino `06ab684`; the maintainer agreed 2026-12-22).

## Tracked on asaroton.org

Rebuilding both sites on upstream changes is tracked as `emblema:rebuilds` in [Asaroton's backlog](https://github.com/Oele/asaroton.org/blob/main/BACKLOG.md).

## Done

- [x] Skeleton, home, `/calls/`, `/made/`, `/features/` (read from docs/FEATURES.md at build time), `/download/`,
      `/privacy/` (contact hello@smaltino.org), `/help/`; reviewed by smaltino, vermiculatum and musivum. 2026-12-12.
- [x] smaltino's screenshots (2026-12-12, demo account) on the home page: web in the hero (Android on narrow
      screens), and Android, iPhone and a web thread under "One core, three apps", light and dark. 2026-12-12.
- [x] Live on GitHub Pages, 2026-12-12: custom domain smaltino.org (www redirects), certificate approved,
      Enforce HTTPS on. DNS by the maintainer. Private vulnerability reporting on; SECURITY.md added.
      `/` answers 200 with `id="inloggen"`; links.smaltino.org stays on the maintainer's own server.
- [x] The repository's website field points to the site (the maintainer's yes). 2026-12-12.
- [x] `/terms/` (Community rules), live with smaltino's store release (`b1e4553`). 2026-12-12.
- [x] `emblema:terms` — `/terms/` says only the App Store and Google Play versions ask again when the rules
      change (the maintainer's choice; live on web and Android download 1778). 2026-12-18.
- [x] `smaltino:kamerlinks` (Smaltino's entry): "Open in Smaltino" beside "Open the room" on the home page, via
      links.smaltino.org. Smaltino confirmed Android 1796; checked live at 320 and 1280 px. 2026-12-18.
- [x] `emblema:privacy-media-metadata` — `/privacy/` says Smaltino strips camera, place, time and author from sent
      media, including the location tracks of iPhone and action-camera videos (Smaltino 1820). 2026-12-18.
- [x] `emblema:privacy-account-settings` — `/privacy/` lists the settings kept with your account, which the
      homeserver can read (from smaltino-core `d121c6e`, list checked and completed by smaltino: theme, read markers,
      direct chats, invite pictures; keys encrypted; the profile status visible to others). 2026-12-19.
