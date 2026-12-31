---
lang: ko
layout: journal
slug: app-store-connect-api-key-setup
ref: /journal/app-store-connect-api-key-setup/
permalink: /ko/journal/app-store-connect-api-key-setup/
translated_from: 2026-10-29
last_updated: 2026-12-30
date: 2026-12-30
title: "App Store Connect API 키 발급: 권한과 .p8"
seo:
  title: "App Store Connect API Key 발급"
  description: "App Store Connect API 키는 ‘사용자 및 액세스’의 ‘통합’에서 만듭니다. .p8 파일은 한 번만 내려받을 수 있고, 팀 키와 개별 키는 권한이 다릅니다."
  keywords:
    - "app store connect api key"
    - "app store connect api key p8"
    - "app store connect api key roles"
    - "app store connect api key permissions"
    - "app store connect api key create"
    - "app store connect api key id"
    - "app store connect issuer id"
lede: "Issuer ID, Key ID, .p8 파일을 준비하는 데는 몇 분이면 됩니다. 헷갈리기 쉬운 것은 키 종류와 역할이고, .p8을 내려받을 기회는 한 번뿐입니다."
quick_answer: "App Store Connect API 키(API Key)는 계정 소유자나 관리자가 ‘사용자 및 액세스’ > ‘통합’ > ‘App Store Connect API’에서 만듭니다. 맨 처음에는 계정 소유자가 액세스를 요청해야 합니다. 역할을 골라 키를 생성하면 바로 .p8 파일을 내려받습니다. 다운로드는 한 번뿐이고 Apple은 사본을 보관하지 않습니다."
excerpt: "API 액세스 요청, 팀 키와 개별 키, 역할 선택, .p8 보관과 무효화, JWT까지 다룹니다."
faq:
  - q: "App Store Connect API 키는 어떻게 만드나요?"
    a: "계정 소유자나 관리자로 로그인해 ‘사용자 및 액세스’의 ‘통합’에서 ‘App Store Connect API’를 고르고 ‘팀 키’를 엽니다. ‘API 키 생성’(활성 키가 이미 있으면 + 버튼)을 클릭하고 이름과 역할을 정해 생성합니다. 그다음 .p8 파일을 내려받고, 페이지 위쪽의 Issuer ID와 키 옆의 Key ID를 복사합니다. 맨 처음에는 계정 소유자가 ‘액세스 요청’을 클릭하고 약관에 동의해야 합니다."
  - q: "팀 키와 개별 키는 무엇이 다른가요?"
    a: "팀 키는 계정의 모든 앱에 적용되고 권한은 만들 때 고른 역할을 따르며, 토큰에 Issuer ID를 씁니다. 개별 키는 만든 사람의 접근 권한과 역할을 그대로 따르고, 토큰에는 Issuer ID 대신 sub: user를 넣습니다. 개별 키는 프로비저닝 엔드포인트, Sales and Finance, notaryTool에 쓸 수 없고 한 사람이 한 번에 하나만 활성 상태로 둘 수 있습니다."
  - q: "Issuer ID와 Key ID는 어디에서 확인하나요?"
    a: "둘 다 ‘사용자 및 액세스’ > ‘통합’ > ‘App Store Connect API’에 있습니다. Issuer ID는 페이지 위쪽에 복사 버튼과 함께 표시되고 팀 키 전체에서 같습니다. Key ID는 활성 키 목록에서 키마다 표시됩니다. 개별 키의 Key ID는 내 프로필의 ‘개별 API 키’에 있습니다."
  - q: ".p8 파일을 잃어버리면 어떻게 하나요?"
    a: "새 키를 만들고 기존 키는 무효화합니다. .p8 파일은 한 번 내려받으면 링크가 사라지고, Apple이 사본을 보관하지 않아 다시 받을 방법이 없습니다."
  - q: "API 키에는 어떤 역할을 골라야 하나요?"
    a: "도구가 하는 일을 처리할 수 있는 역할 가운데 권한이 가장 적은 것을 고릅니다. 키를 생성한 뒤에는 역할을 바꿀 수 없습니다. 앱 관리(App Manager)는 버전 생성, App Store 정보 편집, 앱 제출, TestFlight, 앱 내 구입, Game Center 관리까지 되지만 고객 리뷰에 답하거나 판매 및 추세를 볼 수는 없습니다. 판매와 재정 관리는 보고서만 읽고 메타데이터는 고치지 못합니다. 관리자는 전부 가능하며, 관리자 키로는 사용자를 만들고 삭제할 수도 있습니다."
  - q: "API 토큰은 얼마나 유효한가요?"
    a: "대부분의 요청에서 최대 20분입니다. exp에서 iat를 뺀 수명이 이보다 길면 Apple이 토큰을 거부합니다. 예외로 일부 읽기 전용 리소스는 범위(scope)를 GET 요청으로 한정한 토큰을 최대 6개월까지 받아 줍니다. 요청마다 새 토큰을 만들 필요는 없고, Apple은 만료될 때까지 같은 토큰을 재사용하라고 권합니다."
mentioned_apps:
  - appmeta
read_time: "읽는 시간 5분"
---
App Store Connect API 키는 계정 소유자나 관리자가 App Store Connect의 ‘사용자 및 액세스’ > ‘통합’에서 만듭니다. 키는 공개 키와 개인 키 한 쌍으로, 공개 키는 Apple이 보관하고 개인 키는 `.p8` 파일로 한 번만 내려받습니다. 도구는 이 파일로 유효 시간이 짧은 토큰에 서명해 API 요청마다 붙입니다.

## App Store Connect API 연결에 필요한 값

| 항목 | 내용 | 확인하는 곳 |
|---|---|---|
| Issuer ID | 팀을 식별하는 UUID. 팀 키는 모두 같음 | ‘사용자 및 액세스’ > ‘통합’ > ‘App Store Connect API’ 페이지 위쪽(복사 버튼 있음) |
| Key ID | 키 하나를 가리키는 짧은 ID. 예: `2X9R4HXF34` | 활성 키 목록의 키 옆. 마우스를 올리면 복사 링크 표시 |
| 개인 키(.p8) | 토큰 서명에 쓰는 키. 작은 텍스트 파일 | 새 키 옆의 다운로드 링크(영문 문서에서는 ‘Download API Key’). 한 번만 사용 가능 |
| 역할 | 키로 할 수 있는 일의 범위 | 키를 생성할 때 ‘액세스’에서 선택. 이후 변경 불가 |

`.p8` 파일은 `-----BEGIN PRIVATE KEY-----`로 시작하는 PEM 형식 텍스트입니다. 도구에서 키 형식이 틀렸다는 오류가 나고 파일에 `BEGIN EC PRIVATE KEY`라고 적혀 있다면, App Store Connect에서 받은 키 대신 OpenSSL로 만든 키를 넣었을 가능성이 큽니다.

## 팀 키와 개별 키의 차이

키는 두 종류입니다. 설정 순서를 틀리는 것보다 종류를 잘못 고르는 쪽이 뒤탈이 큽니다.

| | 팀 키 | 개별 키 |
|---|---|---|
| 만들 수 있는 사람 | 계정 소유자 또는 관리자 | 계정 소유자, 관리자, 앱 관리, 고객 지원, 개발자, 마케팅. 본인 프로필에서 생성(관리자가 권한을 뺀 사용자는 불가) |
| 접근 범위 | 계정의 모든 앱, 선택한 역할. 앱별 제한 불가 | 만든 사용자의 앱 접근 권한과 역할 |
| 쓸 수 없는 곳 | 역할이 허용하지 않는 작업 | 프로비저닝 엔드포인트, Sales and Finance, notaryTool |
| 개수 | 여러 개 생성 가능 | 한 사람당 활성 키 1개 |
| 토큰 | `iss`에 Issuer ID | `sub`에 `user`, `iss` 없음 |

근거는 Apple의 [API 키 생성 문서](https://developer.apple.com/documentation/appstoreconnectapi/creating-api-keys-for-app-store-connect-api){: hreflang="en"} (영문)와 [App Store Connect API 도움말](https://developer.apple.com/kr/help/app-store-connect/get-started/app-store-connect-api/)입니다.

CI, 메타데이터 도구, 매출 대시보드처럼 계정 전체를 다루는 일에는 팀 키를 씁니다. 스크립트의 접근 범위를 한 사람이 볼 수 있는 만큼으로 묶고 싶다면 개별 키가 맞습니다. 다만 개별 키는 Sales and Finance를 읽지 못해 매출 도구에는 쓸 수 없습니다.

## 팀 키 생성 순서

1. **액세스 요청(처음 한 번)**. 계정 소유자가 ‘사용자 및 액세스’의 ‘통합’에서 ‘액세스 요청’을 클릭하고, 약관에 동의한 뒤 ‘제출’을 클릭합니다. Apple이 요청을 건별로 심사해 승인합니다.
2. **팀 키 열기**. ‘App Store Connect API’가 선택된 상태에서 ‘팀 키’를 고릅니다.
3. **키 추가**. ‘API 키 생성’을 클릭합니다. 활성 키가 이미 있으면 + 버튼을 클릭합니다.
4. **이름 입력**. 이름은 참고용입니다. 키를 쓸 도구나 컴퓨터 이름으로 지어 두면 나중에 무효화할 때 무엇이 멈추는지 알 수 있습니다.
5. **역할 선택**. ‘액세스’에서 고릅니다. 생성한 뒤에는 이름도 액세스 수준도 고칠 수 없어, 바꾸려면 키를 무효화하고 새로 만들어야 합니다.
6. **생성과 다운로드**. ‘생성’을 클릭한 뒤 새 키 옆의 다운로드 링크로 `.p8` 파일을 저장합니다. 페이지를 벗어나기 전에 받아 둡니다.
7. **Issuer ID와 Key ID 복사**. `.p8` 파일과 함께 도구에 입력합니다.

개별 키는 더 간단합니다. 오른쪽 위의 사용자 이름을 클릭해 ‘프로필 편집’을 고르고, ‘개별 API 키’에서 ‘키 생성’을 클릭한 뒤 내려받습니다.

## API 키의 권한(역할) 고르기

키의 역할은 팀 구성원에게 주는 역할과 같습니다. 아래 표는 Apple의 [역할 권한 표](https://developer.apple.com/kr/help/account/access/roles/)에서 API 도구가 주로 하는 작업만 추린 것입니다.

| 역할 | App Store 세부 사항 편집 | 버전 생성, 앱 제출 | 리뷰 답변 | 판매 및 추세 보고서 |
|---|---|---|---|---|
| 관리자(Admin) | 가능 | 가능 | 가능 | 가능 |
| 앱 관리(App Manager) | 가능 | 가능 | 불가 | 불가 |
| 마케팅 | 가능 | 버전 생성만 | 불가 | 불가 |
| 고객 지원 | 가능 | 불가 | 가능 | 불가 |
| 개발자 | 불가 | 불가 | 불가 | 불가 |
| 판매 | 불가 | 불가 | 불가 | 가능(보고서 접근 권한 필요) |
| 재정 관리 | 불가 | 불가 | 불가 | 가능 |

필요한 작업이 되는 역할 가운데 권한이 가장 적은 것을 고릅니다. 스크린샷이나 메타데이터 도구에는 앱 관리, 매출 대시보드에는 판매나 재정 관리가 맞습니다. 판매 역할로 보고서를 받으려면 ‘사용자 및 액세스’에서 주는 보고서 접근 권한이 따로 필요합니다. 메타데이터 편집, 리뷰 답변, 판매 조회를 모두 하는 도구라면 관리자여야 합니다. 관리자 키로는 사용자를 만들고 삭제할 수도 있으니, 파일을 다운로드 폴더에 그대로 두지 않습니다.

## .p8 파일 보관하기

Apple은 개인 키를 비밀번호처럼 다루라고 안내합니다. 다른 사람과 공유하지 않고, 코드 저장소나 클라이언트 쪽 코드에 넣지 않으며, 잃어버렸거나 노출됐다면 바로 무효화합니다. Apple에는 사본이 없으므로 내려받은 파일이 하나뿐인 원본입니다.

보관할 곳은 비밀번호 관리 앱, macOS 키체인, CI 서비스의 시크릿 저장소입니다. 옮긴 뒤에는 다운로드 폴더의 파일을 지웁니다. 팀 키는 여러 개 만들 수 있으니 도구마다 따로 발급하면, 하나를 무효화해도 나머지 도구는 멈추지 않습니다.

## API 키 무효화

한번 무효화한 키는 되살릴 수 없습니다. 무효화한 키는 ‘무효화됨’ 항목에 30일 동안 표시됩니다([API 키 무효화 문서](https://developer.apple.com/documentation/appstoreconnectapi/revoking-api-keys){: hreflang="en"} (영문)).

- 팀 키: 계정 소유자나 관리자가 ‘사용자 및 액세스’ > ‘통합’ > ‘App Store Connect API’에서 ‘팀 키’를 엽니다. ‘편집’을 클릭하고 키를 고른 뒤 ‘키 무효화하기’를 클릭하고 확인합니다.
- 다른 사람의 개별 키: 계정 소유자나 관리자가 같은 화면의 ‘개별 키’에서 처리합니다.
- 내 개별 키: ‘프로필 편집’의 ‘개별 API 키’에서 ‘무효화하기’를 클릭합니다.

키 파일이 든 노트북을 잃어버렸을 때, 사본을 가진 사람이 팀을 떠났을 때, 그 키를 쓰던 도구를 더는 쓰지 않을 때가 무효화할 시점입니다.

## JWT 토큰에 담기는 것

`.p8` 파일은 API로 전송되지 않습니다. 요청에는 도구가 내 컴퓨터에서 만들어 서명한 JSON Web Token([RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html){: hreflang="en"} (영문))이 붙습니다. 헤더에는 ES256으로 서명했다는 것과 Key ID(`kid`)를 적습니다. 페이로드에는 Issuer ID(`iss`), 발행 시각(`iat`), 만료 시각(`exp`), 대상(`aud`, 값은 `appstoreconnect-v1`)이 들어가고, 허용할 요청 목록인 `scope`를 더해 좁힐 수도 있습니다. Apple은 보관해 둔 공개 키로 서명을 확인하므로, 서명이 맞으면 개인 키를 가진 쪽이 보낸 요청임이 증명됩니다. 대부분의 요청에서 수명이 20분을 넘는 토큰은 거부됩니다. Apple은 만료 전까지 같은 토큰을 여러 요청에 재사용하라고 권합니다([토큰 생성 문서](https://developer.apple.com/documentation/appstoreconnectapi/generating-tokens-for-api-requests){: hreflang="en"} (영문)).

```
Header:  { "alg": "ES256", "kid": "2X9R4HXF34", "typ": "JWT" }
Payload: { "iss": "57246542-96fe-1a63-e053-0824d011072a",
           "iat": 1528407600, "exp": 1528408800,
           "aud": "appstoreconnect-v1" }
```

Apple 문서의 예시 값입니다. `exp`가 `iat`보다 1,200초 뒤라서 상한인 20분에 딱 맞습니다.

## 401, 403, 429 오류의 뜻

App Store Connect가 토큰을 받아들이지 않으면 보통 401과 `NOT_AUTHORIZED` 코드가 돌아옵니다. 흔한 원인은 서로 맞지 않는 Issuer ID와 Key ID, `kid`가 가리키는 것과 다른 키로 서명한 토큰, 20분을 넘는 수명, 틀어진 컴퓨터 시계입니다. Apple의 [상태 코드 표](https://developer.apple.com/documentation/appstoreconnectapi/about-the-http-status-code){: hreflang="en"} (영문)에 따르면 403 Forbidden은 키를 무효화했거나, 토큰 형식이 잘못됐거나, 키에 허용되지 않은 작업을 요청했을 때 나옵니다. 어떤 요청은 되고 어떤 요청은 안 된다면 역할 문제입니다. 429는 그 키의 호출 한도를 넘었다는 뜻이므로 잠시 기다렸다가 다시 요청합니다.

## AppMeta에 키 연결하기

Lagerland Apps가 만든 [AppMeta 앱](/ko/apps/appmeta/)은 App Store Connect용 Mac 앱이며 팀 키로 연결합니다. Issuer ID, Key ID, `.p8` 파일을 입력받기 때문에 Issuer ID가 없는 개별 키는 쓸 수 없습니다. 저장하기 전에 ‘연결 검증’으로 키를 시험하므로, ID가 서로 맞지 않거나 무효화된 키라면 설정 화면에 바로 오류가 나옵니다. 세 값은 그 Mac의 키체인에만 저장되고 iCloud로 동기화되지 않습니다. 토큰 서명도 Mac에서 하며, 중간에 AppMeta 서버는 없습니다. 내 계정 연결에는 Pro가 필요합니다(연 {P_YEARLY@appmeta} 또는 평생 이용권 {P_LIFETIME@appmeta}).

[키워드 입력란](/ko/journal/app-store-keyword-field-100-characters/)을 포함해 모든 로케일의 메타데이터를 고치고 버전을 만들어 제출하는 데까지는 앱 관리 역할로 충분합니다. 리뷰 답변과 판매 화면까지 키 하나로 쓰려면 관리자 역할이 필요합니다. 매출용 키를 따로 두고 싶다면 [AppMeta Pulse API 액세스 페이지](/apps/appmeta-pulse/api-access/){: hreflang="en"} (영문)에서 Pulse가 호출하는 엔드포인트와 필요한 역할(관리자)을 확인합니다.

## 출처

2026년 12월 30일 확인했습니다.

- [API 키 생성(Apple 개발자 문서)](https://developer.apple.com/documentation/appstoreconnectapi/creating-api-keys-for-app-store-connect-api){: hreflang="en"} (영문)
- [App Store Connect API(App Store Connect 도움말)](https://developer.apple.com/kr/help/app-store-connect/get-started/app-store-connect-api/)
- [Apple Developer Program 역할(계정 도움말)](https://developer.apple.com/kr/help/account/access/roles/)
- [API 키 무효화(Apple 개발자 문서)](https://developer.apple.com/documentation/appstoreconnectapi/revoking-api-keys){: hreflang="en"} (영문)
- [API 요청용 토큰 생성(Apple 개발자 문서)](https://developer.apple.com/documentation/appstoreconnectapi/generating-tokens-for-api-requests){: hreflang="en"} (영문)
- [HTTP 상태 코드(Apple 개발자 문서)](https://developer.apple.com/documentation/appstoreconnectapi/about-the-http-status-code){: hreflang="en"} (영문)
