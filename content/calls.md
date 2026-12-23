+++
title = "Calls"
description = "Smaltino's voice and video calls run on Vermiculatum, a Rust library for MatrixRTC, and share calls with Element X (tested 2026-12-11)."

[extra]
eyebrow = "Voice and video calls"
lede = "End-to-end encrypted calls with MatrixRTC, whose core has been part of the Matrix specification since version 1.20."
+++

Calls in Smaltino are handled by **Vermiculatum**, a Rust library for MatrixRTC, which Matrix uses for voice and video calls. MatrixRTC grew out of MSC4143 and related proposals. Its core has been part of the [Matrix specification](https://spec.matrix.org/v1.20/) since version 1.20, of 17 December 2026; the LiveKit transport (MSC4195) and the calling application (MSC4196) are accepted proposals that are not yet written into the specification. Vermiculatum does the Matrix side of a call: it announces who is in the call and keeps that announcement alive, lets the room know a call has started so other apps ring, and hands out the keys that encrypt the audio and video end to end. The media itself travels through the LiveKit SFU of the homeserver.

Vermiculatum speaks the same formats as Element Call, so it can share a call with Element Web and Element X. It is a separate project under the MIT or Apache-2.0 licence, so other Matrix apps can use it too. It is written from the public Matrix proposals and the Apache-2.0 matrix-js-sdk, not from any AGPL implementation.

Source: [Oele/vermiculatum](https://github.com/Oele/vermiculatum) on GitHub.

Security problems in Vermiculatum: please don't open an issue. Use "Report a vulnerability" under the [Security tab](https://github.com/Oele/vermiculatum/security) of Oele/vermiculatum. See [SECURITY.md](https://github.com/Oele/vermiculatum/blob/main/SECURITY.md).

## What Smaltino was tested with

| Date | Tested with | What worked |
|---|---|---|
| 2026-12-11 | Element X on an iPhone | A call from Smaltino's web app, with video in both directions |

## What Vermiculatum was tested with

All calls below were end-to-end encrypted two-way video unless said otherwise. These are Vermiculatum's own tests.

| Date | Tested with | What worked |
|---|---|---|
| 2026-11-13 | Element Call in Element Web 1.12.35 | Two-way encrypted video; new keys when someone joins later; also in an unencrypted room |
| 2026-11-13 | Element X 26.11.0 on Android | Two-way encrypted video; Element X shows the ongoing call and the "call started" notification Vermiculatum sends |
| 2026-11-13 | FluffyChat on Android | Two-way encrypted video |
| 2026-11-13 | Synapse 1.164.2 with LiveKit and the standalone token service | Encrypted calls; memberships as sticky events (MSC4354) |
| 2026-11-13 | Two federated Synapse 1.164.2 homeservers, each with its own SFU | An encrypted call between members of the two servers, each publishing on its own server's SFU |
| 2026-11-13 | A web browser (WebAssembly build, headless Chromium) | The library's Matrix bridge runs in the browser |
| 2026-12-01 | Element Call in Element Web 1.12.35 | Memberships sent as encrypted sticky events, read by devices that joined later, also across federation |
| 2026-12-08 | Element Web 1.12.35 | Rings for Vermiculatum's call notification |
| 2026-12-09 to 2026-12-21 | Asaroton with built-in calls (Musivum), last on LiveKit v1.14.1 | Two Vermiculatum clients: encrypted video with simulcast and key rotation |
| 2026-12-22 | Element Call 0.30 in Element Web 1.12.38 and in Element X 26.12.3 on Android | Two-way encrypted video, whoever joins first; memberships as state events and as sticky events (`m.rtc.member`) |
| 2026-12-23 | Asaroton with built-in calls (Musivum), now on webrtc-rs 0.21.5 | Two Vermiculatum clients: encrypted video, keys and leaving; memberships as state events and as sticky events (`m.rtc.member`) |
| 2026-12-24 | Synapse 1.167.1 with the standalone token service | Two Vermiculatum clients on one server: encrypted video with a new key every 20 seconds, and leaving; memberships as state events and as sticky events; a call notification that failed once was sent again after about 3 seconds, and arrived once |
