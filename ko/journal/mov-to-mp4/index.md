---
lang: ko
layout: journal
slug: mov-to-mp4
permalink: /ko/journal/mov-to-mp4/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "MOV MP4 변환: 맥북과 아이폰에서 무료로 바꾸는 법"
seo:
  title: "MOV MP4 변환 방법 | 맥·아이폰"
  description: "MOV MP4 변환은 코덱이 H.264라면 Mac에서 확장자를 mp4로 바꾸면 됩니다. 다른 코덱은 무료 iMovie로 내보냅니다."
  keywords:
    - mov mp4 변환
    - mov mp4 변환 맥북
    - mov mp4 변환 아이폰
    - mov mp4 변환 무료
    - mov mp4 차이
    - mov mp4 변환 화질
    - mov mp4 변환 방법
lede: "확장자만 mp4로 바꿔도 되는 MOV가 있고, 다시 인코딩해야 하는 MOV가 있습니다. 어느 쪽인지는 안에 든 영상 코덱을 보면 압니다."
quick_answer: "MOV MP4 변환은 영상 코덱부터 확인합니다. H.264로 된 MOV는 Mac에서 확장자를 mp4로 바꾸면 되고, 다른 코덱은 무료 앱 iMovie에서 MP4로 내보냅니다. iCloud 사진을 쓴다면 아이폰이나 윈도우 PC의 브라우저로 iCloud.com에 들어가 MP4(H.264)로 내려받을 수도 있습니다."
excerpt: "H.264로 된 MOV는 Mac에서 확장자만 바꿔도 됩니다. 다른 코덱은 무료 앱 iMovie에서 MP4로 내보냅니다."
faq:
  - q: "MOV와 MP4는 뭐가 다른가요?"
    a: "둘 다 영상과 소리를 한 파일에 담는 컨테이너이지만 규격이 다릅니다. MOV는 Apple이 QuickTime용으로 만든 형식이고, MP4는 여기서 나온 ISO 기본 미디어 파일 형식을 바탕으로 합니다. 뿌리가 같아도 완전히 호환되지는 않습니다."
  - q: "확장자만 mp4로 바꿔도 변환되나요?"
    a: "네, H.264 코덱을 쓰는 MOV라면 됩니다. Apple이 안내하는 방법이고 해상도와 용량은 그대로입니다. 다른 코덱을 쓰는 MOV는 iMovie로 변환합니다."
  - q: "QuickTime Player로 MP4를 만들 수 있나요?"
    a: "아니요. QuickTime Player는 동영상을 H.264나 HEVC 코덱의 MOV로만 내보냅니다. MP4가 필요하면 iMovie를 쓰거나, H.264 MOV로 내보낸 뒤 확장자를 바꿉니다."
  - q: "무료로 MOV를 MP4로 바꿀 수 있나요?"
    a: "네. Mac에서는 확장자 변경과 iMovie가 모두 무료입니다. iCloud 사진을 쓴다면 iCloud.com에서 MP4로 내려받고, 윈도우에서는 무료 VLC로 변환합니다."
mentioned_apps:
  - mediakit
read_time: "읽는 시간 2분"
---
MOV를 MP4로 바꾸는 방법은 파일 안의 영상 코덱에 따라 다릅니다. H.264라면 Mac에서 확장자만 바꾸면 되고, 다른 코덱이면 [iMovie로 변환합니다](https://support.apple.com/ko-kr/120755).

| 상황 | 방법 |
|---|---|
| H.264로 된 MOV, Mac | 확장자를 mp4로 바꾸기 |
| 다른 코덱의 MOV, Mac | iMovie에서 ‘파일 내보내기’ |
| iCloud 사진에 있는 영상 | iCloud.com에서 MP4(H.264)로 내려받기 |
| 윈도우 PC에 있는 파일 | VLC로 변환하기 |
| 앞으로 찍을 영상 | 카메라 포맷을 ‘높은 호환성’으로 바꾸기 |
| 명령어를 쓸 수 있을 때 | FFmpeg로 컨테이너만 바꾸기 |

## MOV와 MP4의 차이

MOV와 MP4는 영상과 소리를 함께 담는 상자, 곧 컨테이너입니다. 상자 안의 영상을 어떤 코덱으로 압축했는지는 확장자만 봐서는 알 수 없습니다. MP4는 Apple의 QuickTime 형식(MOV)에서 나온 ISO 기본 미디어 파일 형식을 바탕으로 하지만, 두 형식에는 [차이가 있어 완전히 호환되지는 않습니다](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers){: hreflang="en"} (영문).

확장자를 바꿔도 안에 든 코덱은 그대로입니다. 영상을 받는 사이트나 앱이 그 코덱을 읽지 못하면 .mp4로 바꿔도 열리지 않고, 이때는 다시 인코딩해야 합니다.

## Mac에서 MOV를 MP4로 변환하는 방법

Finder에서 파일을 선택하고 파일 > 정보 가져오기를 엽니다. ‘추가 정보’의 코덱에 H.264가 있으면 [확장자만 바꿉니다](https://support.apple.com/ko-kr/120755).

1. 원본을 남기려면 파일을 Control-클릭하고 ‘복제’를 골라 사본을 만듭니다.
2. 파일을 Control-클릭하고 ‘이름 변경’을 고릅니다.
3. 마침표 뒤를 mp4로 고치고 return 키를 누릅니다.
4. 확인 창이 뜨면 ‘.mp4 사용’을 선택합니다.

해상도와 용량은 원본과 같습니다. 이렇게 바꾼 파일이 사이트나 앱에 올라가지 않으면 원본 MOV를 iMovie로 변환합니다.

코덱이 H.264가 아닐 때도 [무료 앱 iMovie](https://www.apple.com/kr/imovie/)를 씁니다.

1. 프로젝트 보기에서 ‘신규 생성’을 클릭하고 ‘동영상’을 고릅니다.
2. 가져오기 버튼으로 MOV를 불러온 뒤 편집 > 동영상에 추가를 선택합니다.
3. 공유 버튼을 클릭하고 ‘파일 내보내기’를 고릅니다.
4. ‘다음’을 클릭해 저장할 위치를 정하고 ‘저장’을 클릭합니다.

용량까지 줄이려면 ‘다음’을 클릭하기 전에 ‘품질’을 ‘중간’이나 ‘낮음’으로 바꾸거나 해상도를 낮춥니다. 다시 인코딩하면 [대개 화질이 떨어지므로](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문) 원본은 남겨 둡니다.

QuickTime Player는 동영상을 [MP4로 내보내지 않고](https://support.apple.com/ko-kr/guide/quicktime-player/qtp20e395859/mac) MOV로만 저장합니다. 다만 HEVC 영상을 H.264 MOV로 바꾸는 데는 쓸 만합니다. 파일 > 다음으로 내보내기에서 4K나 1080p를 고르고 포맷을 ‘더 향상된 호환성’으로 정한 뒤, 저장된 MOV의 확장자를 바꿉니다.

## 아이폰에서 MOV MP4 변환

iCloud 사진을 쓴다면 브라우저에서 icloud.com/photos에 로그인합니다. 영상을 선택하고 더 보기 버튼의 ‘다운로드 옵션 더 보기’에서 ‘가장 호환성 높음’을 고르면 [MP4(H.264)로 내려받습니다](https://support.apple.com/ko-kr/111762). iPad와 Mac, 윈도우 PC에서도 같은 방법을 씁니다.

사진 앱 공유 화면의 ‘옵션’에 있는 [‘호환성 가장 높음’](https://support.apple.com/ko-kr/guide/iphone/iphf28f17237/ios)은 동영상을 MOV로 변환합니다. MP4가 꼭 필요할 때는 맞지 않습니다.

앞으로 찍을 영상은 설정 > 카메라 > 포맷에서 ‘높은 호환성’을 고르면 [H.264로 녹화됩니다](https://support.apple.com/ko-kr/116944). H.264 MOV로 찍어 두면 Mac에서는 확장자만 바꿔 MP4로 쓸 수 있습니다.

## 윈도우에서 MOV를 MP4로 바꾸기

윈도우에서는 무료 플레이어 [VLC](https://www.videolan.org/vlc/)의 변환 기능을 씁니다. 메뉴 순서는 [MKV를 MP4로 바꾸는 방법](/ko/journal/mkv-to-mp4/)에 나온 것과 같습니다. 재생만 하려는데 HEVC(H.265) 영상이 열리지 않는다면 Microsoft Store의 [HEVC 확장](https://support.microsoft.com/ko-kr/windows/codecs-in-media-player-d5c2cdcd-83a2-4805-abb0-c6888138e456)이 필요할 수 있습니다.

## 화질 손실 없이 바꾸는 FFmpeg

명령어에 익숙하다면 무료 도구 FFmpeg로 영상과 소리를 그대로 옮겨 담습니다.

```
ffmpeg -i input.mov -c copy output.mp4
```

`-c copy`는 디코딩과 인코딩을 건너뛰는 옵션이라 [빠르고 화질 손실이 없습니다](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문). MP4에 필요한 정보가 원본에 없으면 실패할 수 있습니다.

## MediaKit 앱으로 변환하기

Lagerland Apps가 만든 [MediaKit 앱](/ko/apps/mediakit/)은 파일을 올리지 않고 iPhone, iPad, Mac 안에서 동영상을 MP4, MOV, M4V로 변환합니다. 설치 후 3일 동안은 결제 없이 한 번에 파일 하나씩 내보내고, 그 뒤 동영상 변환에는 Pro(월 {P_MONTHLY@mediakit}, 연 {P_YEARLY@mediakit}, 평생 이용권 {P_LIFETIME@mediakit})가 필요합니다. WebM 동영상은 지원하지 않고, 윈도우용 앱도 없습니다.

형식보다 용량이 문제라면 [화질을 지키는 동영상 압축](/ko/journal/compress-video-without-losing-quality/)을, 어떤 코덱으로 내보낼지 고민이라면 [H.264와 H.265의 차이](/ko/journal/h264-or-h265/)를 보면 됩니다. 온라인 변환 사이트를 쓸 생각이라면 [CloudConvert 비교](/ko/alternatives/cloudconvert/)에 무료 한도와 파일 처리 방식이 나와 있습니다.

## 출처

2026년 12월 30일 확인했습니다.

- [Mac에서 MOV 파일을 MP4 파일로 변환하기 (Apple)](https://support.apple.com/ko-kr/120755)
- [QuickTime Player로 동영상 내보내기 (Apple)](https://support.apple.com/ko-kr/guide/quicktime-player/qtp20e395859/mac)
- [iCloud 사진 및 비디오 다운로드하기 (Apple)](https://support.apple.com/ko-kr/111762)
- [iPhone에서 사진과 비디오 공유하기 (Apple)](https://support.apple.com/ko-kr/guide/iphone/iphf28f17237/ios)
- [Apple 기기에서 HEIF 또는 HEVC 미디어 사용하기 (Apple)](https://support.apple.com/ko-kr/116944)
- [iMovie (Apple)](https://www.apple.com/kr/imovie/)
- [미디어 플레이어의 코덱 (Microsoft)](https://support.microsoft.com/ko-kr/windows/codecs-in-media-player-d5c2cdcd-83a2-4805-abb0-c6888138e456)
- [VLC media player (VideoLAN)](https://www.videolan.org/vlc/)
- [미디어 컨테이너 형식 (MDN)](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers){: hreflang="en"} (영문)
- [FFmpeg 문서](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문)
