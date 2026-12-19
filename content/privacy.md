+++
title = "Privacy"
description = "What Smaltino sends where: your homeserver, push notifications, GIF search, maps, link previews and updates."
weight = 40

[extra]
lede = "Smaltino has no analytics, crash reports, telemetry, ads or tracking. But a chat app talks to servers, and this page says which ones see what."
+++

*Last changed 19 December 2026. The points below were checked against the app's source code and its tests on 11 December 2026, the section on photos, video and sound on 18 December 2026, and the settings kept with your account on 19 December 2026.*

## Your homeserver

Smaltino is a client for Matrix. Your homeserver, the server your Matrix account is on, receives what any Matrix app sends it: your account and profile, your rooms, messages, pictures and files, reactions, read receipts, typing notifications, presence, your devices and their push settings, and the places you send.

Some settings are kept with your account, so that your other devices follow them. Your homeserver stores them and can read them:

- your colour scheme and accent colour (light, dark or black is chosen per device);
- which pictures and videos from others are shown without a tap, and whether pictures in invitations are shown;
- whether others see your read receipts, that you are online and that you are typing;
- how far you have read in each room, and the rooms you marked as favourite, low priority or unread;
- which rooms are direct chats, and with whom;
- the people you ignore, and your notification settings;
- your recently used emoji, and the sticker and emoji packs you use everywhere;
- whether the room directory shows rooms for adults;
- in the App Store and Google Play versions, that you agreed to the community rules.

Your encryption keys are kept with your account too, but encrypted: see [Encryption keys](#encryption-keys). Your profile, with your name, your picture and a status if you set one, is not private: others can see it.

New rooms and all direct chats are end-to-end encrypted, so the server cannot read the messages in them. Encryption can be switched off when you create a room, and cannot be switched off later. In rooms without encryption the server can read the messages. In every room, the server sees the room's name, who is in it, and when messages are sent. Private read receipts and hiding your presence are options in the settings.

The web app fills in cluephone.org as the homeserver, a server run by the Smaltino project; you can change it. The Android and iOS apps fill in nothing.

## Photos, video and sound you send

Before a photo, GIF, sticker, video, sound file or voice message leaves your device, Smaltino removes the details stored inside the file: the camera, the place, the time and the author. That includes what you paste, take with the camera or share from another app, GIFs from the GIF search, thumbnails and reduced pictures. It cannot be switched off; with "Send pictures smaller" off, a photo goes at full size, still without those details. The picture and sound themselves are not re-encoded. Documents such as PDFs, and TIFF files, are sent unchanged.

Separate location tracks in videos, such as those an iPhone or an action camera records, are emptied as well. On an iPhone video this also drops extras such as the focus data of Cinematic mode. Forwarding a message reuses the file already on the server, so media someone sent with another app reach the room as that person sent them.

## Calls

Sound, video and screen sharing go through the media server (SFU) your homeserver names. In encrypted rooms they are end-to-end encrypted, so the media server cannot see or hear them. It does see who is in the call and when, their IP addresses, who is speaking at any moment, and how much audio and video each sends.

## Encryption keys

Smaltino sets up cross-signing and a backup of your encryption keys on the server for you. The backup is protected by a recovery key that only you hold. The backup and the secret storage that keeps the cross-signing keys are encrypted with it: the server sees that they are there, not what is in them.

## Push notifications

**Android (Firebase Cloud Messaging) and iOS (Apple Push Notification service).** Your homeserver sends only the event ID, the room ID and your unread count, through Smaltino's push gateway, to Google or Apple. The app then fetches the message itself and decrypts it on the device. Google and Apple see no sender and no text. On iOS the notification carries a random tag for the account, never your Matrix ID.

**Android without Google.** With UnifiedPush, the distributor you choose (its server, or UnifiedPush's public Matrix gateway) sees the event ID and room ID. With "Stay connected" there is no push at all: the app keeps its own connection to your homeserver.

**Web.** The push gateway receives the room's name and the sender's name and passes them on, encrypted for your browser alone (RFC 8291), to your browser's push service (Google, Mozilla, Apple or Microsoft, depending on the browser). That push service sees only encrypted data. Each time the web app starts, your browser fetches the gateway's public key; the gateway then sees your IP address and your browser's user agent.

The push gateway stores no notifications, and logs no message content, room IDs or event IDs.

## GIF search

When you search for a GIF, the app asks Giphy directly: Giphy receives your search text (or nothing, for the trending list), your IP address and the app's user agent. Nothing about your account or your rooms. The GIF you choose is sent as an ordinary picture, so the people who receive it never contact Giphy.

## Maps

The web and Android apps draw maps from OpenStreetMap tiles; the tile server sees your IP address and the area you look at. The iOS app uses Apple Maps. Places received in encrypted rooms are not drawn on a map unless you switch that on.

Your own position is read only when you send a place or start sharing your live location, for 15 minutes, 1 hour or 8 hours.

## Link previews

Previews of links are fetched by your homeserver, never by your device. In encrypted rooms that happens only after you switch on "Link previews in encrypted rooms".

## Updates on Android

The Android app installed outside Google Play asks Smaltino's update server for the latest version. That server sees your IP address and `smaltino/<version> (Android <release>)`: no account data, no device ID. The app also reads its map settings (which map tiles to use) from that server. In the coming weeks this moves to GitHub Releases; GitHub will then see the IP address of each check. The version from Google Play will not have this updater.

## On your device

The Android and iOS apps keep each account's data encrypted with a random key held in the Android Keystore or the iOS Keychain (on Android, for sign-ins since 19 November 2026 and where the Keystore works). The web app's data in your browser is not encrypted by the app; your browser's own protection applies.

## Reading messages aloud

If you use Siri, CarPlay or Android Auto, the messages they read out or send pass through Apple's or Google's systems.

## Deleting your account

In any of the apps, under your account's settings, after your password: Smaltino asks your homeserver to deactivate the account and, if you choose, to erase it. If your server signs you in on its own page, the app takes you to that page ("Manage account"). Your messages and account live on your homeserver; its operator's policy applies.

## What Smaltino does not do

No analytics, no crash reporting, no telemetry, no ads and no tracking. The only Google library in the Android app is Firebase Cloud Messaging, for notifications; it creates a Firebase installation ID. The iOS app's privacy manifests declare no tracking.

## Signing in on Android and iOS

After you sign in at your server's own page, the apps return through links.smaltino.org. That address keeps no access or error logs.

## Who runs Smaltino

Smaltino, its push gateway, its update server, links.smaltino.org and the homeserver cluephone.org are run by Sander Plas (Oele on GitHub, `@oele:cluephone.org` on Matrix).

## Questions

Write to [hello@smaltino.org](mailto:hello@smaltino.org), ask in [#smaltino:cluephone.org](https://matrix.to/#/#smaltino:cluephone.org) on Matrix, or open an issue on [GitHub](https://github.com/Oele/smaltino/issues).
