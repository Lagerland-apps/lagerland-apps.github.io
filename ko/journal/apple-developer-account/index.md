---
lang: ko
layout: journal
slug: apple-developer-account
permalink: /ko/journal/apple-developer-account/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "애플 개발자 계정 만들기: 비용, 개인과 조직 등록, 갱신"
seo:
  title: "애플 개발자 계정 비용·등록·갱신"
  description: "애플 개발자 계정은 무료로 만들고, App Store에 앱을 올릴 때 연 99달러(한국 표시 ￦129,000)를 냅니다. 개인과 조직의 준비물, 갱신 방법도 있습니다."
  keywords:
    - "애플 개발자 계정"
    - "애플 개발자 계정 비용"
    - "애플 개발자 등록"
    - "애플 개발자 등록 무료"
    - "애플 개발자 계정 갱신"
    - "애플 개발자 계정 등록"
    - "애플 개발자 계정 만들기"
lede: "내 iPhone에서 앱을 돌려 보는 데는 돈이 들지 않습니다. App Store에 올릴 때부터 유료 멤버십이 필요하고, 개인으로 등록하면 실명이 판매자로 표시됩니다."
quick_answer: "애플 개발자 계정은 무료로 만들 수 있고, App Store에 앱을 올리려면 연 99달러인 Apple Developer Program에 가입해야 합니다. 한국 App Store의 Apple Developer 앱에는 ￦129,000으로 표시됩니다. 개인은 법적 이름으로, 조직은 법인명과 D-U-N-S 번호로 등록합니다."
excerpt: "계정은 무료로 만들 수 있지만 앱을 올리려면 유료 멤버십이 필요합니다. 만료되면 생기는 일도 설명합니다."
faq:
  - q: "애플 개발자 계정은 무료인가요?"
    a: "네, Apple 계정으로 로그인해 Apple Developer 계약에 동의하면 무료로 등록됩니다. Xcode로 내 기기에서 앱을 테스트할 수 있습니다. App Store 배포와 TestFlight, App Store Connect는 유료인 Apple Developer Program 멤버만 씁니다."
  - q: "애플 개발자 계정 비용은 얼마인가요?"
    a: "Apple Developer Program의 연회비는 미화 99달러입니다. 지역에 따라 다를 수 있고 등록 과정에서 현지 통화로 표시됩니다. 2026년 12월 30일 한국 App Store의 Apple Developer 앱에는 ￦129,000으로 올라 있습니다."
  - q: "개인과 조직 등록은 무엇이 다른가요?"
    a: "App Store에 표시되는 판매자 이름과 준비 서류가 다릅니다. 개인은 법적 이름이 표시되고 D-U-N-S 번호가 필요 없습니다. 조직은 법인명이 표시되고 D-U-N-S 번호, 계약할 법적 권한, 조직 도메인의 이메일과 웹사이트가 필요합니다. 개인 사업자는 개인으로 등록합니다."
  - q: "멤버십이 만료되면 앱은 어떻게 되나요?"
    a: "App Store에서 더 이상 내려받을 수 없고 새 앱이나 업데이트도 제출하지 못합니다. 이미 설치된 앱은 계속 작동합니다. 갱신하면 무료 앱은 24시간 안에, 유료 앱은 유료 애플리케이션 계약을 수락한 뒤 다시 제공되며 앱을 다시 제출할 필요는 없습니다."
  - q: "D-U-N-S 번호는 어디서 받나요?"
    a: "Dun & Bradstreet(D&B)에서 무료로 받습니다. 이미 번호가 있는지 먼저 조회하고, 없으면 회사 정보를 내고 신청합니다. 발급에 영업일 기준 최대 5일, Apple이 정보를 받기까지 다시 최대 2일이 걸립니다."
  - q: "미성년자도 애플 개발자 계정을 만들 수 있나요?"
    a: "유료 프로그램은 성인만 등록할 수 있습니다. 미성년자는 부모나 보호자가 자신의 Apple 계정으로 등록한 뒤 그 계정을 함께 쓸 수 있다고 Apple이 안내합니다."
mentioned_apps:
  - appmeta
read_time: "읽는 시간 2분"
---

Apple 개발자 계정은 무료 등록과 유료 멤버십으로 나뉩니다. 내 기기에서 앱을 시험하는 것은 무료 계정으로도 됩니다. App Store에 올리려면 연 99달러인 [Apple Developer Program](https://developer.apple.com/kr/programs/enroll/)에 가입해야 합니다.

## 무료 계정과 유료 멤버십의 차이

| 항목 | 무료 등록 | Apple Developer Program |
|---|---|---|
| Xcode와 운영 체제 베타 | 가능 | 가능 |
| 내 기기에서 앱 테스트 | 가능(제한 있음) | 가능 |
| App Store 배포 | 불가 | 가능 |
| TestFlight, App Store Connect | 불가 | 가능 |
| 코드 수준 지원 | 불가 | 가능 |

무료 계정으로 Xcode에 로그인하면 ‘개인 팀’으로 표시되고 [다음 제한](https://developer.apple.com/kr/help/account/basics/about-your-developer-account)이 붙습니다.

- 앱 ID 최대 10개, 7일 뒤 만료
- 등록 기기 최대 3대, 7일 뒤 만료
- 기기당 설치 앱 최대 3개
- 프로비저닝 프로파일 7일 뒤 만료, 이후 앱을 다시 빌드해 설치

## 애플 개발자 계정 비용

Apple Developer Program의 연회비는 [미화 99달러](https://developer.apple.com/kr/help/account/membership/program-enrollment)입니다. 지역에 따라 가격이 다를 수 있고, 등록 과정에서 현지 통화로 표시됩니다. [한국 App Store의 Apple Developer 앱](https://apps.apple.com/kr/app/apple-developer/id640199958)에는 2026년 12월 30일 현재 ￦129,000으로 올라 있습니다. 세금이 따로 붙을 수 있습니다.

비영리 단체와 인가 교육기관, 정부 기관은 [연회비 면제](https://developer.apple.com/kr/help/account/membership/fee-waivers)를 요청할 수 있습니다. 유료 앱이나 앱 내 구입을 팔지 않는 조직만 해당되고 개인과 개인 사업자는 제외됩니다. 학생 할인은 없습니다. 직원에게만 앱을 배포하는 조직용 Apple Developer Enterprise Program은 연 299달러입니다.

## 개인으로 등록할 때 필요한 것

- 이중 인증이 켜진 Apple 계정
- 성인([한국은 19세](https://www.law.go.kr/법령/민법))
- 법적 이름(한국어 이름은 로마자 표기도 필요)
- 이메일, 전화번호, 주소(사서함 불가)

이름 자리에 별칭이나 회사명을 쓰면 승인이 늦어질 수 있습니다. 등록한 법적 이름은 App Store에 판매자로 표시됩니다. 개인 사업자도 개인으로 등록하므로 상호 대신 이름이 나옵니다. [신원 확인](https://developer.apple.com/kr/help/account/membership/identity-verification) 과정에서 정부가 발급한 식별번호나 사진이 있는 신분증 이미지를 요청받기도 합니다.

## 조직으로 등록할 때 필요한 것

- 법인 자격(상호, 지점명, 가명 불가)
- [D-U-N-S 번호](https://developer.apple.com/kr/help/account/membership/D-U-N-S/)(정부 기관은 제외)
- 조직을 대신해 계약할 법적 권한
- 조직 도메인의 직장 이메일
- 공개돼 있고 정상 작동하는 조직 웹사이트

등록하는 사람이 소유자나 설립자가 아니면 권한을 확인해 줄 보증인이 필요합니다. Apple이 공증된 사업자 등록 서류를 요청하는 경우도 있습니다. 개인 계정을 나중에 조직 계정으로 바꾸려면 Apple에 문의합니다.

## 등록 순서

1. Apple 계정에서 이중 인증을 켭니다.
2. Apple Developer 앱이나 [웹](https://developer.apple.com/kr/programs/enroll/)에서 등록을 시작합니다.
3. 개인과 조직 가운데 하나를 고르고 정보를 입력합니다.
4. 정보가 확인되면 사용권 계약에 동의하고 멤버십을 구입합니다.
5. 구입 후 24시간이 지나도 확인 메일이 오지 않으면 Apple에 문의합니다.

개인이 웹에서 신용카드로 결제할 때는 본인 명의의 카드를 씁니다. 다른 사람의 카드로 결제하면 등록이 늦어지고 신분증 사본을 내야 합니다.

유료 앱이나 앱 내 구입을 한국에서 팔 국내 개발자는 사업자등록번호나 국세청 등록번호도 준비합니다. [Apple Developer Program 사용권 계약](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/){: hreflang="en"} (영문)은 이 번호가 없으면 한국 App Store에서 앱이 내려가거나 정산이 보류될 수 있다고 정합니다. 판매할 때 내는 수수료는 [애플 수수료 계산](/ko/journal/app-store-commission-in-korea/)에 있습니다.

## 갱신과 만료

갱신 방법은 어디에서 가입했는지에 따라 다릅니다.

- **웹에서 가입:** 만료 30일 전부터 계정 페이지에서 직접 [갱신](https://developer.apple.com/kr/help/account/membership/renewal)(웹 자동 갱신은 한국 미지원)
- **Apple Developer 앱에서 가입:** 취소할 때까지 매년 자동 갱신되는 구독

만료되면 App Store에서 앱을 내려받을 수 없고 업데이트도 제출하지 못합니다. 이미 설치된 앱은 계속 작동합니다. 만료 뒤에도 언제든 갱신할 수 있으며, 갱신하면 무료 앱은 24시간 안에 다시 올라옵니다. 유료 앱은 App Store Connect에서 유료 애플리케이션 계약을 수락해야 합니다. 갱신하지 않고 두면 등록한 테스트 기기 목록은 만료 180일 뒤 삭제됩니다.

## 계정을 만든 뒤

App Store Connect에서 앱을 만들고 심사에 제출합니다. 걸리는 시간과 거절 사유는 [앱 심사 기간과 거절 사유](/ko/journal/app-review-time-and-rejections/)에, 도구 연결에 쓰는 키는 [App Store Connect API 키 발급](/ko/journal/app-store-connect-api-key-setup/)에 있습니다.

Lagerland Apps가 만든 [AppMeta 앱](/ko/apps/appmeta/)은 App Store에 올릴 이름, 부제, 키워드, 설명을 Mac에서 언어별로 편집하는 도구입니다. 무료로는 샘플 데이터 데모만 실행되고, 내 계정을 연결하려면 Pro와 API 키가 필요합니다. 개발자 계정 등록이나 빌드 업로드는 하지 못합니다.

## 출처

2026년 12월 30일 확인했습니다.

- [Apple: 등록하기](https://developer.apple.com/kr/programs/enroll/)
- [Apple: 프로그램 등록](https://developer.apple.com/kr/help/account/membership/program-enrollment)
- [Apple: 개발자 계정 개요](https://developer.apple.com/kr/help/account/basics/about-your-developer-account)
- [Apple: 신원 확인](https://developer.apple.com/kr/help/account/membership/identity-verification)
- [Apple: D-U-N-S 번호](https://developer.apple.com/kr/help/account/membership/D-U-N-S/)
- [Apple: 연회비 면제](https://developer.apple.com/kr/help/account/membership/fee-waivers)
- [Apple: 프로그램 갱신](https://developer.apple.com/kr/help/account/membership/renewal)
- [Apple: Apple Developer Program 사용권 계약](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/){: hreflang="en"} (영문)
- [한국 App Store: Apple Developer 앱](https://apps.apple.com/kr/app/apple-developer/id640199958)
- [국가법령정보센터: 민법](https://www.law.go.kr/법령/민법)
