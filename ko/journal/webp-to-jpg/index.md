---
lang: ko
layout: journal
slug: webp-to-jpg
permalink: /ko/journal/webp-to-jpg/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "WebP JPG 변환 방법: 확장자만 바꾸면 안 되는 이유"
seo:
  title: "WebP JPG 변환 방법 | 맥·윈도우·아이폰"
  description: "WebP JPG 변환은 맥은 Finder의 ‘이미지 변환’, 윈도우는 그림판이나 XnConvert로 합니다. 확장자만 바꾸면 그대로 WebP입니다."
  keywords:
    - webp jpg 변환
    - webp jpg 변환 방법
    - webp jpg 일괄 변환
    - webp 파일 jpg 변환
    - webp png 변환
    - webp jpg 변환 메모장
    - webp 파일이란
lede: "저장한 그림이 WebP라서 첨부되지 않을 때가 있습니다. 사진이면 JPG로, 투명 배경이나 글자가 있으면 PNG로 바꿉니다."
quick_answer: "WebP JPG 변환은 이미지를 JPEG로 다시 저장하는 작업이라, 확장자만 .jpg로 바꾸면 변환되지 않습니다. 맥은 Finder ‘빠른 동작’의 ‘이미지 변환’이나 미리보기 앱, 윈도우는 그림판이나 무료 XnConvert를 씁니다. 아이폰은 파일 앱에서 WebP를 길게 터치해 ‘빠른 동작’의 ‘이미지 변환’을 씁니다."
excerpt: "WebP는 JPG나 PNG로 다시 저장해야 바뀝니다. Mac, Windows, iPhone에서 바꾸는 순서를 안내합니다."
faq:
  - q: "WebP 파일은 무엇인가요?"
    a: "Google이 내놓은 웹용 이미지 형식입니다. 손실 압축과 무손실 압축을 모두 지원하고 투명 배경과 애니메이션도 담습니다."
  - q: "확장자를 jpg로 바꾸거나 메모장을 쓰면 되나요?"
    a: "아니요. 메모장에 ren 명령을 적어 배치 파일로 실행하는 방법도 파일 이름만 한꺼번에 바꿉니다. 안의 데이터는 WebP 그대로이므로 이미지 앱에서 JPEG로 다시 저장해야 합니다."
  - q: "WebP를 PNG로 바꾸는 편이 나은 경우가 있나요?"
    a: "네. 투명 배경이 있거나 글자, 도표, 화면 캡처라면 PNG가 낫습니다. JPG는 투명도를 담지 못하고 글자 가장자리가 번져 보일 수 있습니다."
  - q: "여러 WebP를 한꺼번에 바꿀 수 있나요?"
    a: "네. Mac에서는 미리보기 앱의 한 윈도우에 파일을 모두 열고 사이드바에서 함께 선택해 내보냅니다. Windows에서는 일괄 변환 프로그램 XnConvert를 쓰며, 개인 용도는 무료입니다."
mentioned_apps:
  - mediakit
read_time: "읽는 시간 2분"
---
WebP를 JPG로 바꾸려면 이미지를 JPEG로 다시 저장해야 합니다. WebP는 JPEG와 [압축 방식이 다른 형식](https://developers.google.com/speed/webp?hl=ko)이라, 확장자만 .jpg로 고친 파일은 여전히 WebP입니다.

## JPG와 PNG 중 무엇으로 바꾸나요?

| 원본 WebP | 바꿀 형식 | 이유 |
|---|---|---|
| 사진 | JPG | 사진에 알맞고 지원하는 곳이 많음 |
| 투명 배경 | PNG | JPG는 투명도를 담지 못함 |
| 글자, 도표, 화면 캡처 | PNG | 무손실이라 가장자리가 번지지 않음 |
| 움직이는 이미지 | JPG는 피하기 | JPG로 저장하면 정지 이미지가 됨 |

투명도와 선명도는 [MDN 이미지 형식 안내](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types){: hreflang="en"} (영문)를 기준으로 했습니다. JPG는 이미지 정보를 일부 버려 용량을 줄이는 [손실 압축](https://web.dev/learn/images/jpeg?hl=ko)이므로 원본 WebP는 남겨 둡니다.

## Mac에서 WebP JPG 변환하는 방법

한두 장은 Finder에서 처리합니다. 파일을 Control-클릭하고 ‘빠른 동작’의 ‘더 보기’, ‘이미지 변환’ 순서로 들어가 [JPEG 포맷과 크기를 고릅니다](https://support.apple.com/ko-kr/guide/mac-help/mchl97ff9142/mac).

미리보기 앱에서는 파일을 열고 파일 > 내보내기를 고른 다음, 포맷 메뉴에서 [JPEG를 선택해 저장합니다](https://support.apple.com/ko-kr/guide/preview/prvw1012/mac). 품질도 이때 조절합니다.

여러 장을 일괄 변환할 때는 파일을 한 윈도우에서 열고 사이드바에서 모두 선택한 뒤 같은 방법으로 내보냅니다. 파일이 따로따로 열리면 미리보기 > 설정 > 이미지에서 [‘파일 그룹을 동일한 윈도우에서 열기’](https://support.apple.com/ko-kr/guide/preview/prvw1085/mac)를 고릅니다.

## 윈도우에서 WebP를 JPG로 바꾸기

한두 장이면 그림판에서 WebP를 열어 JPEG로 저장합니다. 그림판은 [PNG, JPEG, BMP, GIF 같은 형식으로 저장](https://www.microsoft.com/ko-kr/windows/paint)하는 기능이 있습니다.

그림판에서 열리지 않거나 여러 장을 한꺼번에 바꿀 때는 [XnConvert](https://www.xnview.com/en/xnconvert/){: hreflang="en"} (영문)가 편합니다. WebP와 JPEG를 모두 지원하는 일괄 변환 프로그램이고, 개인과 교육 용도는 무료입니다. 쓰는 순서는 [XnConvert 사용법](/ko/alternatives/xnconvert/)에 있습니다.

## 메모장으로 WebP를 JPG로 바꿀 수 있나요?

바꿀 수 없습니다. 메모장에 `ren *.webp *.jpg`를 적어 배치 파일(.bat)로 실행하면 확장자는 한꺼번에 .jpg가 됩니다. 하지만 [ren은 파일 이름만 바꾸는 명령](https://learn.microsoft.com/ko-kr/windows-server/administration/windows-commands/ren)이라 이미지는 WebP 그대로입니다. 이렇게 이름만 바꾼 파일은 프로그램에 따라 열리기도 하지만, 파일 내용을 검사하는 사이트에서는 거부될 수 있습니다.

## 아이폰에서 WebP를 JPG로 바꾸기

파일 앱에 있는 ‘이미지 변환’으로 바꿉니다. iOS 27.3에서 WebP 파일로 직접 해 본 순서입니다.

1. 사진 앱에 있는 WebP는 공유 버튼을 탭하고 ‘파일에 저장’을 골라 파일 앱으로 옮깁니다.
2. 파일 앱에서 WebP를 길게 터치하고 ‘빠른 동작’에서 ‘이미지 변환’을 탭합니다.
3. JPEG를 고르고 이미지 크기를 정합니다. 원본 크기를 고르면 픽셀 수가 그대로 유지됩니다.

같은 폴더에 확장자가 .jpeg인 새 파일이 생기고 WebP 원본도 남습니다. 미리보기 앱으로는 바꿀 수 없습니다. WebP를 복사해도 ‘클립보드에서 신규 생성’이 켜지지 않습니다.

## WebP 파일이 안 열릴 때

WebP는 [Chrome, Edge, Firefox, Safari 14 이상(iOS 14, macOS Big Sur 이상)](https://developers.google.com/speed/webp/faq?hl=ko)에서 열립니다. 다른 프로그램에서 안 열리는 파일도 브라우저 창에 끌어다 놓으면 볼 수 있습니다. 윈도우 사진 뷰어도 [WebP를 지원합니다](https://support.microsoft.com/ko-kr/windows/apps/photos/view-photos-with-photo-viewer). 브라우저에서는 잘 보이는데 특정 사이트에만 올라가지 않는다면 JPG로 바꿔 올려 봅니다.

## JPG로 바꾸면 용량이 커지나요?

커질 수 있습니다. Google에 따르면 손실 WebP는 비슷한 품질의 [JPEG보다 25~34%, 무손실 WebP는 PNG보다 26% 작습니다](https://developers.google.com/speed/webp?hl=ko). AVIF는 WebP보다 [압축률이 조금 더 높지만](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types){: hreflang="en"} (영문) 지원하는 브라우저가 더 적습니다. AVIF 파일도 Mac에서는 위와 같은 방법으로 JPG로 바꿉니다.

## MediaKit 앱으로 WebP 변환하기

Lagerland Apps가 만든 [MediaKit 앱](/ko/apps/mediakit/)은 WebP와 AVIF 이미지를 불러와 iPhone, iPad, Mac 안에서 JPG나 PNG로 바꿉니다. 설치 후 3일 동안은 결제 없이 한 번에 파일 하나씩 내보내고, 그 뒤 이미지 변환과 일괄 처리에는 Pro(월 {P_MONTHLY@mediakit}, 연 {P_YEARLY@mediakit}, 평생 이용권 {P_LIFETIME@mediakit})가 필요합니다. 웹 페이지에서 이미지를 직접 가져오지는 않으므로 파일을 먼저 저장해 둡니다.

바꾼 파일이 너무 크면 [이미지 용량 줄이기](/ko/journal/compress-images/)를, 픽셀 크기를 맞춰야 하면 [사진 크기 조절](/ko/journal/resize-images/)을 보면 됩니다. iPhone 카메라로 찍은 HEIC 사진은 [HEIC를 JPG로 바꾸는 방법](/ko/journal/heic-to-jpg-on-iphone/)에서 따로 다룹니다.

## 출처

2026년 12월 30일 확인했습니다.

- [웹용 이미지 형식 WebP (Google)](https://developers.google.com/speed/webp?hl=ko)
- [WebP 자주 묻는 질문 (Google)](https://developers.google.com/speed/webp/faq?hl=ko)
- [이미지 파일 형식 안내 (MDN)](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Image_types){: hreflang="en"} (영문)
- [이미지 형식: JPEG (web.dev)](https://web.dev/learn/images/jpeg?hl=ko)
- [Mac의 Finder에서 빠른 동작 수행하기 (Apple)](https://support.apple.com/ko-kr/guide/mac-help/mchl97ff9142/mac)
- [Mac 미리보기에서 이미지 파일 유형 변환하기 (Apple)](https://support.apple.com/ko-kr/guide/preview/prvw1012/mac)
- [Mac 미리보기에서 여러 이미지 파일 열기 (Apple)](https://support.apple.com/ko-kr/guide/preview/prvw1085/mac)
- [그림판 (Microsoft)](https://www.microsoft.com/ko-kr/windows/paint)
- [ren 명령 (Microsoft Learn)](https://learn.microsoft.com/ko-kr/windows-server/administration/windows-commands/ren)
- [Windows 사진 뷰어로 사진 보기 (Microsoft)](https://support.microsoft.com/ko-kr/windows/apps/photos/view-photos-with-photo-viewer)
- [XnConvert (XnView)](https://www.xnview.com/en/xnconvert/){: hreflang="en"} (영문)
