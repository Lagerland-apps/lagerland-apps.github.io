---
lang: ko
layout: journal
slug: h264-or-h265
permalink: /ko/journal/h264-or-h265/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "HEVC 코덱이란? H.264와 H.265의 차이, 용량, 화질"
seo:
  title: "HEVC 코덱이란? H.264 H.265 차이"
  description: "HEVC 코덱은 H.265의 다른 이름으로, H.264의 절반 비트레이트로 비슷한 화질을 냅니다. 재생이 안 될 때 할 일과 아이폰 설정도 담았습니다."
  keywords:
    - hevc 코덱
    - h264 h265 차이
    - h264 h265 화질 차이
    - h265 코덱
    - hevc 코덱이 필요합니다
    - hevc 코덱 무료
    - hevc 코덱 변환
lede: "같은 영상도 H.264와 H.265 중 무엇으로 저장하느냐에 따라 용량과 재생되는 기기가 달라집니다. 보관할 영상과 남에게 보낼 영상은 고르는 기준이 다릅니다."
quick_answer: "HEVC 코덱은 H.265의 다른 이름입니다. 국제전기통신연합(ITU)은 H.265가 H.264의 절반 비트레이트면 된다고 밝혔습니다. 용량을 줄여 보관하려면 H.265, 상대의 기기를 모르면 H.264가 안전합니다. 윈도우에서 HEVC 코덱이 필요하다는 메시지가 뜨면 Microsoft Store에서 HEVC 확장을 설치하거나 영상을 H.264로 바꿉니다."
excerpt: "H.264와 H.265(HEVC)의 용량, 화질, 재생 기기, iPhone 설정을 비교했습니다."
faq:
  - q: "HEVC 코덱이란 무엇인가요?"
    a: "H.265의 다른 이름으로, High Efficiency Video Coding의 약자입니다. iPhone 카메라 포맷이 ‘고효율성’이면 동영상이 이 코덱으로 저장됩니다."
  - q: "H.264와 H.265는 화질이 다른가요?"
    a: "같은 비트레이트라면 압축 효율이 높은 H.265가 유리합니다. 이미 H.264로 저장한 영상을 H.265로 바꿔도 화질이 좋아지지는 않습니다."
  - q: "“HEVC 코덱이 필요합니다”라는 메시지가 뜨면 어떻게 하나요?"
    a: "Microsoft Store에서 HEVC 확장을 설치합니다. Microsoft 안내에 적힌 가격은 0.99달러입니다. 설치하지 않으려면 HEVC를 지원하는 무료 플레이어 VLC로 열거나 영상을 H.264로 바꿉니다."
  - q: "AV1은 H.265보다 좋은가요?"
    a: "압축 효율만 보면 그렇습니다. AV1을 만든 Alliance for Open Media는 다른 코덱보다 압축 효율이 30% 높다고 밝힙니다. 다만 재생과 촬영 지원은 기기마다 다릅니다."
mentioned_apps:
  - mediakit
read_time: "읽는 시간 2분"
---

H.264(AVC)와 H.265(HEVC)는 동영상을 압축하는 방식, 곧 코덱입니다. H.265는 압축 효율이 높아 비슷한 화질을 더 작은 용량에 담지만, 오래된 기기나 프로그램에서는 재생되지 않을 수 있습니다.

| 구분 | H.264 | H.265 |
|---|---|---|
| 다른 이름 | AVC | HEVC |
| 같은 화질에 필요한 비트레이트 | 기준 | H.264의 절반(ITU 발표) |
| Apple 기기 | 지원 | iOS 11, macOS High Sierra 10.13 이상 |
| Windows | 기본 지원 | 확장 설치가 필요할 수 있음 |
| iPhone 카메라 포맷 | ‘높은 호환성’ | ‘고효율성’ |
| 어울리는 용도 | 남에게 보내기, 업로드 | 내 기기에 보관 |

## H.264와 H.265의 차이

ITU는 2013년 1월 [보도자료](https://www.itu.int/net/pressoffice/press_releases/2013/01.aspx){: hreflang="en"} (영문)에서 새 규격 H.265가 앞선 H.264의 절반 비트레이트면 된다고 발표했습니다. [Apple](https://support.apple.com/ko-kr/116944)도 HEVC가 H.264보다 압축률이 높아, 같은 화질을 유지하면서 저장 공간을 덜 쓴다고 설명합니다.

MP4나 MOV는 영상을 담는 파일 형식이고 코덱과는 별개입니다. 확장자가 똑같이 mp4여도 안에 든 영상은 H.264일 수도, H.265일 수도 있습니다. 파일 형식을 바꾸는 방법은 [MOV를 MP4로 바꾸기](/ko/journal/mov-to-mp4/)에 있습니다.

## H.265의 용량과 화질

화질을 똑같이 맞추면 H.265는 비트레이트를 낮출 수 있어 파일이 작아집니다. 비트레이트를 똑같이 맞추면 H.265의 화질이 더 낫습니다.

예를 들어 YouTube가 [1080p 24~30fps 영상에 권하는](https://support.google.com/youtube/answer/1722171?hl=ko) H.264 비트레이트 8Mbps는 소리를 빼고 1분에 약 60MB입니다. ITU가 말한 비율을 그대로 적용하면 H.265로는 30MB 안팎이 됩니다. 실제 크기는 장면과 설정에 따라 달라집니다.

이미 H.264로 저장한 영상을 H.265로 다시 압축하면 용량은 줄일 수 있어도 화질은 좋아지지 않습니다. 다시 인코딩하면 대개 [화질이 떨어지므로](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문) 원본은 남겨 둡니다. 화질 손실을 줄이는 설정은 [화질을 지키는 동영상 압축](/ko/journal/compress-video-without-losing-quality/)에서 다룹니다.

## “HEVC 코덱이 필요합니다” 해결 방법

Windows는 H.264를 기본으로 지원하지만 H.265는 기본 목록에 없습니다. 기본 플레이어로 재생하려면 Microsoft Store에서 [HEVC Video Extension](https://support.microsoft.com/ko-kr/windows/codecs-in-media-player-d5c2cdcd-83a2-4805-abb0-c6888138e456)을 추가해야 할 수 있습니다. Microsoft의 Windows 10용 안내에 적힌 가격은 [0.99달러](https://support.microsoft.com/ko-kr/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type)입니다.

확장을 사지 않는 방법도 있습니다. 무료 플레이어 VLC는 3.0부터 [HEVC 하드웨어 디코딩을 지원합니다](https://www.videolan.org/vlc/releases/3.0.0.html){: hreflang="en"} (영문). 받는 사람이 Windows를 쓸지도 모른다면 처음부터 H.264로 보내는 편이 확실합니다.

iPhone을 USB로 PC에 연결해 영상을 가져오면 H.264로 [변환될 수 있습니다](https://support.apple.com/ko-kr/116944). 원본 코덱 그대로 옮기려면 설정 > 앱 > 사진에서 ‘원본 유지’를 고릅니다.

## 아이폰의 HEVC 설정

[설정 > 카메라 > 포맷](https://support.apple.com/ko-kr/116944)에서 고릅니다. ‘고효율성’은 HEVC로, ‘높은 호환성’은 H.264로 촬영합니다. HEVC 촬영은 iPhone 7 이후 모델에서 됩니다. 일부 구형 기기는 해상도와 프레임률에 따라 HEVC 지원 여부가 달라지는데, 1080p 60fps 이하일 때 더 폭넓게 호환됩니다.

이미 찍은 HEVC 영상은 Mac의 QuickTime Player에서 H.264로 바꿉니다. 영상을 열어 파일 > 다음으로 내보내기를 고르고, ‘더 작은 파일 크기(HEVC)’를 ‘더 향상된 호환성(H.264)’으로 바꿔 저장합니다. 촬영 설정에 따라 용량이 얼마나 되는지는 [iPhone 동영상 용량](/ko/journal/iphone-video-file-size/) 표에 있습니다.

## YouTube에 올릴 코덱

[YouTube 고객센터](https://support.google.com/youtube/answer/1722171?hl=ko)는 MP4 컨테이너에 H.264 영상, AAC-LC나 Opus 같은 오디오를 권합니다. 권장 비트레이트는 SDR 기준으로 1080p 24~30fps가 8Mbps, 4K 24~30fps가 35~45Mbps입니다.

## AV1과의 차이

AV1은 [Alliance for Open Media](https://aomedia.org/av1-features/){: hreflang="en"} (영문)가 특허 사용료를 받지 않는 정책으로 만든 코덱입니다. 이 단체는 다른 코덱보다 압축 효율이 30% 높다고 밝힙니다. 지원은 기기마다 다릅니다. 예를 들어 iPhone 15 Pro는 [AV1을 재생하지만](https://support.apple.com/ko-kr/111829) 녹화 포맷은 HEVC, H.264, ProRes입니다.

## MediaKit 앱에서 H.264와 HEVC 변환

Lagerland Apps가 만든 [MediaKit 앱](/ko/apps/mediakit/)은 iPhone, iPad, Mac 안에서 동영상을 H.264, HEVC, ProRes 코덱의 MP4, MOV, M4V로 변환합니다(ProRes는 .mov로 저장). 설치 후 3일 동안은 결제 없이 한 번에 파일 하나씩 변환하고, 그 뒤 동영상 변환에는 Pro(월 {P_MONTHLY@mediakit}, 연 {P_YEARLY@mediakit}, 평생 이용권 {P_LIFETIME@mediakit})가 필요합니다. 윈도우용 앱은 없습니다.

## 출처

2026년 12월 30일 확인했습니다.

- [New video codec to ease pressure on global networks (ITU)](https://www.itu.int/net/pressoffice/press_releases/2013/01.aspx){: hreflang="en"} (영문)
- [Apple 기기에서 HEIF 또는 HEVC 미디어 사용하기 (Apple)](https://support.apple.com/ko-kr/116944)
- [iPhone 15 Pro 제품 사양 (Apple)](https://support.apple.com/ko-kr/111829)
- [미디어 플레이어의 코덱 (Microsoft)](https://support.microsoft.com/ko-kr/windows/codecs-in-media-player-d5c2cdcd-83a2-4805-abb0-c6888138e456)
- [사진 앱의 파일 형식 오류 안내 (Microsoft)](https://support.microsoft.com/ko-kr/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type)
- [VLC 3.0 출시 안내 (VideoLAN)](https://www.videolan.org/vlc/releases/3.0.0.html){: hreflang="en"} (영문)
- [권장 업로드 인코딩 설정 (YouTube 고객센터)](https://support.google.com/youtube/answer/1722171?hl=ko)
- [AV1 Features (Alliance for Open Media)](https://aomedia.org/av1-features/){: hreflang="en"} (영문)
- [FFmpeg 문서](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문)
