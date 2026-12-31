---
lang: ko
layout: journal
slug: fullscreen-web-video-on-iphone
ref: /journal/fullscreen-web-video-on-iphone/
permalink: /ko/journal/fullscreen-web-video-on-iphone/
translated_from: 2026-12-03
last_updated: 2026-12-30
date: 2026-12-30
title: "유튜브 PIP 안 될 때 확인할 것과 웹 동영상이 전체 화면이 되는 이유"
seo:
  title: "유튜브 PIP 안 됨, 아이폰 설정 확인법"
  description: "아이폰에서 유튜브 PIP가 안 되면 iPhone과 YouTube 앱의 PIP 설정, iOS 버전을 확인합니다. 음악 콘텐츠는 Premium 회원만 작은 창으로 볼 수 있습니다."
  keywords:
    - 유튜브 pip 안됨
    - 아이폰 유튜브 pip 안됨
    - 유튜브 pip 안됨 아이폰
    - 유튜브 pip 모드 안됨
    - 아이폰 유튜브 pip
    - 아이폰 유튜브 pip 모드
    - 아이폰 pip 설정
lede: "작은 창이 안 뜨거나, 재생하자마자 전체 화면이 되거나, 사이트의 버튼이 사라질 때가 있습니다. 설정으로 고쳐지는 것도 있고, iPhone의 규칙이라 바꿀 수 없는 것도 있습니다."
quick_answer: "아이폰에서 유튜브 PIP가 안 될 때는 iPhone의 ‘화면 속 화면 자동 시작’과 YouTube 앱의 PIP 모드가 켜져 있는지, iOS가 15.0 이상인지 확인합니다. 공식 뮤직비디오 같은 음악 콘텐츠는 YouTube Premium 회원만 작은 창으로 볼 수 있습니다. 웹 동영상은 재생 중에 ‘비디오 최소화’ 버튼을 탭하면 작은 창이 되며, 지원하는 앱과 동영상에서만 됩니다."
excerpt: "유튜브 PIP에 필요한 iPhone 설정을 확인하고, 전체 화면에서 사이트 버튼이 사라지는 이유도 알아봅니다."
faq:
  - q: "아이폰에서 유튜브 PIP가 안 되는 이유는 뭔가요?"
    a: "PIP 설정이 꺼져 있거나, iOS가 15.0보다 낮거나, 음악 콘텐츠를 Premium 없이 보고 있을 수 있습니다. 설정은 iPhone의 ‘설정 > 일반 > 화면 속 화면’과 YouTube 앱의 ‘설정 > 재생’ 두 곳에 있습니다."
  - q: "재생을 누르면 바로 전체 화면이 되는 동영상은 왜 그런가요?"
    a: "사이트가 동영상에 playsinline 속성을 붙이지 않았기 때문입니다. iOS 10부터 WebKit은 이 속성이 있는 동영상만 iPhone에서 페이지 안에 재생하고, 없는 동영상은 전체 화면으로 재생합니다."
  - q: "웹 동영상은 왜 소리를 켠 채 자동 재생되지 않나요?"
    a: "WebKit은 음소거되었거나 오디오 트랙이 없는 동영상만 탭 없이 재생하도록 허용합니다. 소리가 있는 동영상은 재생을 눌러야 시작됩니다. 그래서 많은 사이트가 음소거로 시작하고 음소거 해제 버튼을 보여 줍니다."
  - q: "전체 화면에서 사이트의 버튼이 사라지는 이유는 뭔가요?"
    a: "iPhone의 Safari에서는 동영상 요소만 전체 화면이 되고, 그것을 감싼 사이트의 플레이어는 되지 않기 때문입니다. 사이트의 버튼, 자막 메뉴, 건너뛰기는 페이지에 남고 iOS 플레이어가 대신 나옵니다. 이를 바꿔 달라는 요청인 WebKit 버그 206854는 아직 해결되지 않았습니다. iPad와 Mac에서는 사이트가 플레이어 전체를 전체 화면으로 만들 수 있습니다."
  - q: "웹 동영상에서 PIP는 어떻게 쓰나요?"
    a: "재생 중에 비디오 창의 ‘비디오 최소화’ 버튼을 탭합니다. 동영상이 화면 모서리로 줄어들어 다른 앱을 열 수 있습니다. 손가락을 벌리거나 오므려 크기를 바꾸고, 다른 모서리로 드래그해 옮기고, 화면 왼쪽이나 오른쪽 밖으로 드래그해 가립니다. 전체 화면 복원 버튼을 탭하면 돌아옵니다. 지원하는 앱과 동영상에서만 됩니다."
  - q: "아이폰의 모든 브라우저가 같은 규칙을 따르나요?"
    a: "Safari를 비롯해 WebKit으로 만든 브라우저는 동영상 규칙이 같고, iPhone 브라우저 대부분이 여기에 해당합니다. 브라우저가 바꿀 수 있는 것은 동영상 주변입니다. 예를 들어 OneHander 앱은 직접 재생한 동영상을 자체 전체 화면 플레이어에서 열고 브라우저 버튼을 화면에 남깁니다."
mentioned_apps:
  - onehander
read_time: "읽는 시간 3분"
---

유튜브 PIP(화면 속 화면)가 안 된다면 보고 있는 동영상이 음악 콘텐츠인지, 설정 두 곳이 켜져 있는지, iOS가 15.0 이상인지를 차례로 확인합니다. 다른 앱이나 웹 동영상이라면 [앱이나 동영상이 화면 속 화면을 지원하지 않는 경우](https://support.apple.com/ko-kr/guide/iphone/iphcc3587b5d/ios)도 있습니다.

## 유튜브 PIP가 안 될 때 확인할 것

iPhone에서는 [동영상이 재생되는 동안 YouTube 앱을 벗어나면 PIP가 켜집니다](https://support.google.com/youtube/answer/7552722?hl=ko&co=GENIE.Platform%3DiOS). YouTube 앱에서 백그라운드 재생을 끄지 않았다면 PIP 모드는 처음부터 켜져 있습니다. 그래도 안 된다면 다음을 확인합니다.

| 확인할 것 | 방법 |
|---|---|
| 음악 콘텐츠인지 | 공식 뮤직비디오, 아트 트랙, 아동용 음악, 사용자가 만든 노래 커버는 YouTube Premium 회원만 PIP로 시청 |
| iPhone 설정 | ‘설정 > 일반 > 화면 속 화면’에서 ‘화면 속 화면 자동 시작’ 켜기 |
| YouTube 앱 설정 | YouTube 앱의 ‘설정 > 재생’에서 PIP 모드 켜기 |
| iOS 버전 | iOS 15.0 이상인지 확인 |

반대로 작은 창이 뜨지 않게 하려면 YouTube 앱 설정에서 PIP 모드를 끄거나, 앱을 벗어나기 전에 동영상을 일시 정지합니다.

## 아이폰 PIP 모드 쓰는 법

Safari에서 보는 웹 동영상처럼 재생 창에 버튼이 나오는 동영상은 이렇게 줄입니다.

1. 동영상을 재생합니다.
2. 비디오 창에서 ‘비디오 최소화’ 버튼을 탭합니다.
3. 창이 화면 모서리로 줄어들면 홈 화면이나 다른 앱을 엽니다.

작은 창은 손가락을 벌리거나 오므려 크기를 바꾸고, 드래그해 다른 모서리로 옮깁니다. 화면 왼쪽이나 오른쪽 가장자리 밖으로 드래그하면 가려집니다. 창을 탭하면 나오는 닫기 버튼으로 끝내고, 전체 화면 복원 버튼으로 원래 크기로 돌아갑니다.

## 아이폰에서 웹 동영상이 다르게 재생되는 이유

Safari를 비롯한 iPhone 브라우저 대부분은 WebKit 엔진을 씁니다. 아래 다섯 가지는 버그처럼 보이지만 모두 정해진 동작입니다.

| 증상 | 이유 | 출처 |
|---|---|---|
| 재생을 누르자마자 전체 화면 | `playsinline` 속성이 없는 동영상은 iPhone에서 전체 화면으로만 재생 | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (영문) |
| 저절로 시작하지만 소리가 안 남 | 탭 없는 자동 재생은 음소거되었거나 소리가 없는 동영상만 허용 | [WebKit, 2016](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (영문) |
| 전체 화면에서 사이트 버튼이 사라짐 | iPhone에서는 동영상 요소만 전체 화면 가능 | [WebKit 버그 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (영문) |
| 전체 화면에서 ‘뒤로’와 ‘탭’이 사라짐 | iOS 플레이어가 브라우저를 덮음 | |
| 작은 창에서 계속 재생 | ‘비디오 최소화’ 버튼을 탭하면 PIP로 전환 | [Apple](https://support.apple.com/ko-kr/guide/iphone/iphcc3587b5d/ios) |

## 재생하면 바로 전체 화면이 되는 이유

iOS 10 이전의 Safari는 iPhone에서 웹 동영상을 전체 화면으로 재생했습니다. 이 규칙은 2016년에 바뀌었습니다. WebKit 엔지니어 Jer Noble이 쓴 [iOS의 새 동영상 정책](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (영문)에 따르면, `playsinline` 속성이 있는 동영상은 페이지 안에서 재생할 수 있고 없는 동영상은 iPhone에서 여전히 전체 화면으로 재생됩니다.

그래서 사이트마다 다르게 재생됩니다. 속성을 붙인 사이트의 동영상은 사이트의 버튼과 함께 페이지 안에서 나오고, 붙이지 않은 사이트에서는 재생을 누를 때마다 전체 화면이 됩니다. 둘 다 규칙에 맞고, 어느 쪽으로 할지는 사이트가 정합니다.

## 자동 재생은 왜 소리 없이 시작하나요?

자동 재생 규칙도 같은 글에 나옵니다. 오디오 트랙이 없거나 `muted`로 표시된 동영상만 탭 없이 시작하고, 소리가 있는 동영상은 재생을 누를 때까지 기다립니다. 미리보기, 배너, 피드의 동영상이 음소거로 돌아가다가 탭해야 소리가 나는 것도 이 때문입니다.

## 전체 화면에서 사이트 버튼이 사라지는 이유

Mac이나 iPad에서는 사이트가 건너뛰기, 자막, 화질, 다음 화 버튼까지 포함해 플레이어 전체를 전체 화면으로 만들 수 있습니다. iPhone의 Safari는 동영상 요소만 전체 화면으로 만듭니다. iPhone에도 전체 화면 API를 넣어 달라는 요청은 [WebKit 버그 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (영문)로 2020년 1월에 등록되었고, 2026년 12월 30일 현재 해결되지 않았습니다.

그래서 iPhone에서 사이트의 전체 화면 버튼을 누르면 동영상만 iOS 플레이어로 넘어가고, 사이트의 버튼은 페이지에 남습니다. iOS 플레이어의 진행 막대는 영상 아래쪽을 가로지르고, 전체 화면을 끝낼 때까지 브라우저의 ‘뒤로’, ‘탭’, 주소창은 보이지 않습니다.

## 브라우저가 바꿀 수 있는 것과 없는 것

WebKit으로 만든 브라우저는 모두 같은 규칙을 따릅니다. 달라지는 것은 동영상 주변의 조작 버튼입니다.

Lagerland Apps가 만든 [OneHander 앱](/ko/apps/onehander/)은 iPhone용 동영상 브라우저입니다. 페이지에서 동영상을 재생하면 iOS 플레이어 대신 자체 플레이어에서 전체 화면으로 열리고, 10초 뒤로와 앞으로, 재생과 일시 정지, 전체 표시와 화면 채우기, 소리 끔 버튼이 ‘뒤로’, ‘탭’, ‘다시 로드’ 옆에 놓입니다. 사이트의 전체 화면 버튼을 눌러도 같은 플레이어가 열립니다. 진행 막대 대신 화면 가장자리의 재생 바로 장면을 찾습니다. 소리 없이 자동 재생되는 동영상과 아주 작은 미리보기는 페이지에 그대로 있어서, 배너가 화면을 차지하지 않습니다.

못 하는 것도 있습니다. WebKit은 페이지 안을 탭했을 때만 PIP를 시작하기 때문에 OneHander 앱에는 자체 PIP 버튼이 없습니다. 사이트 자체 플레이어에서는 PIP를 시작할 수 있습니다. DRM을 쓰거나 동영상 요소를 숨기는 플레이어는 조작할 수 없습니다. 사이트 플레이어가 더 잘 맞으면 설정에서 ‘플레이어에서 동영상 열기’를 끕니다.

PIP가 가장 중요하다면 PIP에 초점을 맞춘 브라우저를 다룬 [YubePiP 비교](/ko/alternatives/yubepip/)를, 동영상 브라우저 두 가지를 놓고 고른다면 [Video Lite 비교](/ko/alternatives/video-lite/)를 참고합니다. 한 손으로 쓰는 설정은 [iPhone 한 손 모드](/ko/journal/one-handed-iphone/)에, 웹 동영상을 한 손으로 보는 방법은 [iPhone에서 한 손으로 웹 동영상 보기](/journal/watch-web-video-one-handed-iphone/){: hreflang="en"} (영문)에 있습니다.

## 출처

2026년 12월 30일 확인했습니다.

- [YouTube 고객센터: 휴대기기에서 PIP 모드 사용](https://support.google.com/youtube/answer/7552722?hl=ko&co=GENIE.Platform%3DiOS)
- [Apple: iPhone에서 ‘화면 속 화면’ 기능으로 멀티태스킹하기](https://support.apple.com/ko-kr/guide/iphone/iphcc3587b5d/ios)
- [WebKit: New video policies for iOS](https://webkit.org/blog/6784/new-video-policies-for-ios/){: hreflang="en"} (영문)
- [WebKit 버그 206854](https://bugs.webkit.org/show_bug.cgi?id=206854){: hreflang="en"} (영문)
