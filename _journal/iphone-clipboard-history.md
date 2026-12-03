---
layout: journal
slug: iphone-clipboard-history
title: "Does iPhone have clipboard history? Why apps can't save your copies in the background, and what works instead"
date: 2026-12-03
seo:
  title: "iPhone Clipboard History: Why It's Missing and What Works"
  description: "iPhone keeps one copy at a time, and iOS lets no app save copies in the background. What that means, the Allow Paste setting, and what works instead."
  keywords:
    - iphone clipboard history
    - how to see clipboard history on iphone
    - clipboard history ios
    - allow paste iphone
    - paste from other apps iphone
    - clipboard manager iphone background
    - iphone clipboard to mac
lede: "Copy a phone number, then copy an address, and the phone number is gone. iPhone has no built-in clipboard history, and the reason a clipboard app can't simply run in the background and keep one is two rules Apple wrote on purpose. This post explains both rules, the setting that stops the Allow Paste prompt, and the four ways an app can still collect what you copy."
quick_answer: "No. iPhone's clipboard holds one copy at a time, and each new copy replaces the last; iOS 26 has no screen that lists earlier copies. A clipboard app can't fill the gap by watching in the background, for two reasons Apple documents: an app you leave is moved to the background and then suspended, so it isn't running when you copy, and since iOS 14 the system tells you when an app reads something another app copied without you asking, and since iOS 16 it asks for your approval first. What works instead: open the clipboard app after you copy and it saves your newest copy, and set its Paste from Other Apps option to Allow in Settings so iOS stops asking. Sending something through the share sheet, tapping a widget button, or tapping Save in a clipboard keyboard also saves a copy without a trip through the app. A Mac is different: Spotlight has shown clipboard history since macOS 26, and Mac clipboard apps save every copy in the background."
excerpt: "Why iPhone keeps one copy at a time, the two Apple rules that stop clipboard apps from saving in the background, the Paste from Other Apps setting, and the four ways to build a clipboard history on iPhone anyway."
faq:
  - q: "Does iPhone have clipboard history?"
    a: "No. iPhone's clipboard holds one copy at a time, and each new copy replaces the previous one. iOS 26 has no built-in list of earlier copies. To keep a history you need a clipboard app, and on iPhone that app saves a copy when you open it or send something to it, because iOS doesn't let apps read the clipboard in the background."
  - q: "How do I see what I copied earlier on my iPhone?"
    a: "Only your latest copy is there: tap a text field and choose Paste to see it. Anything you copied before that was replaced, unless a clipboard app saved it at the time. From then on, a clipboard app keeps each copy it saves, so open it after you copy something you'll want later, or set it to save without asking."
  - q: "Why does my iPhone ask me to Allow Paste?"
    a: "Since iOS 16, iOS asks for your approval when an app reads something another app copied, unless you started the paste yourself, for example by tapping Paste or a system paste button. Apple added this so apps can't quietly read your clipboard. Since iOS 14 the system had shown a notice when this happened."
  - q: "How do I stop the Allow Paste prompt for one app?"
    a: "Open Settings, find the app, and set Paste from Other Apps to Allow. The options are Ask, Deny, and Allow. Allow lets that app read what you copied in other apps without asking each time; Deny blocks it. Choose Allow only for an app you trust with what you copy."
  - q: "Can a clipboard app save my copies in the background on iPhone?"
    a: "No. When you leave an app, iOS moves it to the background and then suspends it, so it isn't running when you copy in another app, and reading another app's copy without your action raises a notice or a prompt. On iPhone a clipboard app saves when you open it, or when you hand it a copy through the share sheet, a widget, or its keyboard. On a Mac, clipboard apps can save every copy in the background."
  - q: "How do I get my iPhone clipboard on my Mac?"
    a: "Apple's Universal Clipboard pastes your latest copy on a nearby Mac or iPad signed in to the same Apple Account, with Wi-Fi, Bluetooth, and Handoff on and the devices within 30 feet (10 meters). It holds the copy only for a short time and carries one item. For a history you can reach later on another device, use a clipboard app that syncs, such as Clippet through your own iCloud."
mentioned_apps:
  - clippet
read_time: "5 min read"
last_updated: 2026-12-03
---

iPhone has no clipboard history. Its clipboard holds one copy, and the next copy replaces it. That is how iOS was designed, and two of its rules also stop a clipboard app from keeping a history for you in the background. Here is what each rule does and what still works.

## What iPhone's clipboard can and can't do

| Question | Answer on iOS 26 | Source |
|---|---|---|
| How many copies does the clipboard hold? | One. A new copy replaces the old one | Apple's [UIPasteboard documentation](https://developer.apple.com/documentation/uikit/uipasteboard) |
| Is there a built-in list of earlier copies? | No | |
| Can I paste my iPhone copy on my Mac? | Yes, with Universal Clipboard, for a short time, within 30 feet (10 meters) | [Apple Support](https://support.apple.com/guide/iphone/copy-and-paste-between-devices-iph220ea8dca/ios) |
| Can an app read what I copied in another app? | Only with a notice (iOS 14) or your approval (iOS 16), unless you started the paste | [UIPasteboard](https://developer.apple.com/documentation/uikit/uipasteboard), [UIPasteControl](https://developer.apple.com/documentation/uikit/uipastecontrol) |
| Can a clipboard app save copies while it's closed? | No | [Managing your app's life cycle](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle) |
| Does the Mac have clipboard history? | Yes, in Spotlight since macOS 26; macOS 27 can keep it for up to 7 days | [Apple Support](https://support.apple.com/guide/mac-help/search-your-clipboard-history-mchl40d5b86b/mac) |

## Rule one: an app you leave stops running

When you switch away from an app, iOS moves it to the background and, soon after, suspends it. Apple's [life cycle documentation](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle) says a background app "must do as little work as possible, and preferably nothing." A suspended app runs no code, so it can't notice that you copied something in Safari or Mail.

iOS lets apps keep running in the background only for [set purposes](https://developer.apple.com/documentation/xcode/configuring-background-execution-modes), such as playing audio or tracking location for navigation. Watching the clipboard isn't one of them. So on iPhone, no clipboard app sees your copies while it is closed, however it is built.

## Rule two: reading another app's copy needs your say

Your clipboard often holds private things: a password, an address, a message you were about to send. Apple tightened access in two steps:

- **iOS 14** shows a notice when an app reads something that another app copied, unless you asked for the paste. Apple's [UIPasteboard page](https://developer.apple.com/documentation/uikit/uipasteboard) says the system decides you meant it "based on user interactions, such as tapping a system-provided control or pressing Command-V."
- **iOS 16** goes further: a paste the app starts by itself raises an alert that asks for your approval first. Apple's [UIPasteControl page](https://developer.apple.com/documentation/uikit/uipastecontrol) describes it, and the system paste button is the way to paste without the prompt.

That alert is the "Allow Paste" question you see. It protects you, and it is also why a clipboard app on iPhone can't save copies silently unless you allow it.

## The setting that stops the Allow Paste prompt

Each app that reads the clipboard gets its own switch in Settings: open Settings, find the app, and look for **Paste from Other Apps**. The options are:

| Option | What happens |
|---|---|
| Ask | iOS asks each time the app reads something another app copied |
| Deny | The app can't read other apps' copies |
| Allow | The app reads them without asking |

For a clipboard app you trust, Allow is the setting that makes saving feel automatic: open the app and your newest copy is already in it. Give Allow only to apps you'd trust with everything you copy.

## Four ways to keep a clipboard history on iPhone anyway

Each method below works because you open the app or hand it the copy yourself.

1. **Open the app after you copy.** The app saves whatever is on the clipboard when it comes to the front. With Paste from Other Apps on Allow, that's all it takes.
2. **Use the share sheet.** Share a link, photo, or file from any app and choose the clipboard app; it saves the item without you copying it first.
3. **Tap a widget button.** A Home Screen widget can open the app just long enough to save the newest copy.
4. **Use a clipboard keyboard.** A custom keyboard can show your saved clips and type them into any app. Most clipboard keyboards ask you to switch on **Allow Full Access**, which lets the keyboard and its app share data; Apple's [guide to keyboard open access](https://developer.apple.com/documentation/uikit/configuring-open-access-for-a-custom-keyboard) lists what that switch permits. Password fields always switch to the system keyboard, so a custom keyboard never sees what you type there.

On the Mac, none of this is needed. macOS lets a clipboard app keep running from the menu bar and save every copy as you make it, and macOS 26 can keep a short history in Spotlight on its own. [How to see clipboard history on a Mac](/journal/mac-clipboard-history/) covers the Mac side.

## How Clippet works within these rules

[Clippet](/apps/clippet/) is our clipboard app for iPhone, iPad, and Mac, and it is built around the rules above:

- On iPhone and iPad it saves your newest copy each time you open it. Set Paste from Other Apps to Allow and iOS stops asking.
- The Latest Clip widget's **Paste Last Copy** button and the Clippet keyboard's **Save** button save a copy without opening the library, and the share sheet sends anything to Clippet from any app.
- On the Mac it saves every copy in the background, even with its window closed, and iCloud Sync brings those clips to your iPhone and iPad through your own iCloud.

It keeps text, links, images, videos, PDFs, audio, files, and code, each with a preview, and last week's copy is one search away. It can't save copies on iPhone while it's closed, because no app can.

If you are choosing between clipboard apps, the comparisons with [Paste](/alternatives/paste-app/), [Maccy](/alternatives/maccy/), [Pastebot](/alternatives/pastebot/), and [Raycast](/alternatives/raycast/) say where each one is the better pick. And before you let any app keep everything you copy, read [what a clipboard manager does with passwords and card numbers](/journal/clipboard-manager-passwords-privacy/).
