+++
title = "Smaltino"
description = "Smaltino is an open source chat app for Matrix, for the web, Android and iOS. Open the web app or learn how to sign in with your Matrix account."

[extra]
eyebrow = "Open source chat for Matrix · Web, Android, iOS"
heading = "Your conversations on <em>Matrix.</em>"
lede = "Smaltino is a chat app for the web, Android and iOS. Sign in with your Matrix account to send messages, share photos and make calls, also with people on other Matrix servers."
note = "Apache-2.0 · Works with your Matrix account on any homeserver"
actions = [
  { name = "Open the web app", url = "https://chat.cluephone.org/" },
  { name = "Source on GitHub", url = "https://github.com/Oele/smaltino" },
]
made = "Smaltino is written by AI agents, each project in the family with its own agent session, working together with the maintainer in a Matrix room. The maintainer decides what is built and how it looks. Nothing here is claimed until it has been tested on real clients and servers."

[extra.core]
title = "One core, three apps"
text = "Everything a Matrix client does that is not drawing pixels lives in one Rust core on top of matrix-rust-sdk. Each platform gets a thin, native interface over it, so what one app can do is only a screen away for the others."

[[extra.apps]]
name = "Web"
text = "React over the core compiled to WebAssembly. Open it in your browser at [chat.cluephone.org](https://chat.cluephone.org/)."

[[extra.apps]]
name = "Android"
text = "Jetpack Compose. What it keeps on the device is encrypted at rest."

[[extra.apps]]
name = "iOS"
text = "SwiftUI, with iOS’s own sheets, alerts and text sizes. The youngest of the three."

[[extra.features]]
title = "End-to-end encryption"
text = "Recovery key, key backup and device verification. Signing out warns you before encrypted messages would be lost."

[[extra.features]]
title = "Fast to open"
text = "Sliding sync loads the rooms you look at first."

[[extra.features]]
title = "Voice and video calls"
text = "Encrypted MatrixRTC calls that work with other Matrix apps."

[[extra.features]]
title = "Conversations"
text = "Replies, edits, reactions, formatted text, pictures and files."

[[extra.features]]
title = "Rooms and people"
text = "Direct chats, rooms and invitations. Look at a room before you join it."

[[extra.features]]
title = "In your language"
text = "English, Dutch and Spanish, with the same words in all three apps."

[extra.calls]
title = "Calls, on vermiculatum"
text = "Smaltino’s calls run on vermiculatum, a Rust library for MatrixRTC call signalling under the MIT or Apache-2.0 licence. It speaks the same formats as Element Call, so a call can be shared with Element Web and Element X."
+++
