---
layout: journal
slug: clipboard-manager-passwords-privacy
title: "Is a clipboard manager safe? Passwords, card numbers, and what a clipboard history keeps"
date: 2026-12-03
seo:
  title: "Are Clipboard Managers Safe? Passwords and Card Numbers"
  description: "A clipboard manager keeps what you copy, passwords included unless it skips them. How the skipping works, where it fails, and six things to check."
  keywords:
    - are clipboard managers safe
    - clipboard manager passwords
    - does clipboard history save passwords
    - clipboard privacy iphone
    - copy credit card number safe
    - nspasteboard concealed type
    - private clipboard manager
lede: "A clipboard manager's whole job is to keep what you copy, and some of what you copy is a password or a card number. Whether that is safe depends on what the app skips, where it keeps the rest, and who can open it. This post explains how password managers mark their copies, where that marking falls short, and six things to check before you let an app keep everything."
quick_answer: "A clipboard manager is as safe as what it skips, where it stores your copies, and who can open it. Password managers on the Mac mark the passwords they copy with a shared flag, documented at nspasteboard.org as org.nspasteboard.ConcealedType, and a well-behaved clipboard manager skips any copy that carries it. The flag only works when it is set: 1Password's staff have confirmed in its community forum that passwords copied from its browser extension don't carry it, so a clipboard manager can save them. Before you trust one, check six things: that it skips marked copies, where it stores and syncs your clips, whether its App Store privacy label says it collects data, whether you can lock it, whether you can make sensitive clips delete themselves, and whether its backups hold sensitive clips. Then copy passwords from the password manager's app rather than a browser extension, or let AutoFill type them so they never touch the clipboard."
excerpt: "How password managers mark copies as confidential, why a password from a browser extension can still land in your clipboard history, what Universal Clipboard does with a copy, and six checks before you trust a clipboard manager with passwords and card numbers."
faq:
  - q: "Are clipboard managers safe to use?"
    a: "They can be. A clipboard manager keeps whatever you copy, so check what it skips (copies that password managers mark as confidential), where it stores and syncs your clips, whether it collects data, whether you can lock it, and whether sensitive clips can delete themselves. An app that stores clips on your devices and in your own iCloud, has no account or analytics, and skips marked copies keeps the risk close to that of the clipboard itself."
  - q: "Do clipboard managers save passwords?"
    a: "Only if the copy isn't marked. Password managers mark the passwords they copy with a flag documented at nspasteboard.org (org.nspasteboard.ConcealedType), and well-behaved clipboard managers skip those copies. A password copied without the flag, such as one from a browser extension that can't set it, can be saved like any other text."
  - q: "Does the Mac's Spotlight clipboard history save passwords?"
    a: "Apple's guide doesn't say which copies Spotlight leaves out. It warns that sensitive information may appear on the Clipboard and lets you clear the history from Spotlight. On macOS 27, System Settings also lets you clear it, or keep it for 30 minutes, 8 hours, or 7 days."
  - q: "Is it safe to copy a credit card number on iPhone?"
    a: "The copy stays on your clipboard until you copy something else, and Universal Clipboard can paste it on your nearby Apple devices for a short time. Any app you allow to read the clipboard can read it. If a clipboard manager saves it, it stays there until you delete it, so use one that recognizes card numbers and offers to delete them, or delete the clip yourself after you paste."
  - q: "Can other apps see my clipboard on iPhone?"
    a: "Not without you knowing. Since iOS 14 the system shows a notice when an app reads something another app copied without you asking, and since iOS 16 it asks for your approval first, unless you set that app's Paste from Other Apps option to Allow in Settings."
  - q: "Should I use a clipboard manager if I use a password manager?"
    a: "Yes, if the clipboard manager skips the copies your password manager marks as confidential. Copy passwords from the password manager's own app or menu rather than a browser extension, or let AutoFill fill them so they never reach the clipboard. Keep passwords in the password manager: a clipboard manager isn't built to hold them."
mentioned_apps:
  - clippet
read_time: "5 min read"
last_updated: 2026-12-03
---

A clipboard manager is as safe as what it skips, where it keeps the rest, and who can open it. The marker that password managers put on their copies does most of the work, but it only helps when it's there.

## Six things to check before you trust a clipboard manager

| Check | Why it matters | What a good answer looks like |
|---|---|---|
| Does it skip marked copies? | Password managers flag the passwords they copy | It skips copies marked confidential, transient, or auto-generated, before reading them |
| Where does it store and sync clips? | Your history is a record of everything you copied | On your devices, and synced only through your own iCloud, never the developer's server |
| What does its privacy label say? | Analytics and accounts send data elsewhere | Data Not Collected on the App Store, and no account to create |
| Can you lock it? | Anyone holding your unlocked phone can scroll your history | A lock with Face ID, Touch ID, or your passcode |
| Can sensitive clips delete themselves? | A card number shouldn't sit in your history for months | A timer per clip, or an offer to delete the clip when it holds a card number |
| What goes into its backups? | A backup file can be copied anywhere | Sensitive clips left out, or the backup encrypted |

## How password managers mark a copy as private

On the Mac, apps agree on a few extra labels they can attach to whatever they put on the clipboard. They are documented at [nspasteboard.org](http://nspasteboard.org/):

| Marker | Meaning, in the site's words |
|---|---|
| `org.nspasteboard.ConcealedType` | Content "that should be treated as confidential" |
| `org.nspasteboard.TransientType` | Content that "will be on the pasteboard only momentarily" |
| `org.nspasteboard.AutoGeneratedType` | Content "generated by an application", which the user had no intention to copy |

A password manager adds the first marker when you copy a password. A clipboard manager that respects the convention sees the marker and leaves the copy out of your history. The site addresses its request to exactly these apps: software that "shows a history of the pasteboard contents."

On iPhone and iPad, apps can also set an expiry on what they copy, and choose to keep a copy off your other devices. Apple's [UIPasteboard documentation](https://developer.apple.com/documentation/uikit/uipasteboard) describes both options.

## Where the marking falls short

The marker is a courtesy, and it only works when the app that copies sets it. 1Password's staff confirmed in [its community forum](https://www.1password.community/1password-at-home-31/passwords-copied-to-the-clipboard-from-the-browser-extensions-are-not-marked-as-concealed-19551) that passwords copied from its browser extension aren't marked as concealed, because browsers give extensions few clipboard controls, and in May 2025 they had no fix to announce. Their advice was to copy from Quick Access or the full app instead.

A clipboard manager can't tell an unmarked password from any other text, so it saves it. Two habits close the gap:

- Let AutoFill or the password manager fill the field, so the password never reaches the clipboard.
- When you must copy, copy from the password manager's own app.

## Where a copy goes on its own

Your clipboard isn't only on the device you copied on. Apple's [UIPasteboard documentation](https://developer.apple.com/documentation/uikit/uipasteboard) says that when you're signed in to iCloud, the clipboard "automatically transfers its contents to nearby devices that use the same iCloud account." That is [Universal Clipboard](https://support.apple.com/guide/iphone/copy-and-paste-between-devices-iph220ea8dca/ios): it needs Wi-Fi, Bluetooth, and Handoff, works within 30 feet (10 meters), and keeps the copy available for a short time.

On iPhone, an app that reads another app's copy without your action triggers a notice (iOS 14) or asks for your approval (iOS 16). [Does iPhone have clipboard history?](/journal/iphone-clipboard-history/) explains those rules and the Paste from Other Apps setting.

On the Mac, starting with macOS 26, Spotlight can keep a clipboard history. Apple's [guide](https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/mac) warns that "Sensitive information may appear on the Clipboard," and on macOS 27 the [Spotlight settings](https://support.apple.com/guide/mac-help/spotlight-settings-on-mac-mchl54d95e8a/mac) let you keep it for 30 minutes, 8 hours, or 7 days, or clear it. [How to see clipboard history on a Mac](/journal/mac-clipboard-history/) covers it in full.

## Card numbers are the other half of the risk

Password managers mark passwords. Nothing marks a card number you copy from a banking app, an email, or a note, so a clipboard manager keeps it like any other text. A careful clipboard manager can recognize the pattern of a card number and offer to delete the clip after a short time. Without that, delete the clip yourself once you have pasted it.

## What Clippet does

[Clippet](/apps/clippet/), our clipboard app for iPhone, iPad, and Mac, was built with these checks in mind:

- **Marked copies:** copies that password managers mark as private are skipped before anything is read.
- **Card numbers:** a copied payment card number is flagged with an offer to delete that clip after 30 minutes, or another time you set. Any clip can be set to delete itself after 15 minutes, an hour, a day, or on a date.
- **Storage:** clips stay on your devices and sync only through your own private iCloud, which Lagerland Apps can't read. iCloud Sync can be turned off.
- **Data:** its App Store label reads Data Not Collected, and it has no account, ads, analytics, or third-party code.
- **Lock:** App Lock puts it behind Face ID, Touch ID, Optic ID, or your passcode, and with App Lock on, the widgets show no clips.
- **Backups:** backup files aren't encrypted, so clips holding a card number are left out of them.
- **Links:** saving a link fetches its title and image from that website; turn off Fetch Link Previews and Clippet never contacts it.

Clippet isn't a password manager or an encrypted vault, and it doesn't encrypt your clips itself. A copy that a password manager doesn't mark is saved like any other, so keep passwords where they belong and copy them from the password manager's app.

To compare its privacy with other clipboard apps, see [Paste](/alternatives/paste-app/), [Maccy](/alternatives/maccy/), [Pastebot](/alternatives/pastebot/), and [Raycast](/alternatives/raycast/).
