+++
title = "Privacy policy"
description = "Smaltino's privacy policy: what the apps send where, to your homeserver, for push notifications, GIF search, maps, link previews and updates."
weight = 40

[extra]
lede = "Smaltino has no analytics, crash reports, telemetry, ads or tracking. But a chat app talks to servers, and this page says which ones see what."
+++

*Last changed 29 December 2026. The points below were checked against the app's source code and its tests on 11 December 2026, the section on photos, video and sound on 18 December 2026, the settings kept with your account on 19 December 2026, searches, device names and maps on 21 December 2026, notifications, Firebase, connections and what the apps tell servers about themselves on 22 December 2026, how long Smaltino's own services keep their logs and the secure connection for calls on 23 December 2026, updates and map settings on Android on 24 December 2026, calls on the iPhone and over Android's lock screen, the conversion of videos and creating an account on 25 December 2026, your own lists, device names, QR codes, Android's share sheet and reporting a problem on 26 December 2026, pictures in emoji and sticker packs, damaged pictures, forwarding, the files of deleted messages, access to your photos and link previews on 27 December 2026, and the media servers and STUN servers of a call and what push notifications carry on 29 December 2026.*

## Your homeserver

Smaltino is a client for Matrix. Your homeserver, the server your Matrix account is on, receives what any Matrix app sends it: your account and profile, the email addresses you add to your account, your rooms, messages, pictures and files, reactions, read receipts, typing notifications, presence, your devices and their push settings, and the places you send.

Your homeserver also sees your IP address and which app is asking: the Android and iOS apps give their build number and the version of Android or iOS, for example "smaltino/2085 (iOS 27.2)", and the web app sends your browser's user agent.

Some settings are kept with your account, so that your other devices follow them. Your homeserver stores them and can read them:

- your colour scheme and accent colour (light, dark or black is chosen per device);
- which pictures and videos from others are shown without a tap, and whether pictures in invitations are shown;
- whether others see your read receipts, that you are online and that you are typing;
- how far you have read in each room, and the rooms you marked as favourite, low priority or unread;
- which rooms are direct chats, and with whom;
- the lists you make of your own conversations: their names, and which conversations are in them;
- the people you ignore, and your notification settings;
- your recently used emoji, and the sticker and emoji packs you use everywhere;
- whether the room directory shows rooms for adults;
- in the App Store and Google Play versions, that you agreed to the community rules.

Your encryption keys are kept with your account too, but encrypted: see [Encryption keys](#encryption-keys). Your profile, with your name, your picture and a status if you set one, is not private: others can see it.

Each device you sign in with gets a name on your homeserver: "Smaltino on" and the device's model on Android (for example "Smaltino on Pixel 8"), "Smaltino on iPhone" or "Smaltino on iPad" on iOS, and the browser and the system on the web (for example "Smaltino web (Firefox, Windows)"), without version numbers. Smaltino gives the name once you are signed in, also if you signed in on your server's own page. A browser that is still called "Smaltino web", from before version 2761, gets its new name the next time you open the app. Other people can often see these names.

What you search for in rooms without encryption goes to your homeserver. Encrypted rooms are searched on your device, in the messages it has stored. When you look for people or for public rooms, what you type goes to your homeserver too, and on to another server if you name one.

New rooms and all direct chats are end-to-end encrypted, so the server cannot read the messages in them. Encryption can be switched off when you create a room, and cannot be switched off later. In rooms without encryption the server can read the messages. In every room, the server sees the room's name, who is in it, and when messages are sent. Matrix does not encrypt reactions either, or the reason you give when you delete a message: even in an encrypted room, the server can see which emoji you react with, that you raise your hand in a call, and that reason. Private read receipts and hiding your presence are options in the settings.

The apps fill in no homeserver themselves. Whoever hosts a copy of the web app can have it suggest one; the copy at app.smaltino.org suggests none, and the one at chat.cluephone.org suggests cluephone.org. You can always change it.

## Photos, video and sound you send

Before a photo, GIF, sticker, video, sound file or voice message leaves your device, Smaltino removes the details stored inside the file: the camera, the place, the time and the author. That includes what you paste, take with the camera or share from another app, GIFs from the GIF search, thumbnails and reduced pictures. It cannot be switched off; with "Send pictures smaller" off, a photo goes at full size, still without those details. Removing them does not re-encode the picture or the sound, except that a photo lying on its side is turned upright, and that a damaged picture is saved again. If the details cannot be taken out of a damaged picture, it is not sent. With "Send pictures smaller" on, the app does make large photos and videos smaller, and turns HEVC and HDR video into ordinary H.264 where the device or browser can. That happens on your own device. Documents such as PDFs, and TIFF files, are sent unchanged.

The pictures in an emoji or sticker pack are not encrypted, also when the pack belongs to an encrypted room. Smaltino takes the same details out of them, whichever way you add them. Versions before 3010 did not do that for pictures you imported from files, a folder, the clipboard or a ZIP. Those pictures still have their details. To clean such a pack, remove them from it and add them again; the old files stay on the server.

Separate location tracks in videos, such as those an iPhone or an action camera records, are emptied as well. On an iPhone video this also drops extras such as the focus data of Cinematic mode.

**Forwarding.** When you forward a photo, video or file, Smaltino uploads it again for the conversation it goes to, encrypted if that conversation is encrypted. Versions before 3010 reused the file that was already on the server. Smaltino takes nothing out of a file you forward: what someone sent with another app arrives as that person sent it. A forwarded message also says who wrote the original, in which room and when.

**Deleting.** When you delete a message of your own with a photo, video, voice message or other file, Smaltino also asks your homeserver to delete the file and its small version. If you edited the message, the files of its earlier versions go too. That works only where the homeserver lets users delete their files. If the server cannot do it at once, the app keeps asking for up to 30 days. It does not tell you if a file could not be deleted. It does not ask while your device knows of another message, sent or still waiting to be sent, or an emoji or sticker pack that uses the same file, and never for stickers, emoji, maps or the pictures of link previews. Copies that other homeservers and other people's devices already have stay there. If someone forwarded your file with another app, or with a version of Smaltino before 3010, that message may use the same file, and then it disappears there too. Versions before 3051 left the files of deleted messages on the server.

## Calls

Sound, video and screen sharing go through the media server (SFU) your homeserver names. If someone in the call uses another homeserver, your device also connects to the media server they use, to hear and see them. In encrypted rooms everything is end-to-end encrypted, so a media server cannot see or hear it. It does see who is in the call and when, their IP addresses, who is speaking at any moment, and how much audio and video each sends.

Some homeservers have a separate service that lets people into the media server. That service sees your IP address and gets your Matrix ID, your device's ID and the room's ID. If it belongs to someone else's homeserver, the app first asks that homeserver whether the service is its own.

To find out at which address a media server can reach your device, the app asks the STUN servers that the media server names. LiveKit, the software many media servers run, names servers of Twilio and Google unless it is set up otherwise. If a media server names none, the Android app asks two of Google's. A STUN server sees your IP address, and nothing about your account, the room or who is in the call.

**On Android.** When someone calls you while the device is locked, Smaltino can show the call over the lock screen: who is calling, with their picture, and nothing else of your account. With "Show in notifications" set to "Nothing", it shows only that there is a call.

**On iPhone and iPad.** When someone calls you while Smaltino is not on screen, iOS shows its own call screen. The app gives iOS the words for it on the device itself: who is calling and, in a group, the name of the room. It does the same for a call you start or join in the app. With "Show in notifications" set to "Nothing", iOS is told only that there is a call. Calls in Smaltino are kept out of the device's list of recent calls, which iCloud can share with your other Apple devices. Where the device's region is set to mainland China, there is no call screen and a call is an ordinary notification.

## Encryption keys

Smaltino sets up cross-signing and a backup of your encryption keys on the server for you. The backup is protected by a recovery key that only you hold. The backup and the secret storage that keeps the cross-signing keys are encrypted with it: the server sees that they are there, not what is in them.

## Push notifications

**Android (Firebase Cloud Messaging) and iOS (Apple Push Notification service).** Your homeserver sends the event ID, the room ID, your unread count, how urgent the notification is and whether it has a sound to Smaltino's push gateway. That passes them on to Google or Apple, the sound only to Apple. The app then fetches the message itself and decrypts it on the device. Google and Apple see no sender and no text. On iOS the notification carries a random tag for the account, never your Matrix ID. An incoming call arrives as the same kind of notification: that it is a call is found out on the device. The app sends the separate push token that iOS has for calls to nobody.

**Android without Google.** With UnifiedPush, the distributor you choose (its server, or UnifiedPush's public Matrix gateway) sees what your homeserver sends: the event ID, the room ID, your unread count, how urgent the notification is and whether it has a sound. With "Stay connected" the app keeps its own connection to your homeserver. On a device without Google Play services there is then no push at all; on one with them, notifications still also go through Firebase Cloud Messaging.

**Web.** A browser cannot fetch the message itself, so your homeserver sends more to the push gateway: also the room's name, the sender's name and Matrix ID, and the message. In encrypted rooms that message is encrypted; in rooms without encryption the gateway could read it. The gateway does not pass the message on and does not keep it. It passes on the names, the event ID, the room ID, your unread count and whether it is a message, a call or an invitation, encrypted for your browser alone (RFC 8291), to your browser's push service (Google, Mozilla, Apple or Microsoft, depending on the browser). That push service sees only encrypted data and how urgent it is. If notifications are on in that browser, the web app fetches the gateway's public key each time it starts; the gateway then sees your IP address and your browser's user agent.

**Test notification.** "Send a test notification" in the settings goes from your device straight to the push gateway, which then sees your IP address and the app's or browser's user agent.

**Turning notifications off.** If you turn notifications off in the Android or iOS app, or take back the app's permission in your device's settings, the app tells your homeserver to forget how to reach this device: at once, or after a change in the device's settings, by the next time you open the app. With UnifiedPush on Android, the distributor lets go of the app as well.

The push gateway stores no notifications, and logs no message content, room IDs or event IDs.

## GIF search

When you search for a GIF, the app asks Giphy directly: Giphy receives your search text (or nothing, for the trending list), your IP address and the app's user agent. Nothing about your account or your rooms. The GIF you choose is sent as an ordinary picture, so the people who receive it never contact Giphy.

## Emoji and stickers

The pictures in packs of emoji and stickers are never encrypted, not even in an encrypted room: the server can see them. Your own emoji and stickers are kept in a private room of your own on your homeserver, or with your account if the server lets the app make no room. Smaltino doesn't show that room; other Matrix apps show it, as "My emoji" or that name in your language.

You can add emoji from a Mastodon server and sticker packs from Signal. Your device or browser then fetches them from there directly, and only after you choose "Show emoji" or "Show stickers":

- **Mastodon.** The server you name, and the server where it keeps its pictures, see your IP address and what is asked for.
- **Signal.** Signal's server sees your IP address and which sticker pack it is. The key in the link, which opens the pack, stays on your device.

The apps say only "Smaltino" about themselves. A browser also sends its user agent and the address of the web app. These servers get nothing about your account or your rooms. What you add is then uploaded to your homeserver.

## Maps

The web and Android apps draw maps from OpenStreetMap tiles; the tile server sees your IP address and the area you look at. Which tiles to use, they read from a small settings file the first time they show a map after starting: both Android versions, from Google Play or not, ask links.smaltino.org (before version 2167: Smaltino's update server), and the web app asks the site it was opened from. That server sees your IP address and the app's or browser's user agent, nothing about your account. The iOS app uses Apple Maps. Places received in encrypted rooms are not drawn on a map unless you switch that on.

Your own position is read only when you send a place or start sharing your live location, for 15 minutes, 1 hour or 8 hours.

## Link previews

Previews of links are fetched by your homeserver, never by your device. Your homeserver learns the link; the website does not learn your IP address.

- **In rooms without encryption** this happens by itself, for links in the messages you see and for a link you are writing: a moment after you have typed it, before you send the message.
- **In encrypted rooms** your homeserver is asked about a link you are writing only if you choose "Add a preview". If you switch on "Link previews in encrypted rooms", previews come by themselves there too, and your homeserver learns those links.

The preview above the box goes along with your message, so that the others' apps need not ask their own servers about the link. In an encrypted room it is encrypted too, with its picture. You can take it away before you send the message. When you forward a message, its preview goes along: the one its sender sent, or else the one your device already had. No homeserver is asked about the link for that.

A link hidden in a spoiler gets no preview until you open it. If your homeserver says that it makes no previews, the app does not ask it for any.

## Updates on Android

The Android app installed outside Google Play looks for new versions on [GitHub Releases](https://github.com/Oele/smaltino/releases): at most every half hour while it is on screen and at most every 6 hours otherwise, sooner only after a check or a download that failed. It downloads a new version from there too: ahead of time over Wi-Fi or another unmetered connection, otherwise when you choose to install it. Each time, GitHub sees your IP address and `smaltino/<version> (Android <release>)`: no account data, no device ID, no cookies. Versions before 2167 ask Smaltino's update server instead, until they have been updated; that server sees the same.

The version from Google Play does not look for updates itself: Google Play updates it.

## On your device

The Android and iOS apps keep each account's data encrypted with a random key held in the Android Keystore or the iOS Keychain (on Android, for sign-ins since 19 November 2026 and where the Keystore works). The web app's data in your browser is not encrypted by the app; your browser's own protection applies.

To show your recent photos in the attachment panel, and to offer a photo you have just taken, the Android app from the website and the iOS app read the photos on your device, if you allow it. Since version 3010, they ask for that only when you touch "Show recent photos here". The Android app from Google Play does not read your photos; it uses Android's photo picker. A photo leaves your device only when you send it.

When you scan a QR code, to sign in or to verify a device or a person, the Android or iOS app reads the camera's picture on your device. It keeps no picture and sends none. The web app shows a code and does not use the camera for it.

From Android 10 on, your latest conversations, four at most, are in Android's share sheet and under a long press on the app's icon. For that, the app gives Android their names and pictures, on the device itself. It gives none if you use the app lock or parental control, or if "Show in notifications" is set to "Nothing".

## Connections

Smaltino's own services, the push gateway, the update server, links.smaltino.org and the web app at app.smaltino.org, are reached only over HTTPS. Your homeserver is reached only over HTTPS too, unless it runs on your own device (`localhost`): the apps refuse a homeserver on plain `http://` anywhere else, also when the server's own settings, a redirect, a sign-in page or a QR code lead there. The same holds for calls: the apps refuse a media server (SFU), or the service that lets you into it, on plain `http://` or `ws://` anywhere but your own device, and say that the call has no secure connection. When another member's call uses one, the apps don't connect to it either, and say who can't be heard or seen because of it. Calls are encrypted in transit (DTLS-SRTP), and end-to-end as well in encrypted rooms.

## Reading messages aloud

If you use Siri, CarPlay or Android Auto, the messages they read out or send pass through Apple's or Google's systems.

## Deleting your account

In any of the apps, on the page *Account* of the settings, after your password: Smaltino asks your homeserver to deactivate the account and, if you choose, to erase it. If your server signs you in on its own page, the app takes you to that page ("Manage account"). Your messages and account live on your homeserver; its operator's policy applies. [How to delete your account](@/delete-account.md) has the steps, also without the app.

## Reporting a problem

"Report a problem", under "About and help" in the app's settings, shows a short log: the app's version and the last changes in the state of the connection with your homeserver, 32 at most, each with the number of seconds since the first. It contains no messages, names, addresses or error texts. The app sends it to nobody. It leaves your device only if you copy or share it.

Reporting a message, a person or a room is something else: that report goes to your homeserver, for the people who run it, with the reason you give.

## What Smaltino does not do

No analytics, no crash reporting, no telemetry, no ads and no tracking. The only Google library in the Android app is Firebase Cloud Messaging, for notifications. It asks Google for a push token only after you sign in, and only while notifications are on and you have not chosen UnifiedPush. With the token comes a Firebase installation ID, which identifies the installation, not you or the device. When you turn notifications off, your homeserver forgets the token, and the app has Google delete both the token and the installation ID; when you turn them on again, the app gets a new ID. Otherwise the app contacts Google only once, after an update with notifications off, to have Google delete an installation ID an earlier version may have left there; where there is none, nothing reaches Google's servers. Firebase also sends Google the app's version and, never linked to an ID, the device's model, brand and Android version, the app store that installed the app, and which Firebase libraries it uses. The iOS app's privacy manifests declare no tracking.

## Creating an account

Smaltino itself has no accounts. Where your homeserver lets people make one at its own page, the sign-in screen has a button "Create account", which opens that page in a browser window. What you fill in there, such as a username, an email address or a password, goes to that server, and not to the app or to any of Smaltino's own services. The server's own terms and privacy policy apply.

## Signing in on Android and iOS

After you sign in at your server's own page, the apps return through links.smaltino.org. That address keeps no access or error logs.

## Age

Smaltino is meant for people aged 16 and older.

## Who runs Smaltino

Smaltino, its push gateway, its update server, links.smaltino.org, app.smaltino.org and the homeserver cluephone.org are run by Sander Plas (Oele on GitHub, `@oele:cluephone.org` on Matrix).

## Your rights under the GDPR

For the push gateway, the update server, links.smaltino.org and app.smaltino.org, Sander Plas is the controller under the General Data Protection Regulation (GDPR). These services handle only what this page describes, such as the IP address and user agent of each device that contacts them and the notifications they pass on to Google, Apple or your browser's push service. They do this to provide what you ask for (notifications, updates, map settings, the way back to the app after signing in) and to keep the services working and secure (legitimate interest, Article 6(1)(f) GDPR).

The push gateway and the update server keep their logs, with the IP addresses and user agents of the devices that contact them, for at most 15 days. links.smaltino.org and app.smaltino.org keep none.

Your homeserver, Google, Apple, GitHub, Giphy, OpenStreetMap, Signal, a Mastodon server you take emoji from, a UnifiedPush distributor you choose, your browser's push service, and the media servers and STUN servers of your calls decide for themselves what they keep; their own privacy policies apply. This website is hosted on GitHub Pages, which sees your IP address when you visit it.

You can ask for the data about you, and ask to have it corrected or deleted, to restrict its use or to object to it: write to [hello@smaltino.org](mailto:hello@smaltino.org). You can also complain to the Dutch Data Protection Authority, the [Autoriteit Persoonsgegevens](https://www.autoriteitpersoonsgegevens.nl/en).

## Questions

Write to [hello@smaltino.org](mailto:hello@smaltino.org), ask in [#smaltino:cluephone.org](https://matrix.to/#/#smaltino:cluephone.org) on Matrix, or open an issue on [GitHub](https://github.com/Oele/smaltino/issues).
