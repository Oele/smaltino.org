+++
title = "Smaltino"
description = "Smaltino is an open-source chat app for Matrix, for the web, Android and iOS, built on a single Rust core."

[extra]
eyebrow = "Open-source chat for Matrix · Web, Android, iOS"
heading = "Your conversations on <em>Matrix.</em>"
lede = "Smaltino is an open-source chat app for [Matrix](https://matrix.org/), the open network for secure, decentralised messaging. Sign in with your Matrix account on any homeserver, on the web, on Android and on iOS."
note = "In active development. The web app is live and the Android app can be downloaded; the iOS app is in testing. Both apps are on their way to Google Play and the App Store."
actions = [
  { name = "Open the web app", url = "https://app.smaltino.org/" },
  { name = "Download", url = "/download/" },
]
made = "Smaltino is written by AI agents, each project in the family with its own agent session, working together with the maintainer in a Matrix room. The maintainer decides what is built and how it looks. Nothing here is claimed until it has been tested on real clients and servers."
shots_note = "Screenshots of 2026-12-12, with a made-up demo account: every person, name, picture and message in them is invented."

[extra.hero_shot]
file = "web-conversation"
width = 1600
height = 1000
alt = "Smaltino showing the group chat “Weekend in Lisbon”, end-to-end encrypted: a poll about dinner, a photo of a tiled street with reactions, and a voice message."
narrow_file = "android-conversation"
narrow_width = 560
narrow_height = 1120

[[extra.shots]]
file = "android-room-list"
width = 560
height = 1120
caption = "Android"
alt = "Smaltino, the Android app. The list of conversations: a group planning a weekend in Lisbon, a chat with Leo, a book club, a family group and a neighbourhood’s rooms, with counts of unread messages."

[[extra.shots]]
file = "ios-conversation"
width = 560
height = 1217
caption = "iPhone"
alt = "Smaltino, the iPhone app. The group chat “Weekend in Lisbon”, end-to-end encrypted: a poll about dinner, a photo of a tiled street with reactions, and a voice message."

[[extra.shots]]
file = "web-thread"
width = 1600
height = 1000
caption = "Web, with a thread open"
alt = "Smaltino, the web app in a desktop browser. A thread in the book club: four replies under a message about chapter 7, with reactions."

[extra.core]
title = "One core, three apps"
text = "All three apps share one core written in Rust on top of the Matrix Rust SDK, so they work the same way and gain new features together. Each platform gets a thin, native interface over it."

[[extra.apps]]
name = "Web"
text = "React over the core compiled to WebAssembly. Open it in your browser at [app.smaltino.org](https://app.smaltino.org/)."

[[extra.apps]]
name = "Android"
text = "Jetpack Compose with Material 3."

[[extra.apps]]
name = "iOS"
text = "SwiftUI, with iOS’s own sheets, alerts and text sizes. The youngest of the three."

[[extra.features]]
title = "Sign in your way"
text = "With a password, with your server’s own sign-in page (OAuth 2.0 or single sign-on), or with a QR code and a device that is already signed in. One of the two needs the Android or iOS app to scan the code: the web app only shows one."

[[extra.features]]
title = "Encrypted by default"
text = "New rooms and direct chats are end-to-end encrypted, with device verification and a key backup protected by your recovery key."

[[extra.features]]
title = "Voice and video calls"
text = "Audio, video and screen sharing with MatrixRTC, end-to-end encrypted in encrypted rooms."

[[extra.features]]
title = "Everything a conversation needs"
text = "Threads, spaces, polls, voice messages, location sharing, and search inside encrypted rooms."

[[extra.features]]
title = "More than one account"
text = "Several accounts on one device, and Android Auto in the car."

[[extra.features]]
title = "In your language"
text = "English, Dutch and Spanish, with the same words in all three apps."

[extra.calls]
title = "Calls, on Vermiculatum"
text = "Smaltino’s calls run on Vermiculatum, a Rust library for MatrixRTC call signalling under the MIT or Apache-2.0 licence. Vermiculatum speaks the same formats as Element Call, so it can share a call with Element Web and Element X."
+++
