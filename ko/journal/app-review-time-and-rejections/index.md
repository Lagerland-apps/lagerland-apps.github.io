---
lang: ko
layout: journal
slug: app-review-time-and-rejections
permalink: /ko/journal/app-review-time-and-rejections/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "앱 심사 기간과 거절 사유: 심사 상태부터 이의 신청까지"
seo:
  title: "앱 심사 기간과 거절 사유, 상태 뜻"
  description: "앱 심사 기간은 대부분 48시간 이내입니다. Apple의 목표는 24시간 안에 50% 이상, 48시간 안에 90%입니다. 상태별 뜻, 거절 사유, 이의 신청 방법을 담았습니다."
  keywords:
    - "앱 심사"
    - "앱 심사 기간"
    - "앱 심사 거절"
    - "앱 심사 대기 중"
    - "앱스토어 심사 기간"
    - "앱스토어 심사 거절"
    - "앱 심사 지침"
lede: "출시일은 다가오는데 상태가 ‘심사 대기 중’에서 움직이지 않으면 답답합니다. 보통 걸리는 시간과 늦어지는 이유, 거절됐을 때 할 일을 알면 일정에 여유를 얼마나 둘지 정할 수 있습니다."
quick_answer: "앱 심사 기간은 대부분 48시간 이내입니다. Apple은 제출의 50% 이상을 24시간, 90%를 48시간 안에 심사하는 것을 목표로 합니다. 심사 이력이 거의 없는 앱, 서류를 확인해야 하는 앱, 규제 대상 기능이 있는 앱은 더 걸립니다. 거절되면 회신하거나 고쳐서 다시 제출하고, 판단이 틀렸다고 보면 이의를 신청합니다."
excerpt: "대부분 48시간 안에 끝납니다. 심사 상태의 뜻과 흔한 거절 사유, 이의 신청 방법을 알려 줍니다."
faq:
  - q: "앱 심사는 얼마나 걸리나요?"
    a: "대부분 48시간 안에 끝납니다. Apple의 목표는 제출의 50% 이상을 24시간 이내에, 90%를 48시간 이내에 심사하는 것입니다. 사소한 변경이나 버그 수정 업데이트는 보통 빠르고, 심사 이력이 거의 없는 앱이나 추가 서류가 필요한 앱은 더 걸릴 수 있습니다."
  - q: "‘심사 대기 중’과 ‘심사 중’은 어떻게 다른가요?"
    a: "‘심사 대기 중’은 Apple이 제출을 받았지만 심사를 시작하지 않은 상태이고, ‘심사 중’은 심사가 시작된 상태입니다. 대기 중에는 일부 정보를 고치거나 항목을 뺄 수 있지만 스크린샷과 앱 미리보기는 올리거나 수정할 수 없습니다."
  - q: "앱 심사가 거절되면 어떻게 하나요?"
    a: "App Store Connect의 메시지에서 어떤 지침이 문제인지 먼저 확인합니다. 설명이 필요하면 ‘App Review 팀에 회신’으로 답하고, 빌드에 문제가 있으면 고친 새 빌드를 올려 다시 제출합니다. 판단이 잘못됐다고 생각하면 앱 심사 위원회에 이의를 신청할 수 있습니다."
  - q: "급하면 빨리 심사받을 수 있나요?"
    a: "네, 심각한 버그를 고쳤거나 정해진 행사에 맞춰 출시해야 하면 빠른 심사를 요청할 수 있습니다. 이미 심사에 보낸 제출만 가능하고, App Review 팀이 사정과 수요를 보고 결정하므로 받아들여진다는 보장은 없습니다."
  - q: "메타데이터만 고쳤는데 다시 제출해야 하나요?"
    a: "아니요, 메타데이터나 서버 설정만 고쳐서 해결됐다면 다시 제출하지 않고 App Review 팀에 회신합니다. 다시 제출하면 새 심사가 시작됩니다. 빌드에 문제가 있었다면 새 빌드를 올려 제출합니다."
mentioned_apps:
  - appmeta
read_time: "읽는 시간 3분"
---

앱 심사는 대부분 48시간 안에 끝납니다. Apple은 [제출의 50% 이상을 24시간 이내에, 90%를 48시간 이내에](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/review-status) 심사하는 것을 목표로 합니다. 새 앱과 업데이트, 앱 번들, 앱 내 구입, 앱 내 이벤트가 모두 심사 대상입니다.

국내 개발자가 답한 시간은 이보다 깁니다. [방송미디어통신위원회가 2026년 11월에 발표한 조사](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156790718)에서 개발사 1,500곳이 답한 심사 기간은 첫 등록이 평균 4.26일, 업데이트가 평균 3.51일이었습니다. App Store, Google Play, 원스토어, 갤럭시스토어를 합친 평균이라 App Store만의 수치는 아닙니다. 심사 지연을 겪었다는 응답은 App Store가 44.0%로 네 곳 가운데 가장 높았습니다.

## 앱 심사 상태는 무슨 뜻인가요?

| 상태 | 뜻 |
|---|---|
| 심사 대기 중 | 제출은 받았고 심사는 시작 전 |
| 심사 중 | 앱 심사 팀이 검토 중 |
| 수락됨 | 이 항목은 통과, 함께 제출한 다른 항목이 통과하지 못함 |
| 해결되지 않은 문제 | 제출한 항목 중 하나 이상에 문제 발견 |
| 메타데이터가 거부됨 | 메타데이터를 고친 뒤 회신 필요 |
| 승인 거절됨 | 심사를 통과하지 못함 |
| 개발자 출시 대기 중 | 승인됐고 개발자가 직접 출시해야 함 |
| 배포 처리 중 | 24시간 이내에 배포 준비 완료 예정 |

상태가 바뀌면 이메일이 옵니다. App Store Connect의 ‘앱 심사’ 섹션이나 iPhone, iPad용 App Store Connect 앱에서도 확인됩니다. 나머지 상태는 [앱 및 제출 상태](https://developer.apple.com/kr/help/app-store-connect/reference/app-information/app-and-submission-statuses)에 있습니다.

## 앱 심사가 늦어지는 이유

Apple이 시간이 더 걸린다고 밝힌 경우는 네 가지입니다.

- 이전 심사 이력이 거의 없거나 없는 앱
- 승인서, 사용권, 파트너십 계약 같은 서류를 확인해야 하는 앱
- 규제 대상 콘텐츠, 새로운 플랫폼 기능, 활성화한 Entitlement처럼 민감한 기능
- 사기나 악의적인 활동이 의심돼 조사하는 경우

첫 앱이라면 48시간만 믿고 출시일을 정하지 말고 여유를 더 둡니다. 제출 전에 ‘앱 심사 정보’에 앱 설명과 서류를 빠짐없이 넣고, 로그인이 필요한 앱은 데모 계정의 이름과 비밀번호를 적어 둡니다.

## 앱 심사 거절 사유와 피하는 방법

해결되지 않은 문제의 [평균 40% 이상](https://developer.apple.com/kr/distribute/app-review/)은 지침 2.1 ‘앱 완전성’에서 나옵니다. 충돌, 임시 콘텐츠, 빠진 정보가 여기에 들어갑니다. Apple이 꼽는 흔한 문제는 다음과 같습니다.

| 지침 | 흔한 문제 |
|---|---|
| 2.1 앱 완전성 | 충돌과 버그, 작동하지 않는 링크, 임시 이미지와 글, 데모 계정 누락 |
| 2.3 정확한 메타데이터 | 실제 앱과 다른 스크린샷, 광고한 기능이 없는 앱 |
| 4.1 모방 | 다른 앱을 베낀 앱 |
| 4.2 최소 기능 | 웹사이트를 그대로 옮긴 앱, 기능이나 콘텐츠가 부족한 앱 |
| 4.3 스팸 | 사실상 같은 앱을 여러 개 제출 |
| 5.1 개인정보 보호 | 수집 데이터와 삭제 방법이 빠진 개인정보 처리방침, 권한이 필요한 이유를 설명하지 않는 문구 |

금융, 암호 화폐, 의료, 도박, 항공 여행처럼 규제가 엄격한 서비스의 앱은 개인 개발자가 낼 수 없고, 해당 서비스를 운영하는 법인이 제출해야 합니다. 전체 기준은 [앱 심사 지침](https://developer.apple.com/kr/app-store/review/guidelines/)에, 스크린샷 기준은 [스크린샷 심사 지침 정리](/ko/journal/app-store-screenshot-review-guidelines-explained/)에 있습니다.

## 거절된 뒤에 할 수 있는 일

**회신.** App Store Connect에서 [‘App Review 팀에 회신’](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/contact-app-review)을 눌러 질문하거나 설명을 덧붙입니다. 추가 정보를 달라는 요청이라면 다시 제출하지 않고 회신으로 답합니다. 회신을 받고도 풀리지 않으면 통화를 요청할 수 있으며, 보통 영업일 기준 3~5일 안에 이뤄집니다.

**수정 후 재제출.** 빌드가 문제라면 새 빌드를 올려 제출합니다. 지적받은 문제를 다 고치지 않고 보내면 결과는 같고 심사만 늦어집니다.

**버그 수정 먼저 승인받기.** 이미 승인된 앱의 업데이트라면 거절 메시지 맨 위에 [‘버그 수정 제출’](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/bug-fix-submissions) 제안이 뜨기도 합니다. 회신으로 받아들이면 이번 버전은 승인되고, 남은 문제는 다음 업데이트에서 고치면 됩니다. 법적 문제나 안전 문제가 있으면 해당되지 않습니다.

**빠른 심사 요청.** 심각한 버그를 고쳤거나 행사 날짜에 맞춰야 할 때 [빠른 심사](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/request-expedited-review)를 요청합니다. 앱을 제출할 때 메모 필드에 버그를 재현하는 방법이나 행사 이름과 날짜, 앱과의 관련성을 적습니다.

**이의 신청.** 지침을 지켰는데 거절됐다고 판단하면 [앱 심사 위원회](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board)에 신청합니다. 거절된 앱 하나에 한 번만 내고, 지적된 지침마다 앱이 어떻게 지켰는지 적습니다. 결과를 기다리는 동안 앱을 다시 제출하면 새 심사가 시작되고 이의 신청은 종결됩니다.

한국에서는 심사 지연이 법으로도 다뤄집니다. [전기통신사업법 제50조](https://www.law.go.kr/법령/전기통신사업법)는 앱 마켓사업자가 심사를 부당하게 지연하는 행위를 금지합니다. [방송미디어통신위원회는 2026년 10월 28일](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156786878) Apple과 Google이 지연 사유와 일정을 제대로 알리지 않아 이를 어겼다고 판단하고 심사 절차를 개선하라고 명령했습니다.

## Mac에서 심사 준비하기

Lagerland Apps가 만든 [AppMeta 앱](/ko/apps/appmeta/)은 ‘제출’ 탭에서 앱 심사 정보, 콘텐츠 권한, 카테고리, 가격, 연령 등급, 개인정보 같은 제출 항목을 차례로 점검합니다. ‘심사에 추가’를 누르면 확인 단계 없이 바로 제출되니 마지막에 누릅니다. 빌드는 올리지 못하므로 Xcode, Transporter, fastlane을 써야 합니다. 무료로는 샘플 데이터 데모만 실행되고, 내 계정을 연결하려면 Pro(연 {P_YEARLY@appmeta} 또는 평생 이용권 {P_LIFETIME@appmeta})가 필요합니다. 아직 계정이 없다면 [개발자 계정 만들기](/ko/journal/apple-developer-account/)가 먼저입니다.

## 출처

2026년 12월 30일 확인했습니다.

- [Apple: 제출 심사 상태 추적](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/review-status)
- [Apple: 앱 심사](https://developer.apple.com/kr/distribute/app-review/)
- [Apple: 앱 및 제출 상태](https://developer.apple.com/kr/help/app-store-connect/reference/app-information/app-and-submission-statuses)
- [Apple: 앱 심사 지침](https://developer.apple.com/kr/app-store/review/guidelines/)
- [Apple: App Review 팀에 문의](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/contact-app-review)
- [Apple: 버그 수정 제출 제안 수락](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/bug-fix-submissions)
- [Apple: 빠른 심사 요청](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/request-expedited-review)
- [Apple: 앱 심사 위원회에 이의 신청](https://developer.apple.com/kr/help/app-review/after-submitting-for-review/appeal-to-the-app-review-board)
- [방송미디어통신위원회: 2025년 기준 앱 마켓 시장 실태조사(2026년 11월 25일)](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156790718)
- [방송미디어통신위원회: Google·Apple 시정명령 보도자료(2026년 10월 28일)](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156786878)
- [국가법령정보센터: 전기통신사업법](https://www.law.go.kr/법령/전기통신사업법)
