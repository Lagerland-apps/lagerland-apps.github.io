---
lang: ko
layout: journal
slug: mkv-to-mp4
permalink: /ko/journal/mkv-to-mp4/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "MKV MP4 변환: 화질 손실 없이 바꾸는 방법과 자막"
seo:
  title: "MKV MP4 변환 | 무료 방법과 자막"
  description: "MKV MP4 변환은 코덱이 맞으면 FFmpeg의 -c copy로 화질 손실 없이 됩니다. 맞지 않으면 무료 VLC로 다시 인코딩합니다."
  keywords:
    - mkv mp4 변환
    - mkv mp4 변환 무료
    - mkv mp4 변환 자막
    - mkv mp4 변환 프로그램
    - mkv mp4 변환 방법
    - mkv mp4 변환기
lede: "MKV가 안 열린다고 곧바로 다시 인코딩할 필요는 없습니다. 안에 든 코덱이 MP4와 맞으면 화질을 그대로 둔 채 빠르게 바꿀 수 있습니다."
quick_answer: "MKV MP4 변환은 안에 든 코덱이 MP4와 맞으면 다시 인코딩하지 않고 컨테이너만 바꾸면 됩니다. 무료 도구 FFmpeg에서 ffmpeg -i input.mkv -c copy output.mp4를 실행하면 빠르고 화질 손실이 없습니다. 코덱이 맞지 않으면 다시 인코딩해야 합니다. 자막은 옵션을 따로 넣어야 남습니다."
excerpt: "MKV에 무엇이 담기는지, 화질 손실 없이 MP4로 바꾸는 법과 자막 처리를 다룹니다."
faq:
  - q: "MKV 파일은 무엇인가요?"
    a: "영상, 오디오, 자막 트랙을 한 파일에 여러 개 담을 수 있는 Matroska 컨테이너 파일입니다. 압축 방식(코덱)이 따로 있어서 같은 MKV라도 안에 든 영상의 코덱은 서로 다를 수 있습니다."
  - q: "MKV를 MP4로 바꾸면 화질이 떨어지나요?"
    a: "컨테이너만 바꾸는 리먹스라면 화질이 그대로입니다. 다시 인코딩하면 대개 화질이 떨어지고, 그 정도와 용량은 설정에 따라 달라집니다."
  - q: "MKV의 자막은 MP4에도 남나요?"
    a: "그냥 변환하면 빠질 수 있습니다. FFmpeg는 MP4에 자막을 자동으로 넣지 않으므로 -c:s mov_text 옵션을 지정해야 하고, SRT처럼 글자로 된 자막만 이렇게 옮길 수 있습니다. 결과를 확인할 때까지 원본 MKV는 보관합니다."
  - q: "MKV를 변환하지 않고 재생할 수는 없나요?"
    a: "VLC로 바로 재생할 수 있습니다. MKV를 지원하는 무료 플레이어이고 Windows, Mac, Linux, iOS, Android용이 있습니다."
mentioned_apps:
  - mediakit
read_time: "읽는 시간 2분"
---
MKV를 MP4로 바꿀 때는 안에 든 코덱부터 확인합니다. 영상과 소리가 MP4에도 담기는 코덱이면 인코딩 없이 컨테이너만 바꾸면 되고, 아니면 다시 인코딩해야 합니다.

| 상황 | 방법 | 화질 |
|---|---|---|
| 코덱이 MP4와 맞음 | 리먹스(컨테이너만 교체) | 손실 없음 |
| 코덱이 맞지 않음 | 다시 인코딩 | 설정에 따라 다름 |
| 재생만 하면 됨 | VLC로 열기 | 원본 그대로 |

## MKV는 어떤 파일인가요?

MKV는 [Matroska](https://www.matroska.org/what_is_matroska.html){: hreflang="en"} (영문) 컨테이너 파일입니다. 영상, 오디오, 자막 트랙을 여러 개씩 넣고 챕터와 태그도 담습니다. MP4 역시 컨테이너이고, [H.264, AV1, VP9 영상과 AAC, MP3, FLAC, Opus 오디오](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers){: hreflang="en"} (영문)를 담습니다. [H.265 영상](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs){: hreflang="en"} (영문)도 들어갑니다.

코덱은 VLC에서 파일을 열고 ‘코덱 정보’를 보면 나옵니다. FFmpeg를 설치했다면 `ffmpeg -i input.mkv`만 실행해도 트랙마다 코덱이 표시됩니다.

확장자를 .mp4로 고쳐도 컨테이너는 MKV 그대로입니다. 아래 방법으로 옮겨 담아야 MP4가 됩니다.

## 화질 손실 없이 바꾸는 리먹스

[리먹스](https://docs.videolan.me/vlc-user/desktop/3.0/en/advanced/streaming/remuxing.html){: hreflang="en"} (영문)는 인코딩된 트랙을 그대로 두고 컨테이너만 바꾸는 작업입니다. 다시 인코딩할 때보다 훨씬 빠르고 용량도 거의 변하지 않습니다. 새 컨테이너가 원본 코덱을 지원할 때만 됩니다.

무료 오픈 소스 도구 [FFmpeg](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문)에서는 이렇게 입력합니다.

```
ffmpeg -i input.mkv -c copy output.mp4
```

`-c copy`는 디코딩과 인코딩을 건너뛰고 트랙을 복사하는 옵션입니다. 이 명령은 해상도가 가장 높은 영상 하나와 채널이 가장 많은 오디오 하나만 고릅니다. 음성 트랙이 여러 개인 파일이라면 `-c copy` 앞에 `-map 0:v -map 0:a`를 넣어 모두 옮깁니다.

코덱이 MP4에 맞지 않으면 복사가 실패할 수 있고, 그때는 다시 인코딩합니다.

## MKV MP4 변환 무료 프로그램: VLC

명령어가 낯설다면 [VLC](https://www.videolan.org/vlc/)로 변환합니다. MKV를 지원하는 무료 플레이어로, 컴퓨터용에는 파일 변환 기능이 들어 있습니다. 아래는 [VLC 설명서](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (영문)의 변환 순서이고, 메뉴 이름은 [한국어판](https://github.com/videolan/vlc/blob/3.0.x/po/ko.po){: hreflang="en"} (영문) 기준입니다.

1. ‘미디어’ 메뉴에서 ‘변환 / 저장하기’를 엽니다.
2. ‘추가하기’로 MKV를 고르고 ‘변환/저장하기’를 클릭합니다.
3. ‘대상 파일’에 저장할 위치와 이름을 적습니다.
4. ‘프로필’에서 ‘Video - H.264 + MP3 (MP4)’를 고릅니다.
5. ‘시작’을 클릭합니다.

이 [기본 프로필](https://github.com/videolan/vlc/blob/3.0.x/modules/gui/qt/components/sout/profiles.hpp){: hreflang="en"} (영문)은 영상을 H.264, 소리를 MP3로 다시 인코딩합니다. 화질을 그대로 두고 싶다면 앞의 리먹스를 씁니다.

보기만 할 파일은 변환하지 않고 VLC에서 바로 재생해도 됩니다. MKV가 기본 앱에서 열리지 않을 때 Apple도 그 형식을 지원하는 [다른 앱을 찾아보라고](https://support.apple.com/ko-kr/102644) 안내합니다.

## MKV MP4 변환할 때 자막 남기기

앞의 FFmpeg 명령만 쓰면 자막이 빠집니다. MP4에는 [기본 자막 인코더가 등록돼 있지 않아](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문) FFmpeg가 자막 트랙을 자동으로 고르지 않습니다. SRT나 ASS처럼 글자로 된 자막은 직접 지정해 넣습니다.

```
ffmpeg -i input.mkv -map 0:v -map 0:a -map 0:s -c copy -c:s mov_text output.mp4
```

영상과 소리는 그대로 복사하고 자막만 MP4용 형식(3GPP Timed Text)으로 바꾸는 명령입니다. 그림으로 된 PGS 자막은 이렇게 옮기지 못합니다. FFmpeg는 [PGS를 읽을 수만 있습니다](https://ffmpeg.org/general.html){: hreflang="en"} (영문).

플레이어에서 자막을 켜지 않아도 늘 보이게 하려면 영상에 자막을 입힙니다. 화면 위에 무언가를 겹치는 작업은 트랙 복사로 할 수 없어서 [영상을 다시 인코딩해야 합니다](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문). 어느 방법이든 변환한 파일에서 자막을 확인한 뒤에 원본 MKV를 지웁니다.

## MediaKit 앱으로 바꾸기

Lagerland Apps가 만든 [MediaKit 앱](/ko/apps/mediakit/)은 iPhone, iPad, Mac에서 MKV를 바로 열어 MP4, MOV, M4V로 변환합니다. 파일을 서버에 올리지 않습니다. 다만 MKV 안의 DTS, E-AC-3, MP3 오디오는 안내와 함께 빠지므로, 이런 음성이 든 파일은 다른 방법으로 바꿉니다. 설치 후 3일 동안은 결제 없이 한 번에 파일 하나씩 변환하고, 그 뒤에는 Pro(월 {P_MONTHLY@mediakit}, 연 {P_YEARLY@mediakit}, 평생 이용권 {P_LIFETIME@mediakit})가 필요합니다.

iPhone으로 찍은 영상은 [MOV를 MP4로 바꾸는 방법](/ko/journal/mov-to-mp4/)을, 다시 인코딩할 코덱을 고를 때는 [H.264와 H.265의 차이](/ko/journal/h264-or-h265/)를 보면 됩니다. 인코더 설정을 직접 다듬고 싶다면 [핸드브레이크 비교](/ko/alternatives/handbrake/)를 참고합니다.

## 출처

2026년 12월 30일 확인했습니다.

- [What is Matroska? (Matroska)](https://www.matroska.org/what_is_matroska.html){: hreflang="en"} (영문)
- [FFmpeg 문서](https://ffmpeg.org/ffmpeg.html){: hreflang="en"} (영문)
- [FFmpeg 지원 형식](https://ffmpeg.org/general.html){: hreflang="en"} (영문)
- [미디어 컨테이너 형식 (MDN)](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers){: hreflang="en"} (영문)
- [웹 동영상 코덱 (MDN)](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs){: hreflang="en"} (영문)
- [Remuxing a file (VLC 설명서)](https://docs.videolan.me/vlc-user/desktop/3.0/en/advanced/streaming/remuxing.html){: hreflang="en"} (영문)
- [Tips & Tricks (VLC 설명서)](https://docs.videolan.me/vlc-user/desktop/3.0/en/basic/tipsandtricks/index.html){: hreflang="en"} (영문)
- [VLC 한국어 번역 파일 (VideoLAN)](https://github.com/videolan/vlc/blob/3.0.x/po/ko.po){: hreflang="en"} (영문)
- [VLC 기본 변환 프로필 (VideoLAN)](https://github.com/videolan/vlc/blob/3.0.x/modules/gui/qt/components/sout/profiles.hpp){: hreflang="en"} (영문)
- [VLC media player (VideoLAN)](https://www.videolan.org/vlc/)
- [미디어 파일이 열리지 않는 경우 (Apple)](https://support.apple.com/ko-kr/102644)
