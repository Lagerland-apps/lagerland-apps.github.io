---
lang: ko
layout: journal
slug: how-to-calculate-mrr-for-app-store-subscriptions
ref: /journal/how-to-calculate-mrr-for-app-store-subscriptions/
permalink: /ko/journal/how-to-calculate-mrr-for-app-store-subscriptions/
translated_from: 2026-11-13
last_updated: 2026-12-30
date: 2026-12-30
title: "App Store 구독 MRR 계산: 구독 보고서로 구하는 공식"
seo:
  title: "MRR 계산 방법: 앱 구독 공식과 예시"
  description: "MRR 계산은 구독 보고서의 행마다 개발자 수익금 × 표준 가격 구독 수 ÷ 요금제 개월 수를 구해 더하면 됩니다. 연간 구독은 12로 나눕니다."
  keywords:
    - "mrr 계산"
    - "mrr 계산기"
    - "mrr arr"
    - "이탈률 계산"
    - "app store connect mrr"
    - "app store connect subscription report"
lede: "App Store Connect 분석에도 MRR이 나오지만 Apple은 계산 과정을 다 밝히지 않습니다. 일간 구독 보고서가 있으면 직접 계산할 수 있고, 도구마다 숫자가 다른 이유도 대부분 네 가지로 설명됩니다."
quick_answer: "App Store 구독의 MRR 계산은 일간 구독 보고서의 행마다 ‘개발자 수익금 × 활성 표준 가격 구독 수 ÷ 요금제 개월 수’를 구해 모두 더하는 방식입니다. 월간은 1, 연간은 12, 7일은 약 0.23으로 나눕니다. 통화가 여럿이면 통화별로 합한 뒤 환산하고, 무료 체험은 넣지 않습니다."
excerpt: "Apple 일간 구독 보고서로 MRR을 계산하는 공식과 예시, 도구마다 숫자가 다른 네 가지 이유입니다."
faq:
  - q: "App Store 구독의 MRR은 어떻게 계산하나요?"
    a: "App Store Connect의 일간 구독 보고서에서 행마다 개발자 수익금에 활성 표준 가격 구독 수를 곱하고 요금제 개월 수로 나눕니다. 나누는 수는 월간 1, 3개월 3, 6개월 6, 연간 12, 7일 약 0.23(7÷30.4375)입니다. 수익금 통화별로 더하고, 한 통화로 환산해 합치면 그날의 MRR이 나옵니다."
  - q: "MRR은 고객 가격과 개발자 수익금 중 어느 것으로 계산하나요?"
    a: "실제로 받을 돈을 알고 싶다면 개발자 수익금(Developer Proceeds)으로 계산합니다. 고객 가격에는 Apple 수수료가 들어 있고, 세금까지 포함된 스토어도 많습니다. Apple의 표준 구독 조건에서 개발자는 구독자의 유료 이용 첫해에는 가격의 70%에서 세금을 뺀 금액을, 그 뒤에는 85%에서 세금을 뺀 금액을 받습니다. App Store Small Business Program 참여자는 처음부터 85%입니다."
  - q: "무료 체험도 MRR에 넣나요?"
    a: "넣지 않습니다. 체험 중인 구독자는 아직 결제하지 않았으므로 매출이 없습니다. 구독 보고서의 활성 표준 가격 구독 수에는 무료 체험, 신규 구독 특가, 구독 프로모션, 마케팅 수신 동의가 처음부터 빠져 있습니다. 이 열만 쓰면 정가를 내는 구독자만 센 보수적인 MRR이 나옵니다."
  - q: "MRR이 지난달 수익금과 왜 다른가요?"
    a: "두 숫자가 보여 주는 것이 다르기 때문입니다. 판매 보고서는 연간 구독 갱신 금액을 갱신한 날 전부 기록하고, MRR에서는 12개월로 나눕니다. 그래서 연간 갱신이 몰린 달에는 수익금이 MRR보다 훨씬 크고, 갱신이 적은 달에는 더 작습니다. 수익금에는 1회 구입, 유료 앱 판매, 환불도 들어가지만 MRR에는 들어가지 않습니다. 판매 및 추세의 금액은 다음 날 나오는 추정치이고, 확정 금액은 지불 및 재무 보고서에 있습니다."
  - q: "App Store Connect에서도 MRR을 볼 수 있나요?"
    a: "네, 분석 메뉴의 구독 대시보드에서 볼 수 있습니다. Apple은 MRR을 활성 유료 구독에서 나온 수익을 월 기준으로 환산한 금액이라고 정의합니다. 그 수익이 개발자 수익금인지 고객 가격인지, 어떤 환율과 환산 방식을 쓰는지는 공개하지 않아 직접 계산한 값과 다를 수 있습니다."
  - q: "구독 보고서는 언제 받을 수 있나요?"
    a: "다음 날 받을 수 있습니다. 보고서의 하루는 태평양 시간 자정부터 오후 11시 59분까지입니다. 구독 보고서는 할인가 판매를 포함해 자동 갱신 구독이 1건 이상 팔려야 만들어집니다. 일간 보고서는 나온 날부터 1년 동안만 보관됩니다."
  - q: "AppMeta Pulse는 MRR을 어떻게 계산하나요?"
    a: "AppMeta Pulse 앱은 내 API 키로 일간 구독 보고서를 받아, 행마다 개발자 수익금에 활성 표준 가격 구독 수를 곱하고 요금제 개월 수로 나눕니다. 표시 통화로 바꿀 때는 유럽중앙은행의 월평균 환율을 쓰므로 환산한 합계는 추정치입니다. 무료 체험은 따로 세고 MRR에는 넣지 않습니다."
mentioned_apps:
  - appmeta-pulse
read_time: "읽는 시간 4분"
---

MRR(월간 반복 매출)은 활성 유료 구독이 한 달에 벌어 주는 금액입니다. 월간, 연간 등 기간이 다른 요금제를 모두 월 단위로 맞춰 더합니다. App Store 앱이라면 필요한 숫자가 App Store Connect의 일간 [구독 보고서](https://developer.apple.com/kr/help/app-store-connect/reference/reporting/subscription-report)에 다 있습니다. 행마다 이렇게 계산합니다.

**MRR = 개발자 수익금 × 활성 표준 가격 구독 수 ÷ 요금제 개월 수**

모든 행을 더한 값이 그날의 MRR입니다. 통화가 다르면 환산한 뒤에 더합니다.

## 구독 보고서의 어느 열을 쓰나요?

구독 보고서는 일간으로만 나오며, ‘판매 및 추세’나 App Store Connect API의 [`salesReports`](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-salesreports){: hreflang="en"} (영문) 엔드포인트로 받습니다. 구독 상품 하나가 국가, 가격, 수익률 같은 열에 따라 여러 행으로 나뉘는 것이 보통입니다. MRR 계산에 관계있는 열은 다음과 같습니다. 괄호 안은 Apple 한국어 도움말의 이름입니다.

| 열 | 내용 | MRR 계산에서 |
|---|---|---|
| Standard Subscription Duration(표준 구독 기간) | 7일, 1개월, 2개월, 3개월, 6개월, 1년 | 나누는 수 |
| Developer Proceeds(개발자 수익금) | 그 행의 구독 1건당 수익금 | 곱해지는 금액 |
| Proceeds Currency(수익금 통화) | 수익금을 받는 통화 | 환산하기 전에 통화별로 합산 |
| Proceeds Reason(수익금과 이유) | 수익률이 70%에서 85%로 오른 갱신이면 Rate After One Year | 따로 할 일 없음(수익금에 이미 반영) |
| Active Standard Price Subscriptions(활성화된 표준 가격 구독) | 무료 체험, 구독 프로모션, 신규 구독 특가, 마케팅 수신 동의를 뺀 활성 유료 구독 수 | 곱하는 수 |
| Active Free Trial Introductory Offer Subscriptions | 무료 체험 중인 신규 구독 특가 | 제외(아직 매출 없음) |
| Active Pay Up Front / Pay as You Go Introductory Offer Subscriptions | 할인 가격으로 이용 중인 신규 구독 특가 | 정가 기준 MRR에서는 제외 |
| Billing Retry(청구 재시도), Grace Period(유예 기간) | 결제 문제가 생겨 Apple이 해결을 시도하는 구독 | 제외 |
| Subscribers(구독자) | 가족 구성원을 포함한 이용자 수(구독이 3건을 넘는 행에만 표시) | 쓰지 않음(유료 구독 건수가 아니라 사람 수) |

## 구독 기간마다 얼마로 나누나요?

| 구독 기간 | 나누는 수 | MRR에 들어가는 몫 |
|---|---|---|
| 7일 | 0.23(7÷30.4375) | 약 4.35배 |
| 1개월 | 1 | 그대로 |
| 2개월 | 2 | 절반 |
| 3개월 | 3 | 3분의 1 |
| 6개월 | 6 | 6분의 1 |
| 1년 | 12 | 12분의 1 |

30.4375는 한 달의 평균 일수(365.25÷12)입니다. 한 달을 4주로 치면 주간 요금제의 MRR이 약 8% 적게 나옵니다.

## MRR 계산 예시

월간 요금제와 연간 요금제를 파는 앱의 하루치 보고서를 가정한 숫자이고, 단위는 달러입니다.

| 행 | 기간 | 개발자 수익금 | 활성 표준 가격 구독 수 | 계산 | MRR |
|---|---|---|---|---|---|
| 월간 | 1개월 | 3.49 | 120 | 3.49×120÷1 | 418.80 |
| 연간, 첫해 | 1년 | 20.99 | 300 | 20.99×300÷12 | 524.75 |
| 연간, Rate After One Year | 1년 | 25.49 | 80 | 25.49×80÷12 | 169.93 |
| 연간, 무료 체험(45건) | 1년 | 없음 | 0 | 계산에서 제외 | 0.00 |
| **합계** | | | | | **1,113.48달러** |

MRR에서는 연간 구독 380건(694.68달러)이 월간 구독 120건(418.80달러)보다 비중이 큽니다. 그런데 판매 보고서에는 연간 구독 매출이 갱신일에만 한꺼번에 찍힙니다. MRR을 따로 계산하는 이유가 이 차이에 있습니다.

## MRR과 ARR 차이, 이탈률 계산

ARR은 연 단위의 반복 매출로, 보통 [MRR에 12를 곱합니다](https://stripe.com/resources/more/what-is-arr-and-how-do-you-calculate-it){: hreflang="en"} (영문). 위 예시라면 1,113.48×12=13,361.76달러입니다. 단기 흐름을 볼 때는 MRR, 장기 계획을 세울 때는 ARR이 알맞습니다.

이탈률은 그 기간에 떠난 고객 수를 기간이 시작될 때의 고객 수로 나누고 100을 곱해 구합니다([Stripe의 설명](https://stripe.com/resources/more/what-is-an-average-churn-rate-here-is-how-to-figure-it-out){: hreflang="en"} (영문)). 월초에 100명이던 고객이 월말까지 5명 떠났다면 월 이탈률은 5%입니다. 구독 보고서에는 그날 활성 상태인 건수만 나오므로, 해지 건수는 [구독 이벤트 보고서](https://developer.apple.com/kr/help/app-store-connect/reference/reporting/subscription-events/)의 ‘취소’ 이벤트에서 셉니다. 이탈로 치는 기준은 도구마다 다를 수 있으니, 다른 도구의 숫자와 비교하기 전에 정의부터 확인합니다.

## 도구마다 MRR이 다른 네 가지 이유

### 1. 수익금인지 가격인지

고객 가격은 구매자가 낸 금액이라 Apple 수수료가 들어 있고, 세금까지 포함된 스토어도 많습니다. 개발자 수익금은 개발자가 받을 금액입니다. Apple의 [구독 조건](https://developer.apple.com/kr/app-store/subscriptions/)에 따라 구독자의 유료 이용 첫해에는 가격의 70%에서 세금을 뺀 금액을, 그 뒤에는 85%에서 세금을 뺀 금액을 받습니다. [App Store Small Business Program](https://developer.apple.com/kr/app-store/small-business-program/) 참여자는 처음부터 85%입니다. 고객 가격으로 계산한 MRR은 수수료와 세금만큼 부풀려집니다. 판매 보고서의 금액 열은 [App Store 수익금과 매출의 차이](/journal/app-store-proceeds-vs-sales/){: hreflang="en"} (영문)에, 결제 방식별 수수료는 [한국 App Store 수수료 표](/ko/journal/app-store-commission-in-korea/)에 있습니다.

### 2. 누구를 유료 구독자로 볼지

무료 체험은 아직 매출이 아닙니다. 신규 구독 특가와 구독 프로모션은 돈이 들어오기는 해도 한시적인 가격이라, 넣을지 말지 정해야 합니다. 표준 가격 구독만 세면 보수적인 값이 나옵니다. 할인 구독까지 넣으면 숫자가 커지는 대신 들쭉날쭉해집니다.

### 3. 통화

행마다 수익금 통화가 다르므로 통화별로 합한 뒤 환산합니다. Apple의 [보고서 안내](https://developer.apple.com/kr/help/app-store-connect/reference/reporting/sales-and-trends-reports-availability/)에 따르면 ‘판매 및 추세’의 달러 금액은 지난달 환율의 이동 평균으로 추정한 값입니다. 다른 도구는 다른 환율을 쓰므로 같은 보고서로 계산해도 합계가 조금씩 다를 수 있습니다.

### 4. 시점

MRR은 통장 잔액처럼 한 시점의 값입니다. 한 주나 한 달의 MRR이 필요하면 일별 MRR을 평균합니다. 30일치를 더하면 30배로 부풀려집니다. 보고서가 없는 날은 0이 아닌 빈 값으로 둡니다.

## MRR이 지난달 수익금과 다른 이유

판매 보고서는 연간 구독 갱신 금액을 갱신일에 전부 기록하지만 MRR에서는 12개월로 나눕니다. 그래서 연간 갱신이 몰린 달에는 수익금이 MRR보다 훨씬 크고, 갱신이 뜸한 다음 달에는 더 작습니다. 1회 구입, 유료 앱 판매, 환불은 수익금에만 들어갑니다.

금액이 확정됐는지도 다릅니다. ‘판매 및 추세’는 다음 날 바로 나오는 데이터이고, 최종 수익금은 [‘지불 및 재무 보고서’](https://developer.apple.com/kr/help/app-store-connect/view-sales-and-trends/download-and-view-reports)에 있습니다. 구독이 늘고 있는지 줄고 있는지는 MRR로, 입금액이 맞는지는 재무 보고서로 확인합니다.

## App Store Connect의 MRR

‘분석’에도 MRR이 있습니다. Apple이 [WWDC25](https://developer.apple.com/kr/videos/play/wwdc2025/252/)에서 소개한 구독 대시보드에는 활성 요금제, 유료 요금제와 함께 MRR이 나옵니다. Apple의 [지표 정의](https://developer.apple.com/kr/help/app-store-connect-analytics/reference/metrics-definitions/)에서는 ‘월 순환 수입’이라는 이름으로 찾을 수 있습니다. 활성 유료 구독에서 나온 수익을 월 기준으로 환산한 금액이라는 설명뿐이라, 그 수익이 개발자 수익금인지 고객 가격인지, 환율과 기간은 어떻게 환산하는지 알 수 없습니다. 직접 계산한 값과 다르면 위의 네 가지를 차례로 확인합니다.

같은 발표에서 Apple은 Analytics Reports API에 추가되는 구독 상태 보고서와 구독 이벤트 보고서가 기존 ‘판매 및 추세’의 구독 관련 보고서를 대체할 것이라고 밝혔습니다. 기존 구독 보고서는 아직 API로 받을 수 있습니다. 숫자를 어느 파일에서 가져오든 계산식은 같습니다.

## 일간 보고서는 언제 올라오나요?

일간 ‘판매 및 추세’ 보고서는 [다음 날](https://developer.apple.com/kr/help/app-store-connect/reference/reporting/sales-and-trends-reports-availability/) 받을 수 있습니다. 보고서의 [하루](https://developer.apple.com/kr/help/app-store-connect/view-sales-and-trends/download-and-view-reports)는 태평양 시간 자정부터 오후 11시 59분까지입니다. 한국 시간으로는 오후 5시부터 다음 날 오후 4시 59분까지이고, 미국 서머타임 기간에는 1시간씩 빨라집니다. 일간 보고서는 1년 동안만 보관되므로, MRR 기록을 길게 남기려면 받은 파일을 직접 저장해 둡니다.

## AppMeta Pulse의 계산 방식

Lagerland Apps가 만든 [AppMeta Pulse 앱](/ko/apps/appmeta-pulse/)은 관리자(Admin) 역할로 직접 발급한 [App Store Connect API 키](/ko/journal/app-store-connect-api-key-setup/)로 일간 구독 보고서를 받습니다. 키는 iPhone의 키체인에 저장됩니다. 행마다 위 공식으로 계산한 뒤 유럽중앙은행의 월평균 환율로 표시 통화에 맞춰 바꾸므로, 환산한 MRR은 추정치입니다. MRR은 ‘대시보드’, ‘구독’, ‘추세’ 화면과 위젯에 나옵니다. 가져온 일별 기록은 iPhone에 계속 남아 1년이 지난 MRR도 볼 수 있습니다. 내 앱의 숫자를 보려면 구독이나 평생 이용권이 필요합니다. MRR을 예측하는 기능은 없고, Apple이 보고서를 내기 전에 데이터를 보여 주지도 못합니다.

다른 도구가 궁금하다면 [RevenueCat과의 비교](/ko/alternatives/revenuecat/)를, 보고서의 숫자를 AI 앱에 넘겨 검산하고 싶다면 [App Store Connect MCP 서버](/journal/app-store-connect-mcp-server/){: hreflang="en"} (영문)를 참고합니다.

## 출처

2026년 12월 30일 확인했습니다.

- [Apple: 구독 보고서](https://developer.apple.com/kr/help/app-store-connect/reference/reporting/subscription-report)
- [Apple: 구독 이벤트 보고서](https://developer.apple.com/kr/help/app-store-connect/reference/reporting/subscription-events/)
- [Apple: 자동 갱신 구독](https://developer.apple.com/kr/app-store/subscriptions/)
- [Apple: App Store Small Business Program](https://developer.apple.com/kr/app-store/small-business-program/)
- [Apple: 판매 및 추세 보고서 안내](https://developer.apple.com/kr/help/app-store-connect/reference/reporting/sales-and-trends-reports-availability/)
- [Apple: 보고서 다운로드 및 보기](https://developer.apple.com/kr/help/app-store-connect/view-sales-and-trends/download-and-view-reports)
- [Apple: WWDC25 앱 분석 영상](https://developer.apple.com/kr/videos/play/wwdc2025/252/)
- [Apple: 앱 분석 지표 정의](https://developer.apple.com/kr/help/app-store-connect-analytics/reference/metrics-definitions/)
- [Apple: `salesReports`](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-salesreports){: hreflang="en"} (영문)
- [Stripe: ARR 계산](https://stripe.com/resources/more/what-is-arr-and-how-do-you-calculate-it){: hreflang="en"} (영문)
- [Stripe: 이탈률 계산](https://stripe.com/resources/more/what-is-an-average-churn-rate-here-is-how-to-figure-it-out){: hreflang="en"} (영문)
