---
lang: ko
layout: journal
slug: compress-a-video-for-email
ref: /journal/compress-a-video-for-email/
permalink: /ko/journal/compress-a-video-for-email/
translated_from: 2026-12-20
last_updated: 2026-12-30
date: 2026-12-30
title: "메일 첨부 용량 제한과 동영상 줄이는 법"
seo:
  title: "메일 첨부 용량 제한과 동영상 압축"
  description: "메일 첨부 용량은 개인 Gmail과 다음 25MB, 아웃룩과 iCloud Mail 20MB, 네이버 일반 첨부는 파일당 10MB입니다. 동영상은 한도의 4분의 3으로 줄입니다."
  keywords:
    - 메일 첨부 용량
    - 네이버 메일 첨부 용량
    - 구글 메일 첨부 용량
    - 아웃룩 메일 첨부 용량
    - 다음 메일 첨부 용량
    - 대용량 메일 보내는 방법
    - 메일 첨부 파일 용량
lede: "iPhone 기본 설정으로 1분만 찍어도 동영상은 메일 첨부 한도를 넘습니다. 어디까지 줄이면 첨부로 보낼 수 있는지, 언제 링크로 보내는 편이 나은지는 영상 길이만 알면 계산할 수 있습니다."
quick_answer: "메일 첨부 용량은 개인 Gmail과 다음이 25MB, 아웃룩과 iCloud Mail이 20MB이고, 네이버는 파일 하나가 10MB를 넘으면 대용량 첨부가 됩니다. 첨부는 전송할 때 약 3분의 1 커지므로 동영상은 한도의 4분의 3, Gmail이면 약 18MB로 줄입니다. 그보다 크면 대용량 첨부나 링크로 보냅니다."
excerpt: "메일별 첨부 한도와 30초에서 5분까지 영상 길이별 비트레이트를 표로 비교했습니다."
faq:
  - q: "Gmail로 보낼 수 있는 동영상은 최대 몇 MB인가요?"
    a: "개인 Gmail 계정은 메일 한 통의 첨부파일 합계가 25MB까지입니다. 직장이나 학교 계정은 Google Workspace 관리자가 한도를 정합니다. 한도를 넘으면 Gmail이 첨부를 빼고 Google Drive 링크로 바꿔 넣습니다. 첨부는 전송할 때 커지므로 파일 그대로 보내려면 약 18MB를 목표로 합니다."
  - q: "한도보다 작은데도 동영상이 반송되는 이유는 무엇인가요?"
    a: "이유는 대개 셋 중 하나입니다. 첨부파일은 Base64로 바뀌어 전송되는데, Microsoft의 Exchange 문서에 따르면 이때 약 33% 커집니다. 아웃룩의 20MB처럼 메일 자체까지 포함해 세는 한도도 있습니다. 받는 쪽 서버의 한도가 더 작을 수도 있으며 Exchange의 기본값은 10MB입니다."
  - q: "목표 용량에 맞는 비트레이트는 어떻게 계산하나요?"
    a: "목표 용량(MB)에 8,000을 곱해 킬로비트로 바꾸고 영상 길이(초)로 나누면 전체 비트레이트(kbps)가 나옵니다. 여기서 오디오를 빼면 영상 몫입니다. 90초 영상을 18MB로 만들면 144,000÷90으로 1,600kbps, 오디오 128kbps를 빼면 약 1,470kbps입니다."
  - q: "메일로 보낼 동영상은 H.264와 HEVC 중 무엇이 좋나요?"
    a: "H.264 MP4가 무난합니다. 상대가 첨부를 어떤 기기로 열지 알 수 없는데, H.264는 거의 어디서나 재생됩니다. HEVC는 압축률이 높아 같은 용량에서 더 선명하므로, 받는 사람이 최신 iPhone, iPad, Mac을 쓴다는 것을 알 때 고릅니다."
  - q: "너무 길어 충분히 줄일 수 없으면 어떻게 하나요?"
    a: "링크로 보냅니다. Apple의 Mail Drop은 5GB까지 다운로드 링크로 보내며 링크는 30일 뒤 만료됩니다. Gmail은 25MB를 넘는 첨부를 Google Drive 링크로 바꾸고, 네이버와 다음에는 대용량 첨부가 있습니다. 5분 영상을 15MB에 담으면 영상 비트레이트가 약 270kbps로, YouTube가 360p에 권장하는 값의 4분의 1 정도뿐입니다."
  - q: "MediaKit은 동영상을 원하는 용량으로 압축할 수 있나요?"
    a: "네. ‘동영상 압축’에서 ‘모드’를 ‘목표 크기’로 바꾸고 KB, MB, GB 단위로 크기를 넣으면 앱이 비트레이트를 계산합니다. 결과가 목표를 벗어나면 비트레이트를 고쳐 다시 인코딩하고, 맞출 수 없으면 오류를 내며 멈춥니다. iPhone, iPad, Mac 안에서 처리되고, 파일 하나씩이면 처음 3일이 지난 뒤에도 계속 무료입니다."
mentioned_apps:
  - mediakit
read_time: "읽는 시간 4분"
---

메일에 동영상을 그대로 첨부하려면 메일 서비스의 한도보다 여유 있게 작아야 합니다. 개인 Gmail이면 약 18MB, 아웃룩과 iCloud Mail이면 약 15MB가 목표입니다. YouTube가 1080p 업로드에 권장하는 8Mbps로는 1분 영상이 60MB라서 Gmail 한도의 두 배가 넘습니다. 한도를 확인하고, 그 안에 들어갈 비트레이트를 계산한 다음, 그 값으로 다시 내보내면 됩니다.

## 메일 첨부 용량 제한 비교

| 서비스 | 한도 | 기준 | 넘으면 |
|---|---|---|---|
| Gmail(개인) | 25MB | 메일 한 통의 첨부 합계 | Google Drive 링크로 바뀜 |
| 네이버 메일 | 10MB | 일반 첨부 파일 하나의 크기 | 대용량 첨부(파일당 2GB까지) |
| 다음 메일 | 25MB | 일반 첨부. 본문과 합치면 30MB까지 | 대용량 첨부로 자동 전환 |
| 아웃룩(Outlook.com 등) | 20MB | 첨부와 메일 자체 | 압축하거나 클라우드 링크로 공유 |
| Exchange(회사 메일) | 기본 10MB | 첨부와 메일 자체(관리자가 변경 가능) | 압축하거나 클라우드 링크로 공유 |
| iCloud Mail | 20MB | 주고받는 메시지 | Mail Drop을 켜면 5GB까지 |
| Mail Drop | 5GB | 첨부를 포함한 메시지 | 보낼 수 없음 |

2026년 12월 30일 확인한 값입니다. 출처는 [Gmail 고객센터](https://support.google.com/mail/answer/6584?hl=ko), [네이버 메일 첨부 안내](https://help.naver.com/service/30029/contents/21295?lang=ko&osType=COMMONOS), [다음 고객센터](https://cs.daum.net/faq/service/43/category/4592/detail/35985), [Microsoft 지원](https://support.microsoft.com/ko-kr/outlook/reduce-attachment-size-to-send-large-files-with-outlook), Apple의 [iCloud Mail 한도](https://support.apple.com/ko-kr/102198)와 [Mail Drop 제한](https://support.apple.com/ko-kr/108329)입니다. 회사나 학교 계정은 관리자가 한도를 더 낮게 정해 둘 수 있습니다.

## 네이버·다음 메일 대용량 첨부

네이버 메일에서 대용량 파일은 메일 한 통에 10개까지 붙일 수 있고, 이런 메일은 하루 10번까지 보낼 수 있습니다. 받는 사람은 파일을 첨부한 시점부터 30일 동안 내려받을 수 있습니다. 횟수는 보낸 사람이 받은 것까지 합쳐 100회입니다. 다음 메일의 대용량 첨부도 [30일 동안 100회까지](https://cs.daum.net/faq/service/43/category/18758/detail/35912)입니다.

## 받는 쪽 메일의 용량 한도

보낼 때 한도를 지켜도 받는 쪽 한도가 더 작으면 메일이 들어가지 않습니다. 네이버 메일은 [한 통에 40MB](https://help.naver.com/service/30029/contents/21233?lang=ko&osType=COMMONOS)까지 받습니다. 인코딩하면서 메일이 25% 이상 커지기 때문에, 네이버가 직접 시험했을 때 정상으로 수신된 첨부는 약 30MB까지였습니다. Microsoft의 [Exchange 문서](https://learn.microsoft.com/ko-kr/exchange/mail-flow/message-size-limits)도 메시지가 보내는 사람과 받는 사람 양쪽의 한도 안에 들어야 한다고 설명합니다. 둘 중 작은 한도에 맞춥니다.

## 25MB 한도에 25MB 파일이 안 들어가는 이유

메일은 글자를 주고받는 형식이라 동영상은 전송 전에 Base64로 바뀝니다. 파일의 3바이트가 글자 4개가 되고, 한 줄이 76자를 넘지 않게 나뉩니다([RFC 2045 6.8절](https://www.rfc-editor.org/rfc/rfc2045#section-6.8){: hreflang="en"} (영문)). 그래서 실제로 오가는 메일은 원래 파일보다 약 3분의 1 큽니다.

한도를 이 변환 전에 재는지 후에 재는지는 서비스마다 다르고, 일반 이용자용 안내에는 잘 나오지 않습니다. Exchange 문서는 Base64 때문에 약 33% 커지므로 한도가 64MB라면 실제로는 약 48MB까지라고 설명합니다. 그래서 안내된 한도의 4분의 3을 기준으로 잡습니다.

| 안내된 한도 | 목표 파일 크기 |
|---|---|
| 25MB(Gmail, 다음) | 약 18MB |
| 20MB(아웃룩, iCloud Mail) | 약 15MB |
| 10MB(Exchange 기본값) | 약 7.5MB |

조금 작게 만들면 화질이 약간 떨어질 뿐이지만, 한도를 넘으면 반송되거나 첨부 대신 링크로 갑니다.

## 비트레이트 계산하는 법

파일 크기는 비트레이트에 시간을 곱한 값이므로 거꾸로 계산합니다.

1. 목표 크기(MB)에 8,000을 곱해 킬로비트로 바꾸기(1MB는 1,000,000바이트)
2. 영상 길이(초)로 나눠 전체 비트레이트(kbps) 구하기
3. 오디오 빼기(스테레오는 128kbps가 흔하고, 말소리만이면 64kbps로 충분)
4. 남은 값을 영상 비트레이트로 잡되, 컨테이너 몫으로 몇 % 여유 두기

90초 영상을 Gmail에 붙인다면 18×8,000으로 144,000킬로비트, 90초로 나눠 1,600kbps입니다. 오디오 128kbps를 빼면 영상에는 약 1,470kbps가 남습니다.

오디오 128kbps를 뺀 영상 비트레이트를 길이별로 계산하면 다음과 같습니다(10kbps 미만 버림). 10MB 열은 네이버의 일반 첨부 기준입니다.

| 영상 길이 | 7.5MB | 10MB | 15MB | 18MB |
|---|---|---|---|---|
| 30초 | 1,870kbps | 2,530kbps | 3,870kbps | 4,670kbps |
| 1분 | 870kbps | 1,200kbps | 1,870kbps | 2,270kbps |
| 2분 | 370kbps | 530kbps | 870kbps | 1,070kbps |
| 5분 | 70kbps | 130kbps | 270kbps | 350kbps |

## 해상도와 코덱 고르기

비트레이트가 넉넉한지는 해상도에 따라 달라집니다. [YouTube 권장 업로드 설정](https://support.google.com/youtube/answer/1722171?hl=ko)은 표준 프레임 속도에서 1080p 8Mbps, 720p 5Mbps, 480p 2.5Mbps, 360p 1Mbps입니다. YouTube는 받은 영상을 다시 인코딩하므로 이 값은 높게 잡혀 있습니다. 그래도 해상도를 낮추면 필요한 비트레이트가 얼마나 빨리 줄어드는지는 알 수 있습니다. 1080p의 화소 수는 720p의 2.25배입니다.

영상에 쓸 비트레이트가 그 해상도 권장값의 절반에 한참 못 미치면 해상도를 한 단계 내립니다. 1분에 18MB(2,270kbps)면 1080p보다 720p가, 7.5MB(870kbps)면 480p 이하가 낫습니다. 결과를 바꾸는 설정은 세 가지가 더 있습니다.

- 오디오 비트레이트: 말하는 장면이 대부분이면 128kbps 대신 64kbps. 5분에 15MB라면 영상 비트레이트가 4분의 1 가까이 늘어남
- 프레임 속도: 60fps는 30fps보다 두 배 많은 프레임에 데이터를 나눠 씀. YouTube 권장값도 48~60fps가 24~30fps의 약 1.5배
- 코덱: Apple에 따르면 [HEVC가 H.264보다 압축률이 높음](https://support.apple.com/ko-kr/116944). 다만 거의 어디서나 재생되는 것은 H.264 MP4

같은 Apple 안내에 따르면 받는 기기가 HEVC를 지원하지 않을 때 H.264로 자동 변환해 공유될 수도 있습니다. 어차피 압축할 파일이라면 처음부터 H.264를 고르는 편이 간단합니다.

## 아이폰에서 iMovie로 줄이기

Apple이 안내하는 방법은 무료 앱 iMovie에서 [더 낮은 해상도로 내보내기](https://support.apple.com/ko-kr/127765)입니다. 새 프로젝트에 영상을 넣고 공유 버튼, ‘저장’ 또는 ‘비디오 공유’, ‘옵션’ 순으로 탭해 720, 540, 360 중에서 고릅니다. iOS 26 이상을 쓰는 iPhone 12 이후 모델 기준이며, 그 전 모델에서는 화면이 다를 수 있습니다.

1분 영상의 크기는 대략 720이 19~27MB, 540이 12~16MB, 360이 6~9MB입니다. 1분짜리를 Gmail용 18MB에 맞추려면 540 이하, 네이버 일반 첨부 10MB에 맞추려면 360입니다.

## 링크로 보내는 편이 나은 경우

5분 영상을 15MB에 담으면 영상 비트레이트가 270kbps로, YouTube가 360p에 권장하는 값의 4분의 1 정도입니다. 이쯤 되면 첨부보다 링크가 받는 사람에게 낫습니다.

- Mail Drop: Mail 앱과 iCloud Mail에서 5GB까지 다운로드 링크로 보냄. 메시지가 한도보다 크면 Mail 앱이 먼저 물어보며, 링크는 30일 뒤 만료
- Gmail: 25MB를 넘는 첨부가 자동으로 Google Drive 링크가 됨
- 네이버, 다음: 대용량 첨부
- 아웃룩: 파일을 압축하거나 클라우드에 올려 링크로 공유

링크로 보내면 상대는 원본 화질 그대로 받습니다. 그 대신 링크가 살아 있는 동안 서버에 사본이 남습니다.

## MediaKit 앱에서 목표 크기에 맞추기

Lagerland Apps가 만든 [MediaKit 앱](/ko/apps/mediakit/)은 위의 계산과 압축을 iPhone, iPad, Mac 안에서 처리하고 영상을 업로드하지 않습니다. ‘동영상 압축’은 처음 3일이 지난 뒤에도 계속 무료인 도구 5개 중 하나이며, 무료로는 파일을 하나씩 처리합니다.

1. 영상을 엽니다. Mac에서는 창으로 드래그하고, iPhone과 iPad에서는 사진이나 파일 앱에서 추가하거나 다른 앱의 공유 시트에서 보냅니다.
2. ‘동영상 압축’을 고르고 ‘모드’를 ‘목표 크기’로 바꿉니다.
3. 4분의 3 표에 있는 크기를 넣습니다. Gmail이면 18이고 단위는 MB입니다. MediaKit 앱도 1MB를 1,000,000바이트로 셉니다.
4. ‘고급’을 열고 비트레이트 표에 맞춰 ‘최대 해상도’를 고릅니다. ‘코덱’은 H.264로 두고, 말소리가 대부분이면 ‘오디오 비트레이트’를 ‘64 kbps(음성)’으로 바꿉니다.
5. ‘실행’을 누르고, 첨부하기 전에 결과 크기를 확인합니다.

목표 크기를 정하면 앱이 영상 길이로 나누고 오디오 몫과 여유분 3%를 뺀 비트레이트로 인코딩합니다. 만들어진 파일의 크기를 재서 목표를 벗어났으면 비트레이트를 고쳐 다시 인코딩합니다. 목표를 넘은 파일은 내놓지 않으며, 맞출 수 없으면 오류를 내며 멈춥니다. 4K나 1440p 영상은 ‘최대 해상도’가 처음에 1080p로 잡혀 있으니 목표가 작으면 더 낮춥니다. WebM은 지원하지 않습니다.

HandBrake를 이미 쓴다면 [MediaKit과 HandBrake 비교](/ko/alternatives/handbrake/)를, iPhone 앱을 고르는 중이면 [동영상 압축 앱 비교](/ko/alternatives/video-compressor/)를 참고합니다. 처음부터 작게 찍는 설정은 [iPhone 동영상 용량](/ko/journal/iphone-video-file-size/)에, 화질을 덜 잃는 순서는 [동영상 압축 방법](/ko/journal/compress-video-without-losing-quality/)에 있습니다. 파일을 서버에 보내지 않는 이유는 [이전 글](/journal/your-photos-shouldnt-ride-the-elevator/){: hreflang="en"} (영문), MediaKit의 다른 도구는 [이 글](/journal/every-media-tool-already-on-your-mac/){: hreflang="en"} (영문)에 있습니다.

## 출처

2026년 12월 30일 확인했습니다.

- [Gmail 고객센터: 첨부파일 전송](https://support.google.com/mail/answer/6584?hl=ko)
- [네이버 메일: 첨부 가능한 파일 용량](https://help.naver.com/service/30029/contents/21295?lang=ko&osType=COMMONOS), [1통 당 수신 가능한 용량](https://help.naver.com/service/30029/contents/21233?lang=ko&osType=COMMONOS)
- 다음 고객센터: [메일 보내기 용량](https://cs.daum.net/faq/service/43/category/4592/detail/35985), [대용량 첨부 다운로드](https://cs.daum.net/faq/service/43/category/18758/detail/35912)
- [Microsoft: Outlook에서 대용량 파일 보내기](https://support.microsoft.com/ko-kr/outlook/reduce-attachment-size-to-send-large-files-with-outlook), [Exchange Server의 메시지 크기 제한](https://learn.microsoft.com/ko-kr/exchange/mail-flow/message-size-limits)
- [Apple: iCloud Mail 발송 한도](https://support.apple.com/ko-kr/102198), [Mail Drop 제한 사항](https://support.apple.com/ko-kr/108329)
- [RFC 2045](https://www.rfc-editor.org/rfc/rfc2045#section-6.8){: hreflang="en"} (영문)
- [YouTube 고객센터: 권장 업로드 인코딩 설정](https://support.google.com/youtube/answer/1722171?hl=ko)
- [Apple: HEIF 및 HEVC 미디어 사용하기](https://support.apple.com/ko-kr/116944), [iPhone에서 비디오 압축하기](https://support.apple.com/ko-kr/127765)
