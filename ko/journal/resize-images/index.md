---
lang: ko
layout: journal
slug: resize-images
permalink: /ko/journal/resize-images/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "사진 크기 조절: cm, mm를 픽셀로 바꾸기"
seo:
  title: "사진 크기 조절 | cm·픽셀 계산"
  description: "사진 크기 조절은 cm를 2.54로 나누고 300을 곱한 픽셀 수에 맞춥니다. 3.5×4.5cm는 413×531픽셀입니다. 맥은 미리보기, 윈도우는 그림판에서 바꿉니다."
  keywords:
    - 사진 크기 조절
    - 사진 크기 조절 cm
    - 사진 크기 조절 픽셀
    - 사진 크기 조절 mm
    - 사진 크기 조절 맥
    - 증명사진 크기 조절
    - 사진 크기 줄이기
lede: "서류는 cm로, 업로드 창은 픽셀로 크기를 요구합니다. 300dpi로 정해 두면 계산 한 번으로 cm를 픽셀로 바꿀 수 있습니다."
quick_answer: "사진 크기 조절에서 cm를 픽셀로 바꾸려면 cm 값을 2.54로 나누고 300(dpi)을 곱합니다. 여권 사진 3.5×4.5cm는 413×531픽셀, 3×4cm는 354×472픽셀입니다. 맥은 미리보기 앱의 ‘도구’ > ‘크기 조절’, 아이폰은 미리보기 앱의 ‘크기 조절’, 윈도우는 그림판의 ‘크기 조정’에 이 값을 넣습니다."
excerpt: "여권 사진 3.5×4.5cm는 300dpi에서 413×531픽셀입니다. 환산표를 보고 Mac, Windows, iPhone에서 크기를 바꿉니다."
faq:
  - q: "3.5×4.5cm 사진은 몇 픽셀인가요?"
    a: "300dpi 기준으로 413×531픽셀입니다. 외교부도 온라인 여권 사진에 이 크기를 권장합니다."
  - q: "cm를 픽셀로 바꾸는 계산은 어떻게 하나요?"
    a: "cm 값을 2.54로 나누면 인치가 되고, 여기에 dpi를 곱하면 픽셀 수가 됩니다. 300dpi에서 3cm는 약 354픽셀입니다."
  - q: "맥에서 사진 크기를 바꾸려면 어떻게 하나요?"
    a: "미리보기 앱에서 이미지를 열고 ‘도구’ > ‘크기 조절’에서 너비와 높이를 입력합니다. ‘비율을 유지하여 크기 조절’을 켜면 찌그러지지 않습니다."
  - q: "아이폰에서도 사진 크기를 바꿀 수 있나요?"
    a: "네. iOS 26 이상의 미리보기 앱에서 더 보기 버튼 > ‘크기 조절’을 탭하고 폭과 높이를 정합니다."
mentioned_apps:
  - mediakit
read_time: "읽는 시간 2분"
---
사진 크기 조절을 cm로 요청받았다면 cm를 2.54로 나누고 300을 곱해 픽셀로 바꿉니다. 2.54cm가 1인치이고, 300은 1인치에 들어가는 픽셀 수(dpi)입니다. 외교부도 온라인 여권 사진에 [300dpi를 권장](https://www.passport.go.kr/home/kor/contents.do?menuPos=12)합니다.

| 크기 | 300dpi 픽셀 |
|---|---|
| 3×4cm | 354×472 |
| 3.5×4.5cm(여권) | 413×531 |
| 5×7cm | 591×827 |
| 10×15cm | 1181×1772 |
| A4(21×29.7cm) | 2480×3508 |

mm라면 25.4로 나눕니다. 35×45mm는 3.5×4.5cm와 같은 크기이므로 똑같이 413×531픽셀입니다.

여권, 주민등록증, 운전면허시험 사진은 크기가 모두 같습니다. [주민등록법 시행령 제36조](https://www.law.go.kr/법령/주민등록법시행령)와 [도로교통법 시행규칙 제57조](https://www.law.go.kr/법령/도로교통법시행규칙)도 가로 3.5cm, 세로 4.5cm로 정하고 있습니다. 셋 다 6개월 안에 찍은 사진을 내야 합니다.

## 크기를 바꾸기 전에 비율 맞추기

3×4cm는 가로세로 비율이 3:4이고 3.5×4.5cm는 7:9입니다. 비율이 다른 크기에 억지로 맞추면 얼굴이 납작해지거나 길쭉해집니다. 먼저 원하는 비율로 자르고, 그다음 크기를 바꿉니다. 여권 사진은 정수리부터 턱까지의 [머리 길이도 3.2~3.6cm](https://www.passport.go.kr/home/kor/contents.do?menuPos=32)여야 합니다. 300dpi로는 약 378~425픽셀입니다.

- iPhone: 미리보기 앱에서 이미지를 열고 선택 버튼([iOS 26](https://support.apple.com/ko-kr/guide/iphone/iphf1900dea2/26/ios/26)은 자르기 버튼)을 탭한 뒤, 파란색 핸들로 영역을 잡고 [‘자르기’](https://support.apple.com/ko-kr/guide/iphone/iphf1900dea2/ios) 탭하기
- Mac: 미리보기 앱의 마크업 도구 막대에서 직사각형 선택으로 남길 부분을 잡고 [자르기 버튼](https://support.apple.com/ko-kr/guide/preview/prvw2015/mac) 클릭하기

## 맥에서 사진 크기 조절

[Mac의 미리보기 앱](https://support.apple.com/ko-kr/guide/preview/prvw2015/mac)에서 이렇게 합니다.

1. 이미지를 열고 ‘도구’ > ‘크기 조절’을 선택합니다.
2. ‘비율을 유지하여 크기 조절’과 ‘이미지 리샘플’을 켭니다.
3. 너비나 높이에 픽셀 값을 입력합니다. cm로 넣으려면 옆의 팝업 메뉴에서 단위를 cm로 바꾸고 해상도를 300픽셀/인치로 맞춥니다.
4. ‘확인’을 클릭하고 저장합니다.

‘이미지 리샘플’을 끄면 세부 정보를 잃지 않는 대신 픽셀 수가 그대로이고 인쇄되는 크기만 달라집니다. 픽셀 수를 맞춰야 하는 업로드용 사진이라면 켜 둡니다. 여러 장은 한 윈도우에서 열고 사이드바에서 모두 선택해 한꺼번에 바꿉니다.

## 윈도우에서 사진 크기 조절

한 장이라면 [그림판](https://www.microsoft.com/ko-kr/windows/paint)으로 충분합니다. ‘홈’ 탭에서 ‘크기 조정’을 고르고 새 크기를 픽셀이나 백분율로 입력합니다. Windows 11 [사진 뷰어](https://support.microsoft.com/ko-kr/windows/apps/photos/view-photos-with-photo-viewer)에서도 ‘정보’를 열면 ‘이미지 크기 조정’이 있습니다.

여러 장이거나 같은 크기를 자주 쓴다면 Microsoft PowerToys에 들어 있는 [Image Resizer](https://learn.microsoft.com/ko-kr/windows/powertoys/image-resizer)가 편합니다. 413×531픽셀 같은 크기를 프리셋으로 저장해 두고, 파일 탐색기에서 이미지를 마우스 오른쪽 버튼으로 클릭해 적용합니다. ‘맞춤’은 비율을 지킨 채 지정한 크기 안에 넣고, ‘채우기’는 크기를 꽉 채우면서 남는 부분을 잘라 냅니다.

단위로 cm도 고를 수 있지만 업로드용이라면 픽셀로 넣습니다. 공개된 [소스 코드](https://github.com/microsoft/PowerToys/blob/main/src/modules/imageresizer/ui/Models/ResizeSize.cs){: hreflang="en"} (영문)를 보면 cm는 사진 파일에 적힌 dpi로 계산됩니다. 72dpi로 적힌 사진이라면 3.5×4.5cm로 바꿔도 약 99×128픽셀밖에 되지 않습니다.

## 아이폰에서 사진 크기 조절

iOS 26 이상의 미리보기 앱에서 이미지를 열고 더 보기 버튼 > [‘크기 조절’](https://support.apple.com/ko-kr/guide/iphone/iphf1900dea2/ios)을 탭합니다. 폭과 높이를 정하고 ‘완료’를 탭하면 됩니다. 사진 앱에 있는 사진을 미리보기 앱으로 여는 순서는 [이미지 용량 줄이기](/ko/journal/compress-images/)에 있습니다.

## 여권 사진을 온라인으로 낼 때

[외교부 안내](https://www.passport.go.kr/home/kor/contents.do?menuPos=12)에 따르면 파일은 500KB 이하의 JPG/JPEG여야 하고, 크기는 413×531픽셀을 권장합니다. 가로 395~431픽셀, 세로 507~550픽셀을 벗어나면 업로드되지 않습니다. 배경을 편집 프로그램으로 지운 사진, 얼굴이 납작해진 사진은 낼 수 없고, 필터나 AI로 [보정한 사진도 허용되지 않습니다](https://www.passport.go.kr/home/kor/contents.do?menuPos=32).

외교부 누리집의 [온라인 여권 사진 크기 조정](https://www.passport.go.kr/home/kor/photoVerify/index.do?menuPos=34) 도구를 써도 됩니다. 10MB 미만의 JPG나 PNG를 올리고 점선 안에 얼굴을 맞춰 저장합니다. 증명사진, 반명함 사진, 비자 사진에는 쓸 수 없습니다. 저장한 파일이 500KB를 넘으면 [용량을 줄입니다](/ko/journal/compress-images/).

## MediaKit으로 크기 바꾸기

Lagerland Apps가 만든 [MediaKit](/ko/apps/mediakit/) 앱의 ‘이미지 크기 조정’은 계속 무료인 도구 5개 중 하나입니다. 파일을 올리지 않고 iPhone, iPad, Mac 안에서 한 장씩 픽셀 크기를 바꾸며, 여러 장을 한꺼번에 처리하려면 Pro가 필요합니다. cm, mm 단위와 손가락으로 자르기는 없습니다. 이 기능이 필요하면 [이미지 크기 조절 앱 비교](/ko/alternatives/image-size/)를 참고합니다.

## 출처

2026년 12월 30일 확인했습니다.

- 외교부: [여권 사진 규격 안내](https://www.passport.go.kr/home/kor/contents.do?menuPos=32), [온라인용 사진 파일 안내](https://www.passport.go.kr/home/kor/contents.do?menuPos=12), [온라인 여권 사진 크기 조정](https://www.passport.go.kr/home/kor/photoVerify/index.do?menuPos=34)
- 국가법령정보센터: [주민등록법 시행령](https://www.law.go.kr/법령/주민등록법시행령), [도로교통법 시행규칙](https://www.law.go.kr/법령/도로교통법시행규칙)
- Apple: [iPhone 미리보기 앱에서 이미지 편집하기](https://support.apple.com/ko-kr/guide/iphone/iphf1900dea2/ios), [Mac용 미리보기에서 이미지 크기 조절하기](https://support.apple.com/ko-kr/guide/preview/prvw2015/mac)
- Microsoft: [PowerToys Image Resizer](https://learn.microsoft.com/ko-kr/windows/powertoys/image-resizer), [Image Resizer 소스 코드](https://github.com/microsoft/PowerToys/blob/main/src/modules/imageresizer/ui/Models/ResizeSize.cs){: hreflang="en"} (영문), [사진 뷰어](https://support.microsoft.com/ko-kr/windows/apps/photos/view-photos-with-photo-viewer), [그림판](https://www.microsoft.com/ko-kr/windows/paint)
