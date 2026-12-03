---
slug: fullscreen-web-video-on-iphone
title: "Why web video players act differently on iPhone: fullscreen, inline play, and Picture in Picture"
date: 2026-12-03
seo:
  title: "Fullscreen Web Video on iPhone: Why Players Act Differently"
  description: "Why web video on iPhone jumps to fullscreen, won't autoplay with sound, and loses a site's own controls in fullscreen, plus how Picture in Picture works."
  keywords:
    - fullscreen video iphone safari
    - web video player iphone
    - why video goes fullscreen iphone
    - playsinline iphone
    - picture in picture safari iphone
    - iphone video autoplay
lede: "The same video site can feel like a different product on iPhone. Videos jump to fullscreen, refuse to start with sound, or lose the site's own buttons the moment they fill the screen. These come from a few rules in WebKit, the engine iPhone browsers use, and once you know them, the odd behavior makes sense."
quick_answer: "Web video behaves differently on iPhone because of rules in WebKit, the browser engine behind Safari and most iPhone browsers. A video plays inside the page only when the site marks it with the playsinline attribute; without it, playback goes straight to fullscreen. A video may start on its own only when it is muted or has no sound. And on iPhone only the video element itself can go fullscreen, so a site can't take its whole player, with its custom buttons, into fullscreen as it can on iPad or a Mac. Fullscreen video therefore plays in iOS's own player, which covers the browser until you exit. Picture in Picture shrinks the video to a corner of the screen: tap the Minimize Video button in the video window, for apps and videos that support it."
excerpt: "Inline play, muted autoplay, video-only fullscreen, and Picture in Picture: the WebKit rules behind iPhone's web video quirks, with Apple and WebKit sources, and what a video browser can and can't change."
faq:
  - q: "Why do some videos go fullscreen as soon as I press play on iPhone?"
    a: "Since iOS 10, WebKit lets a video play inside the page only if the site adds the playsinline attribute. A video without it still requires fullscreen for playback on iPhone, so pressing play opens it fullscreen right away."
  - q: "Why won't a web video autoplay with sound on iPhone?"
    a: "WebKit allows a video to start without a tap only when it is muted or its source has no audio track. A video with sound waits for you to press play. That is why many sites start muted and show an unmute button."
  - q: "Why do a site's own video controls disappear in fullscreen on iPhone?"
    a: "On iPhone, Safari lets only the video element go fullscreen, not the site's player around it. WebKit bug 206854, still open, tracks the request to change this. The site's custom buttons, captions menus, and skip controls stay behind on the page, and iOS shows its own player instead. On iPad and Mac, sites can take the whole player fullscreen."
  - q: "How do I use Picture in Picture for a web video on iPhone?"
    a: "While a video plays, tap the Minimize Video button in the video window. The video shrinks to a corner of the screen so you can open other apps. Pinch to resize it, drag it to another corner, or drag it off the edge to hide it, and tap Restore Full Screen to go back. It works with apps and videos that support it."
  - q: "Does every iPhone browser follow these rules?"
    a: "Browsers built on WebKit, which includes Safari and most iPhone browsers, follow the same video rules. A browser can still change what happens around them. OneHander, for example, opens a video you start in its own fullscreen player, with the browser keys still on screen."
mentioned_apps:
  - onehander
read_time: "4 min read"
last_updated: 2026-12-03
---

Web video on iPhone follows a few rules set by WebKit, the engine behind Safari and most iPhone browsers. Each one explains a behavior that looks like a bug.

| What you see | The rule behind it | Source |
|---|---|---|
| A video jumps to fullscreen as soon as you press play | Without the `playsinline` attribute, video requires fullscreen on iPhone | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/) |
| A video starts on its own, but muted | Autoplay without a tap is allowed only for muted or silent video | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/) |
| The site's own buttons vanish in fullscreen | On iPhone only the video element can go fullscreen, not the site's player | [WebKit bug 206854](https://bugs.webkit.org/show_bug.cgi?id=206854) |
| Back and Tabs disappear in fullscreen | iOS's own player covers the browser | |
| A video keeps playing in a small window | Picture in Picture, started from the Minimize Video button | [Apple](https://support.apple.com/guide/iphone/multitask-with-picture-in-picture-iphcc3587b5d/ios) |

## Inline or fullscreen: the playsinline rule

Before iOS 10, Safari on iPhone played web video fullscreen. In 2016, WebKit engineer Jer Noble described the change in [New video policies for iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/): a video marked with the `playsinline` attribute may play inside the page, while a video without it "will continue to require fullscreen mode for playback on iPhone."

That is why two sites behave so differently. One marks its videos inline, so they play in the page with the site's controls. The other doesn't, so every tap on play throws you into fullscreen. Both follow the rules; each site made its own choice.

## Why autoplay starts muted

The same post set the autoplay rule. A video may start without a tap if its source has no audio track, or if it is marked `muted`. A video with sound waits for you. Sites that want motion on the page, such as previews, banners, and feeds, start muted and offer an unmute button. That is why a preview plays silently until you tap it.

## Why a site's controls vanish in fullscreen

On a Mac or an iPad, a site can take its whole player fullscreen: the video plus its own buttons for skipping, captions, quality, and the next episode. On iPhone, Safari only lets the video element itself go fullscreen. The request to add the Fullscreen API on iPhone is [WebKit bug 206854](https://bugs.webkit.org/show_bug.cgi?id=206854), filed in January 2020 and still open on 3 December 2026.

So when a site's fullscreen button runs on iPhone, the browser hands the bare video to iOS's own player. The site's custom controls stay behind on the page. You get iOS's controls instead, with the seek bar across the bottom of the picture, and the browser around it disappears: Back, Tabs, and the address bar are hidden until you exit fullscreen.

## How Picture in Picture fits in

Picture in Picture is iOS's way to keep a video going while you do something else. Apple's [Picture in Picture guide](https://support.apple.com/guide/iphone/multitask-with-picture-in-picture-iphcc3587b5d/ios) says to tap the Minimize Video button in the video window; the video scales down to a corner of the screen so you can open other apps. Pinch to resize it, drag it to another corner, drag it off the left or right edge to hide it, and tap Restore Full Screen to go back. It "works with supported apps and videos," so some sites won't offer it.

## What a browser can change, and what it can't

Every browser built on WebKit plays by these rules. What it can change is what happens around the video.

[OneHander](/apps/onehander/), the video browser we make for iPhone, works inside those rules. When you tap play on a video, OneHander opens it fullscreen in its own player instead of iOS's, with back and forward 10 seconds, play and pause, fit or fill, and mute next to Back, Tabs, and Reload. A site's own fullscreen button opens the same player. Muted autoplay and tiny previews stay on the page, so a silent banner doesn't take over the screen. A scrubber on the edge of the screen replaces the seek bar across the bottom of the picture.

Some limits stay. OneHander has no Picture in Picture button of its own, because WebKit only starts Picture in Picture from a tap inside the page; a site's player can still start it. Players that use DRM, and players that hide their video element, can't be controlled. If a site works better with its own player, turn off Open Videos in Player in Settings.

For the practical side, read [how to watch web video with one hand on iPhone](/journal/watch-web-video-one-handed-iphone/). If Picture in Picture is the feature you want most, our comparison with [YubePiP](/alternatives/yubepip/) covers a browser built around it, and [OneHander and Video Lite](/alternatives/video-lite/) compares two video browsers.
