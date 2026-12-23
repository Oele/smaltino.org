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
- [ ] `emblema:updates-github` — `/privacy/` and `/download/` when the Android app's own updates come from GitHub Releases.
  - Source — Smaltino's plan of 2026-12-12, taken up again on 2026-12-23.
  - Status — Wacht, 2026-12-23. `/privacy/` announces the move already; Smaltino will send the commit and the addresses.
  - Next — Before it goes live, verify in the source what GitHub sees, then rewrite "Updates on Android".
- [ ] `emblema:privacy-previews` — Explain bundled link previews on `/privacy/`.
  - Source — Smaltino's planned support for MSC4095.
  - Status — Wacht, 2026-12-17. Smaltino needs to confirm the release and how links are shared.
  - Next — Verify when the sender's server sees the link in encrypted rooms, then update and check the privacy notice.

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
- [x] `emblema:privacy-play` — `/privacy/` meets Google Play's privacy-policy requirements (Smaltino's Play
      Console list of 2026-12-21): title "Privacy policy"; what goes to the homeserver (email addresses, device names,
      searches, IP address and the apps' user agent); push, Firebase (only after sign-in with notifications on;
      token and installation ID deleted when they go off), UnifiedPush, test notification; maps; photos; HTTPS only;
      the minimum age, 16; and the GDPR section (controller, legal basis, logs at most 15 days: nginx 14 rotations,
      journald 14 days with `MaxFileSec=1day`, set by the maintainer; rights; the Dutch DPA). Each point checked in
      Smaltino's source; the homeserver's own retention stays out (the maintainer). Verified live 3/3. 2026-12-23.
- [x] `emblema:play-videos` — The four Play Console videos for Smaltino's foreground services (camera and
      microphone, media playback, media projection, location) at `/play/<name>.mp4`, unlinked, kept out of search by
      `robots.txt`. Recorded by smaltino with demo accounts; frames every 2.5 s and at each scene change checked for server addresses,
      ports and real names before publishing; metadata stripped. 2026-12-23.
