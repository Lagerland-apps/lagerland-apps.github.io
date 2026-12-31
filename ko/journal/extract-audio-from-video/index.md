---
lang: ko
layout: journal
slug: extract-audio-from-video
permalink: /ko/journal/extract-audio-from-video/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "동영상 음성 추출 방법: 아이폰, 맥, 윈도우 무료 도구"
seo:
  title: "동영상 음성 추출 무료 방법 | 아이폰·맥·윈도우"
  description: "맥에서 동영상 음성 추출은 QuickTime Player의 ‘오디오 전용’으로 끝납니다. 아이폰 단축어, 윈도우 VLC, MP3로 바꾸는 순서도 있습니다."
  keywords:
    - 동영상 음성 추출
    - 동영상 음성 추출 무료
    - 동영상 음성 추출 방법
    - 동영상 음성 추출 아이폰
    - 영상 음원 추출
    - 동영상 소리 추출
lede: "영상에서 소리만 꺼내는 도구는 가진 기기와 원하는 파일 형식에 따라 달라집니다. Mac과 iPhone에서는 기본 앱으로 M4A까지 만들고, MP3는 한 단계를 더 거칩니다."
quick_answer: "맥에서 동영상 음성 추출은 QuickTime Player로 합니다. 영상을 열고 파일 > 다음으로 내보내기 > 오디오 전용을 고르면 소리만 M4A로 저장됩니다. 아이폰은 단축어 앱의 ‘미디어 인코딩’ 동작에서 ‘오디오만’을 켜고, 윈도우는 VLC로 MP3를 만듭니다. 세 가지 모두 무료입니다."
excerpt: "QuickTime Player, 단축어, VLC로 영상의 소리만 저장하고 MP3로 바꿉니다. 세 가지 모두 무료입니다."
faq:
  - q: "동영상 음성 추출은 무료로 되나요?"
    a: "네. Mac은 기본 앱인 QuickTime Player, iPhone은 단축어 앱, Windows는 무료 프로그램 VLC로 됩니다."
  - q: "아이폰에서 동영상 음성만 추출할 수 있나요?"
    a: "네. 단축어 앱의 ‘미디어 인코딩’ 동작에서 ‘오디오만’을 켜면 영상이 M4A나 AIFF로 바뀝니다. 단축어를 만들기 번거로우면 음성 추출 기능이 있는 앱을 씁니다."
  - q: "추출한 음성을 MP3로 바꿀 수 있나요?"
    a: "네. QuickTime Player로 만든 M4A는 Mac의 Apple Music 앱이나 GarageBand에서 MP3로 변환합니다. VLC는 영상에서 바로 MP3를 만듭니다."
  - q: "음성을 추출하면 음질이 떨어지나요?"
    a: "방법에 따라 다릅니다. FFmpeg로 다시 압축하지 않고 꺼내면 원래 음질 그대로이고, MP3처럼 압축하는 형식으로 변환하면 데이터가 일부 손실될 수 있습니다."
mentioned_apps:
  - mediakit
read_time: "읽는 시간 3분"
---

Mac에서는 QuickTime Player로 영상을 열고 파일 > 다음으로 내보내기 > 오디오 전용을 고르면 소리만 M4A로 저장됩니다. iPhone은 단축어 앱, Windows는 VLC를 씁니다. MP3가 필요하면 VLC로 바로 만들거나 M4A를 Apple Music 앱에서 변환합니다.

| 기기 | 도구 | 만들 수 있는 파일 |
|---|---|---|
| Mac | QuickTime Player | M4A(AAC) |
| Mac | Apple Music 앱(M4A에서 변환) | MP3, WAV 등 |
| iPhone | 단축어 앱의 ‘미디어 인코딩’ | M4A, AIFF |
| Windows, Mac | VLC | MP3, WAV 등 |
| Windows, Mac | FFmpeg(명령어) | 원래 음성 그대로 |
| iPhone, iPad, Mac | MediaKit | M4A, WAV 등(MP3 저장 불가) |

## 맥에서 동영상 음성 추출하는 방법

1. QuickTime Player에서 영상을 엽니다.
2. 메뉴 막대에서 [파일 > 다음으로 내보내기](https://support.apple.com/ko-kr/guide/quicktime-player/qtp20e395859/mac) > 오디오 전용을 고릅니다.
3. 파일 이름과 저장할 위치를 정하고 ‘저장’을 클릭합니다.

긴 영상은 윈도우 > 보내기 진행 과정 보기에서 얼마나 진행됐는지 확인합니다. 내보내기 메뉴에 고를 항목이 없다면 저작권 보호가 걸린 영상일 수 있습니다.

앱을 열지 않고 Finder에서 꺼내는 방법도 있습니다. 영상을 Control-클릭하고 [‘선택한 비디오 파일 인코딩’](https://support.apple.com/ko-kr/guide/quicktime-player/qtp797f6599f/mac)을 고르면 오디오 트랙만 추출할 수 있습니다.

## 아이폰에서 동영상 음성 추출하기

iPhone에 기본으로 들어 있는 단축어 앱에 영상을 오디오로 바꾸는 동작이 있습니다. iOS 27.3에서 직접 만들어 확인한 순서입니다.

1. 단축어 앱에서 추가 버튼을 탭해 [새로운 단축어](https://support.apple.com/ko-kr/guide/shortcuts/apd84c576f8c/ios)를 만듭니다. 단축어를 설명하라는 화면이 나오면 ‘편집’을 탭합니다.
2. ‘사진 선택’ 동작을 검색해 넣습니다. ‘포함 항목’이 ‘모두’면 영상도 고를 수 있습니다.
3. ‘미디어 인코딩’ 동작을 넣고 화살표를 탭해 ‘오디오만’을 켭니다. 포맷은 M4A와 AIFF 중에서 고릅니다.
4. ‘파일 저장’ 동작을 넣고 재생 버튼을 탭합니다. 영상을 고르고 저장할 폴더를 정하면 오디오 파일이 생깁니다.

일부 구간만 필요하면 먼저 사진 앱에서 [영상을 다듬습니다](https://support.apple.com/ko-kr/guide/iphone/iph1d1344a2d/ios). 편집 버튼을 탭하고 아래 프레임 뷰어의 양 끝을 드래그한 다음 ‘완료’를 탭합니다. ‘새로운 클립으로 비디오 저장’을 고르면 원본도 남습니다.

Mac으로 보내 QuickTime Player에서 꺼내도 됩니다. 사진 앱의 공유 화면에서 ‘옵션’을 탭하고 [‘현재’](https://support.apple.com/ko-kr/guide/iphone/iphf28f17237/ios)를 고르면 영상이 다른 포맷으로 변환되지 않습니다.

다른 영상에 소리만 얹을 생각이라면 음성 파일을 따로 만들 필요가 없습니다. [iPhone의 iMovie](https://support.apple.com/ko-kr/guide/imovie-iphone/kna60516e1c7/ios)에서 비디오를 추가할 때 더 보기 버튼의 ‘오디오만’을 탭하면 소리만 타임라인에 들어갑니다.

## 추출한 음성을 MP3로 바꾸는 방법

Mac의 Apple Music 앱에서 [M4A를 MP3로 변환](https://support.apple.com/ko-kr/120493)합니다.

1. 음악 > 설정을 열고 ‘파일’ 탭에서 ‘가져오기 설정’을 클릭합니다.
2. ‘다음으로 가져오기’에서 ‘MP3 인코더’를 고르고 ‘확인’을 클릭합니다.
3. M4A 파일을 Finder에서 Apple Music으로 드래그한 뒤 보관함에서 선택합니다.
4. 파일 > 변환 > Create MP3 Version(MP3 버전 생성)을 고릅니다.

새 MP3는 보관함에서 원본 M4A 옆에 나타납니다. 파일이 저장된 폴더는 파일 > Finder에서 보기로 엽니다. WAV나 AIFF가 필요하면 2단계에서 [그 포맷](https://support.apple.com/ko-kr/108961)을 고릅니다.

## 윈도우에서 VLC로 MP3 만들기

[VLC](https://www.videolan.org/vlc/)는 무료 미디어 플레이어입니다. [VideoLAN 설명서](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (영문)의 순서를 [한국어판 메뉴](https://github.com/videolan/vlc/blob/3.0.x/po/ko.po){: hreflang="en"} (영문)에 맞추면 다음과 같습니다.

1. 미디어 > 변환 / 저장하기를 엽니다.
2. ‘추가하기’로 영상을 고른 뒤 ‘변환/저장하기’를 클릭합니다.
3. ‘대상 파일’에 저장할 위치와 이름을 정합니다.
4. ‘프로필’에서 ‘Audio - MP3’를 고릅니다. WAV가 필요하면 ‘Audio - CD’입니다.
5. ‘시작’을 클릭합니다.

‘Audio - MP3’의 [기본값은 128kbps](https://github.com/videolan/vlc/blob/3.0.x/modules/gui/qt/components/sout/profiles.hpp){: hreflang="en"} (영문)입니다.

Mac용 VLC에서는 파일 > 변환하기 / 스트림하기를 열고 영상을 끌어다 놓습니다. ‘프로필 고르기’에서 ‘Audio - MP3’, ‘대상 고르기’에서 ‘파일로 저장하기’를 고른 다음 저장 위치를 정합니다.

## 음질 손실 없이 음성 꺼내기

MP3처럼 압축하는 형식으로 변환하면 [일부 데이터가 손실될 수](https://support.apple.com/ko-kr/108961) 있습니다. M4A나 MP3를 WAV로 바꿔도 없어진 데이터는 돌아오지 않고 파일만 커집니다.

원래 음성을 그대로 저장하려면 명령어 도구 [FFmpeg](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문)를 씁니다. 영상의 음성이 AAC일 때 쓰는 명령어입니다.

```
ffmpeg -i video.mp4 -vn -c copy audio.m4a
```

`-vn`은 영상을 빼고, `-c copy`는 음성을 다시 압축하지 않고 복사합니다.

## 남의 영상에서 음원을 추출해도 되나요?

저작물을 복제할 권리는 저작자에게 있으므로 원칙적으로 허락이 필요합니다. 예외로 [저작권법 제30조](https://www.law.go.kr/법령/저작권법)는 공표된 저작물을 영리 목적 없이 개인적으로 이용하거나 가정처럼 한정된 범위에서 이용하려고 복제하는 것을 허용합니다. 추출한 음원을 온라인에 올리는 것까지 허용하는 조항은 아닙니다. 접근을 막는 기술적 보호조치를 권한 없이 푸는 행위는 같은 법 제104조의2가 금지합니다. 법률 조언이 아닙니다.

## MediaKit으로 아이폰에서 추출

Lagerland Apps가 만든 [MediaKit](/ko/apps/mediakit/) 앱은 단축어를 만들 필요 없이 ‘오디오 추출’ 도구로 영상의 소리를 기기 안에서 꺼냅니다. 저장 형식은 M4A(AAC), WAV, AIFF, ALAC, CAF이고 MP3는 만들지 않습니다. 말소리를 글로 옮기는 ‘받아쓰기’ 도구도 있습니다. 두 도구 모두 설치 후 3일은 결제 없이 써 보고, 그 뒤에는 Pro가 필요합니다(월 {P_MONTHLY@mediakit}, 연 {P_YEARLY@mediakit}, 평생 이용권 {P_LIFETIME@mediakit}).

영상 형식만 바꾸려면 [MOV를 MP4로 바꾸기](/ko/journal/mov-to-mp4/), 영상이 커서 보낼 수 없다면 [메일로 동영상 보내기](/ko/journal/compress-a-video-for-email/)를 봅니다.

## 출처

2026년 12월 30일 확인했습니다. 단축어 순서는 iOS 27.3에서 영상 하나로 실행해 봤습니다.

- [Apple: QuickTime Player에서 동영상 내보내기](https://support.apple.com/ko-kr/guide/quicktime-player/qtp20e395859/mac), [자동화 팁](https://support.apple.com/ko-kr/guide/quicktime-player/qtp797f6599f/mac)
- [Apple: Mac에서 M4A 파일을 MP3로 변환하기](https://support.apple.com/ko-kr/120493), [노래를 다른 파일 포맷으로 변환하기](https://support.apple.com/ko-kr/108961)
- [Apple: iPhone 또는 iPad에서 단축어 생성하기](https://support.apple.com/ko-kr/guide/shortcuts/apd84c576f8c/ios)
- [Apple: iPhone에서 사진 및 비디오 공유하기](https://support.apple.com/ko-kr/guide/iphone/iphf28f17237/ios), [비디오 길이 다듬기](https://support.apple.com/ko-kr/guide/iphone/iph1d1344a2d/ios)
- [Apple: iPhone의 iMovie에서 비디오 클립의 오디오 추가하기](https://support.apple.com/ko-kr/guide/imovie-iphone/kna60516e1c7/ios)
- [국가법령정보센터: 저작권법](https://www.law.go.kr/법령/저작권법)
- VideoLAN: [VLC](https://www.videolan.org/vlc/), [변환 순서](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (영문), [변환 프로필](https://github.com/videolan/vlc/blob/3.0.x/modules/gui/qt/components/sout/profiles.hpp){: hreflang="en"} (영문), [한국어 번역 파일](https://github.com/videolan/vlc/blob/3.0.x/po/ko.po){: hreflang="en"} (영문)
- [FFmpeg 문서](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문)
