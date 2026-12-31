---
lang: ko
layout: journal
slug: compress-video-without-losing-quality
permalink: /ko/journal/compress-video-without-losing-quality/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "동영상 압축, 화질 차이가 덜 보이게 용량 줄이는 순서"
seo:
  title: "동영상 압축 방법: 화질 덜 잃고 줄이기"
  description: "동영상 압축은 화질을 조금 잃습니다. 필요 없는 부분을 자르고 해상도를 낮춘 뒤 HEVC로 내보내면 티가 덜 납니다. 4K 1분이 얼마나 작아지는지도 계산했습니다."
  keywords:
    - 동영상 압축
    - 동영상 압축 방법
    - 동영상 압축 용량 줄이기
    - 화질 저하 없이 동영상 용량 줄이기
    - 동영상 압축 무료
    - 영상 압축
lede: "용량을 줄이면 영상 정보도 일부 사라집니다. 무엇부터 덜어 내야 눈에 덜 띄는지 알면 해상도, 코덱, 비트레이트 중 어느 설정부터 손댈지 정할 수 있습니다."
quick_answer: "동영상 압축으로 용량을 크게 줄이면 화질도 조금 떨어집니다. 티가 덜 나게 하려면 필요 없는 부분을 먼저 자르고, 볼 화면에 맞게 해상도를 낮춘 뒤 HEVC로 내보냅니다. Apple에 따르면 4K 30fps HEVC는 1분에 175MB를 넘을 수 있는데, 1080p 8Mbps로 내보내면 계산상 약 61MB입니다."
excerpt: "자르기, 해상도, 코덱 순으로 줄입니다. 1분 영상이 얼마나 작아지는지도 계산했습니다."
faq:
  - q: "화질 저하 없이 동영상 용량을 줄일 수 있나요?"
    a: "크게 줄이면서 화질을 그대로 두기는 어렵습니다. 손실 없는 설정도 있지만 파일이 매우 커집니다. 화질 설정을 건드리지 않고 줄이려면 필요 없는 장면을 잘라 길이를 줄입니다."
  - q: "iPhone에서 동영상을 압축하려면 어떻게 하나요?"
    a: "필요 없는 부분을 사진 앱에서 다듬은 다음 iMovie에서 더 낮은 해상도로 내보내거나, 압축 앱에서 목표 크기를 지정합니다. 내보낸 뒤에는 같은 장면을 원본과 비교해 봅니다."
  - q: "무료로 압축할 수 있나요?"
    a: "네. iPhone에서는 App Store에서 무료로 받는 iMovie, Mac에서는 QuickTime Player, Windows에서는 Clipchamp로 해상도를 낮춰 내보냅니다. Clipchamp는 1080p까지 무료입니다. iPhone, iPad, Mac용 MediaKit 앱의 ‘동영상 압축’도 파일 하나씩이면 계속 무료입니다."
  - q: "HEVC와 H.264 중 어느 쪽이 화질이 좋나요?"
    a: "같은 용량이면 압축률이 높은 HEVC가 유리합니다. Apple은 HEVC가 저장 공간을 덜 쓰면서도 H.264와 같은 시각적 품질을 유지한다고 설명합니다. 다만 오래된 기기에서는 재생되지 않을 수 있습니다."
mentioned_apps:
  - mediakit
read_time: "읽는 시간 2분"
---

동영상을 크게 압축하면 화질도 조금 잃습니다. 그래서 원본과 나란히 봐도 차이를 알기 어려운 선까지만 줄이는 것이 목표입니다. 필요 없는 부분 자르기, 해상도 낮추기, 효율 좋은 코덱 고르기, 비트레이트 낮추기 순서로 시도하면 손실이 덜 드러납니다.

## 화질을 덜 잃는 압축 순서

1. 앞뒤의 필요 없는 부분을 자릅니다. 길이가 절반이면 같은 설정에서 용량도 거의 절반입니다. iPhone 사진 앱에서는 편집 화면에서 [영상 아래 프레임 뷰어의 양 끝을 드래그](https://support.apple.com/ko-kr/guide/iphone/iph1d1344a2d/ios)해 자릅니다.
2. 해상도를 낮춥니다. 휴대폰 화면으로만 볼 영상이라면 4K가 필요 없는 경우가 많습니다.
3. 코덱을 HEVC(H.265)로 바꿉니다. Apple에 따르면 HEVC는 [H.264보다 압축률이 높으면서 같은 시각적 품질](https://support.apple.com/ko-kr/116944)을 유지합니다. 받는 쪽 기기에서 재생되는지 먼저 확인합니다.
4. 품질이나 비트레이트를 조금씩 낮춥니다. 짧은 구간만 내보내 원본의 같은 장면과 비교합니다.

iPhone에서 ‘고효율성’으로 찍은 영상은 처음부터 HEVC입니다. 코덱으로는 더 줄일 여지가 거의 없으니 해상도나 비트레이트를 낮춥니다.

## 1분 영상은 얼마나 작아지나요?

| 압축 전(1분) | 내보내기 설정 | 압축 후(계산값) | 줄어드는 비율 |
|---|---|---|---|
| 4K 30fps, 175MB 이상 | 1080p, 8Mbps | 약 61MB | 약 65% 이상 |
| 4K 30fps, 175MB 이상 | 720p, 5Mbps | 약 38MB | 약 78% 이상 |
| 1080p, 70~105MB | 1080p, 8Mbps | 약 61MB | 약 13~42% |
| 1080p, 70~105MB | 720p, 5Mbps | 약 38MB | 약 45~63% |

압축 전 크기는 Apple이 안내하는 대략의 값입니다. 1080p는 [iPhone 동영상 압축 안내](https://support.apple.com/ko-kr/127765), 4K는 HEVC로 찍을 때 175MB를 넘을 수 있다는 [Final Cut Camera 안내](https://support.apple.com/ko-kr/guide/final-cut-camera/dev14d309a3f/ios)를 따랐습니다. 압축 후 크기는 직접 잰 값이 아닙니다. 영상 비트레이트에 오디오 128kbps를 더하고 60초를 곱해 계산했습니다(1MB는 1,000,000바이트).

영상 비트레이트는 [YouTube가 업로드용으로 권장하는 값](https://support.google.com/youtube/answer/1722171?hl=ko)을 빌렸습니다. H.264 MP4를 전제로 한 값이라 HEVC라면 더 낮춰도 화질을 지키기 쉽습니다. iMovie에서 720으로 내보낸 영상은 Apple 기준으로 1분에 19~27MB입니다.

## 압축하면 왜 화질이 떨어지나요?

압축은 영상의 세부 정보를 버려 용량을 줄입니다. 얼마나 버릴지는 비트레이트나 화질 값으로 정합니다. 변환 도구 [FFmpeg의 H.264 안내](https://trac.ffmpeg.org/wiki/Encode/H.264){: hreflang="en"} (영문)에 따르면 화질 값(CRF)은 0~51이며 낮을수록 화질이 좋고 0은 무손실입니다. 17이나 18이면 무손실은 아니지만 눈으로는 원본과 거의 같고, 값을 6 올리면 용량이 대략 절반이 됩니다.

무손실로 저장하면 파일이 매우 커지고, FFmpeg 계열이 아닌 플레이어는 대부분 재생하지 못합니다. H.265의 기본값은 28인데, [H.264의 23과 비슷한 화질에 용량은 절반쯤](https://trac.ffmpeg.org/wiki/Encode/H.265){: hreflang="en"} (영문)입니다.

## 아이폰, 맥, 윈도우에서 무료로 압축하기

iPhone에서는 Apple이 안내하는 대로 무료 앱 [iMovie에서 더 낮은 해상도로 내보냅니다](https://support.apple.com/ko-kr/127765). 녹화할 때의 설정에 따라 화질이 낮아질 수 있습니다. 처음부터 작게 찍는 설정과 설정별 용량은 [iPhone 동영상 용량](/ko/journal/iphone-video-file-size/)에서 확인합니다.

Mac에서는 QuickTime Player의 [파일 > 다음으로 내보내기](https://support.apple.com/ko-kr/guide/quicktime-player/qtp20e395859/mac)에서 해상도를 고릅니다. 4K나 1080p는 ‘더 작은 파일 크기’를 고르면 HEVC, ‘더 향상된 호환성’을 고르면 H.264로 나옵니다. 720p와 480p는 H.264만 되고, 결과 파일은 MP4가 아닌 MOV입니다.

Windows 11에는 Microsoft의 동영상 편집기 [Clipchamp가 설치되어 있습니다](https://support.microsoft.com/ko-kr/clipchamp/windows-photos-app/create-films-with-a-video-editor). 편집기 오른쪽 위의 [‘내보내기’에서 해상도를 고르면](https://support.microsoft.com/ko-kr/clipchamp/how-to-choose-the-right-export-resolution) 30fps MP4로 저장됩니다. [480p, 720p, 1080p는 무료](https://support.microsoft.com/ko-kr/clipchamp/what-format-is-my-video-exported-in)이고, 4K로 내보내려면 유료 구독이 필요합니다.

화질 값을 직접 조절하고 싶다면 Windows에서도 쓸 수 있는 무료 프로그램 HandBrake가 있습니다. 차이는 [MediaKit과 HandBrake 비교](/ko/alternatives/handbrake/)에 있습니다. 코덱 선택은 [H.264와 H.265 차이](/ko/journal/h264-or-h265/)에서, 메일에 붙일 수 있는 크기는 [메일 첨부 용량 제한](/ko/journal/compress-a-video-for-email/)에서 다룹니다.

## MediaKit 앱으로 원본과 비교하며 압축하기

Lagerland Apps가 만든 [MediaKit 앱](/ko/apps/mediakit/)의 ‘동영상 압축’에서는 품질 프리셋이나 목표 크기를 고릅니다. ‘실행’을 누르기 전에 예상 크기가 나오고, 끝나면 원본과 결과를 나란히 놓고 볼 수 있습니다. 압축은 iPhone, iPad, Mac 안에서 하고 영상을 업로드하지 않습니다. 파일 하나씩이면 계속 무료이고, WebM은 지원하지 않습니다.

## 출처

2026년 12월 30일 확인했습니다.

- [Apple: iPhone에서 비디오 압축하기](https://support.apple.com/ko-kr/127765), [HEIF 및 HEVC 미디어 사용하기](https://support.apple.com/ko-kr/116944), [비디오 길이 다듬기](https://support.apple.com/ko-kr/guide/iphone/iph1d1344a2d/ios)
- [Apple: Final Cut Camera에서 비디오 포맷 설정하기](https://support.apple.com/ko-kr/guide/final-cut-camera/dev14d309a3f/ios)
- [Apple: QuickTime Player로 동영상 내보내기](https://support.apple.com/ko-kr/guide/quicktime-player/qtp20e395859/mac)
- Microsoft: [Windows 11의 Clipchamp](https://support.microsoft.com/ko-kr/clipchamp/windows-photos-app/create-films-with-a-video-editor), [내보내기 해상도 고르기](https://support.microsoft.com/ko-kr/clipchamp/how-to-choose-the-right-export-resolution), [내보내기 형식과 무료 범위](https://support.microsoft.com/ko-kr/clipchamp/what-format-is-my-video-exported-in)
- [YouTube 고객센터: 권장 업로드 인코딩 설정](https://support.google.com/youtube/answer/1722171?hl=ko)
- FFmpeg: [H.264 인코딩](https://trac.ffmpeg.org/wiki/Encode/H.264){: hreflang="en"} (영문), [H.265 인코딩](https://trac.ffmpeg.org/wiki/Encode/H.265){: hreflang="en"} (영문)
