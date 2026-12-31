---
lang: ko
layout: journal
slug: what-an-iphone-app-can-actually-block
ref: /journal/what-an-iphone-app-can-actually-block/
permalink: /ko/journal/what-an-iphone-app-can-actually-block/
translated_from: 2026-11-08
last_updated: 2026-12-30
date: 2026-12-30
title: "아이폰 앱 제한으로 막을 수 있는 것과 없는 것"
seo:
  title: "아이폰 앱 제한 설정, 막히는 것과 안 막히는 것"
  description: "아이폰 앱 제한은 스크린 타임이나 차단 앱으로 겁니다. 차단 앱은 앱과 Safari 웹사이트를 막지만 다른 기기는 못 막고, 설정에서 권한을 끄면 모두 풀립니다."
  keywords:
    - "아이폰 앱 제한"
    - "아이폰 앱 제한 시간"
    - "아이폰 앱 제한 설정"
    - "아이폰 앱 제한 기능"
    - "아이폰 사이트 차단"
lede: "App Store의 차단 앱은 직접 앱을 막지 못하고 iOS에 막아 달라고 요청합니다. 내가 무엇을 막았는지 차단 앱이 모르는 것도, 마음먹으면 언제든 풀 수 있는 것도 그래서입니다."
quick_answer: "아이폰 앱 제한은 ‘설정’의 스크린 타임이나 App Store의 차단 앱으로 걸고, 어느 쪽이든 실제로 막는 것은 iOS입니다. 차단 앱은 고른 앱과 카테고리, Safari의 웹사이트를 막습니다. 하지만 차단 화면은 알림을 멈추지 못하고 다른 기기에도 적용되지 않으며, 설정에서 권한을 해제하면 약 15초 만에 모두 풀립니다."
excerpt: "iPhone에서 앱을 실제로 막는 것은 iOS입니다. 차단 앱이 막는 것과 못 막는 것, 푸는 데 걸리는 시간을 비교합니다."
faq:
  - q: "아이폰에서 Instagram을 차단할 수 있나요?"
    a: "네. 차단 앱에서 Instagram을 고르면 아이콘을 탭해도 앱 대신 차단 화면이 나옵니다. 고를 때 웹 콘텐츠도 넣으면 Safari의 instagram.com까지 막힙니다. 다만 Instagram 알림은 계속 올 수 있고, iPad나 노트북에서는 그대로 열립니다. 설정에서 차단 앱의 권한을 해제하면 모든 차단이 한 번에 풀립니다."
  - q: "절대 풀 수 없는 앱 차단 앱이 있나요?"
    a: "내 iPhone이라면 없습니다. Apple이 권한을 해제하는 길을 일부러 사용자에게 남겨 두었기 때문입니다. 설정에서 차단 앱의 권한을 해제하면 모든 차단 화면이 사라집니다. 차단 앱은 자기가 삭제되지 않게 막거나 수학 문제, 대기 시간을 넣을 수 있지만 영원히 막지는 못합니다. 예외는 다른 사람이 스크린 타임 비밀번호를 가진 기기인데, 그것은 스스로 거는 제한보다 자녀 보호에 가깝습니다."
  - q: "Family Controls API는 무엇인가요?"
    a: "차단 앱이 스크린 타임 API를 쓰려면 가장 먼저 거쳐야 하는 Apple 프레임워크입니다. 하는 일은 두 가지입니다. 하나는 사용자에게 권한을 받는 일로, 스스로 제한하는 개인 모드와 가족 공유의 보호자가 미성년 자녀를 관리하는 자녀 모드가 있습니다. 다른 하나는 앱, 카테고리, 웹 도메인을 고르는 시스템 화면(FamilyActivityPicker)을 띄우는 일입니다. 고른 결과는 이름을 알 수 없는 토큰으로만 돌아옵니다. App Store에 배포하려면 Apple에 요청해 별도 권한을 받아야 합니다."
  - q: "앱 차단 앱은 인터넷이 없어도 작동하나요?"
    a: "네, 스크린 타임 API를 쓰는 차단 앱은 작동합니다. 차단 상태가 기기 안에 저장되고 iOS가 직접 적용하므로 비행기 모드에서도 그대로입니다. DNS나 VPN 방식은 반대입니다. 네트워크 통신만 거르기 때문에 오프라인으로 작동하는 앱이나 이미 저장된 콘텐츠는 막지 못하고, 설정에서 프로파일을 끄면 바로 풀립니다."
  - q: "차단 앱은 내가 어떤 앱을 막았는지 볼 수 있나요?"
    a: "아니요. 개발사의 약속과 상관없이 iOS가 알려 주지 않습니다. Apple의 선택 화면은 앱 이름 대신 토큰을 건네며, Apple 문서에 따르면 토큰은 무엇을 골랐는지 드러내지 않습니다. 차단 앱은 이 토큰을 저장했다가 차단을 걸 때 iOS에 다시 넘길 뿐, 앱 식별자나 이름은 받지 않습니다. 받은 적이 없으니 기록하거나 팔거나 유출할 수도 없습니다."
  - q: "스크린 타임과 차단 앱 중 무엇이 좋나요?"
    a: "먼저 스크린 타임을 써 보고, 자꾸 풀게 되면 차단 앱을 더하면 됩니다. 스크린 타임은 무료이고, ‘모든 기기에서 공유’를 켜면 같은 Apple 계정의 기기에 모두 적용되며, 비밀번호를 다른 사람에게 맡길 수도 있습니다. 대신 내가 정한 비밀번호를 입력하거나 제한을 무시하는 버튼을 누르면 풀립니다. 차단 앱은 같은 iOS 기능을 쓰지만 푸는 조건을 바꾸고, 차단 화면에 더 쓸모 있는 정보를 보여 줄 수 있습니다. 둘을 함께 쓸 때 가장 잘 맞는 사람도 많습니다."
mentioned_apps:
  - earnlock
read_time: "읽는 시간 7분"
---
iPhone의 앱 제한은 ‘설정’의 스크린 타임으로 걸거나 App Store의 차단 앱으로 겁니다. 어느 쪽이든 실제로 막는 것은 iOS입니다. 스크린 타임은 내 Apple 기기에 모두 적용할 수 있지만, 차단 앱은 설치한 iPhone에서 고른 앱과 웹사이트만 막습니다.

차단 앱이 뒤에서 지켜보다가 Instagram이 열리는 순간 막는다고 생각하기 쉽지만, 그럴 수 있는 앱은 없습니다. App Store에서 받은 앱은 어떤 앱이 실행되는지 볼 수 없고, 백그라운드에서 계속 돌 수도 없고, 다른 앱 위에 아무것도 그리지 못합니다. 그래서 모든 차단 앱은 Apple이 2021년에 내놓고 조금씩 넓혀 온 세 가지 프레임워크로 iOS에 차단을 맡깁니다. 할 수 있는 일, 돈을 더 내도 못 하는 일, 푸는 방법이 모두 여기서 정해집니다.

## 아이폰 앱 제한 설정하고 푸는 방법

[iOS 27](https://support.apple.com/ko-kr/guide/iphone/iphb0c7313c9/ios)에서는 설정 > 스크린 타임에 두 가지 제한이 있습니다. 함께 쓰는 Apple 기기가 모두 27 버전 이상이어야 합니다.

- **하루 사용 시간:** ‘허용 시간’에서 게임, 소셜 미디어 같은 카테고리마다 시간을 정합니다. 앱에 연결된 웹사이트가 있으면 함께 제한됩니다.
- **쓸 수 있는 시간대:** ‘스크린 타임 시간 지정’에서 ‘시간 지정’을 켜고 ‘시간 지정 추가’로 요일과 시간대를 정합니다.

풀 때는 [같은 화면](https://support.apple.com/ko-kr/guide/iphone/iphbfa595995/ios)에서 ‘시간 지정’을 끄거나, ‘허용 시간’ > ‘카테고리 관리’에서 그 카테고리를 삭제합니다.

[iOS 26](https://support.apple.com/ko-kr/guide/iphone/iphb0c7313c9/26/ios/26)에서는 이름이 ‘앱 시간 제한’과 ‘다운타임’이고, 앱을 하나씩 골라 제한할 수도 있습니다. 기본 설정에서는 제한 시간이 다 돼도 무시하고 계속 쓸 수 있습니다. 다운타임에 앱이 아예 열리지 않게 하려면 스크린 타임 암호를 정하고 ‘다운타임에 차단’을 켭니다.

사이트 하나를 막는 방법은 [iOS 26 안내](https://support.apple.com/ko-kr/guide/iphone/iph3ff83f3b1/26/ios/26)에 있습니다. ‘콘텐츠 및 개인정보 보호 제한’을 켜고 웹 콘텐츠에서 성인 웹사이트 제한을 고른 다음, ‘허용 안 함’ 아래에 차단할 주소를 추가합니다.

화면별 순서와 앱 비교는 [스크린타임 제한 가이드](/ko/guides/iphone-screen-time-limits/)에 있습니다. 비밀번호를 잊었거나 제한이 걸리지 않는다면 [스크린 타임 비밀번호 재설정](/ko/journal/screen-time-not-working/)부터 확인합니다.

## 아이폰에서 앱을 실제로 막는 것은?

합쳐서 스크린 타임 API라고 부르는 세 가지 프레임워크이고, WWDC21의 [Meet the Screen Time API](https://developer.apple.com/videos/play/wwdc2021/10123/){: hreflang="en"} (영문)에서 공개됐습니다. 네 번째인 ManagedSettingsUI는 차단 화면의 모양만 정합니다.

| 프레임워크 | 하는 일 | 개발자가 쓰는 타입 | 할 수 없는 일 |
|---|---|---|---|
| [FamilyControls](https://developer.apple.com/documentation/familycontrols){: hreflang="en"} (영문) | 권한 받기, 앱 선택 화면 띄우기 | `AuthorizationCenter`, [`FamilyActivityPicker`](https://developer.apple.com/documentation/familycontrols/familyactivitypicker){: hreflang="en"} (영문), [`FamilyActivitySelection`](https://developer.apple.com/documentation/familycontrols/familyactivityselection){: hreflang="en"} (영문) | 고른 앱이 무엇인지 차단 앱에 알려 주기 |
| [ManagedSettings](https://developer.apple.com/documentation/managedsettings){: hreflang="en"} (영문) | 제한 적용하기 | `ManagedSettingsStore`, [`ShieldSettings`](https://developer.apple.com/documentation/managedsettings/shieldsettings){: hreflang="en"} (영문)의 `.applications`, `.applicationCategories`, `.webDomains`, [`ApplicationSettings`](https://developer.apple.com/documentation/managedsettings/applicationsettings){: hreflang="en"} (영문)의 `denyAppRemoval` | 권한을 해제한 뒤에도 제한 유지하기 |
| [DeviceActivity](https://developer.apple.com/documentation/deviceactivity){: hreflang="en"} (영문) | 시간표와 사용량 기준 처리하기 | `DeviceActivityCenter`, `DeviceActivitySchedule`, [`DeviceActivityEvent`](https://developer.apple.com/documentation/deviceactivity/deviceactivityevent){: hreflang="en"} (영문), `DeviceActivityMonitor` | 코드를 계속 실행하기(확장 기능은 이벤트가 있을 때만 깨어남) |
| [ManagedSettingsUI](https://developer.apple.com/documentation/managedsettingsui/shieldconfiguration){: hreflang="en"} (영문) | 차단 화면 꾸미기 | `ShieldConfigurationDataSource`, `ShieldActionDelegate` | 제목, 부제, 아이콘, 버튼 2개 말고 다른 것 그리기 |

앱 안에서 일어나는 일은 단순합니다. 먼저 `AuthorizationCenter.shared`로 권한을 요청합니다. 스스로 제한할 때는 `.individual` 모드, 가족 공유의 보호자라면 `.child` 모드입니다. 그다음 선택 화면을 띄우고, 돌아온 값을 `ManagedSettingsStore`의 `store.shield.applications`에 넣으면 차단이 걸립니다. `DeviceActivityCenter`에 일정을 등록해 두면 시간대가 바뀌거나 사용량 기준에 닿을 때 iOS가 `DeviceActivityMonitor` 확장 기능을 깨우고, 확장 기능이 차단 내용을 바꿉니다.

차단 앱이 생각보다 적은 이유는 두 가지입니다. 우선 Family Controls를 쓰려면 [`com.apple.developer.family-controls`](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.family-controls){: hreflang="en"} (영문) 권한이 필요하고, App Store에 배포하려면 Apple에 따로 요청해야 합니다. 또 `DeviceActivityMonitor`는 늘 켜져 있는 프로세스가 아니어서, iOS가 깨우면 잠깐 일하고 다시 멈춥니다. 차단 앱이 “계속” 한다고 말하는 일도 실제로는 Apple이 정한 순간에만 일어납니다.

## 차단 앱은 왜 내가 고른 앱을 모르나요?

앱을 고르는 화면 `FamilyActivityPicker`가 Apple의 것이기 때문입니다. 이 화면은 차단 앱 밖의 별도 프로세스에서 설치된 앱을 보여 주고, 고른 결과를 `ApplicationToken`, `ActivityCategoryToken`, `WebDomainToken`이라는 토큰으로만 돌려줍니다. Apple의 [`Token`](https://developer.apple.com/documentation/managedsettings/token){: hreflang="en"} (영문) 문서에 따르면 토큰은 어떤 앱이나 웹사이트인지 드러내지 않습니다. `ApplicationToken` 페이지는 사용자의 개인 데이터에 접근하지 않고도 앱을 제한하기 위한 것이라고 적고 있습니다.

차단 앱은 이 토큰을 읽지 못한 채 갖고 있다가 차단을 걸 때 ManagedSettings에 돌려줄 뿐입니다. 앱 식별자도 이름도 받지 않고, 토큰에서 이름을 알아낼 방법도 없습니다. 토큰은 받은 앱 안에서만 쓸 수 있고, 설정에서 권한을 해제하면 함께 무효가 됩니다.

그래서 데이팅 앱을 막았든 주식 앱을 막았든, 차단 앱은 그 사실을 기록할 수 없습니다. 개발사의 약속을 믿을 필요가 없는 셈입니다. Lagerland Apps가 앱을 만들어 온 분야 가운데 개인정보가 이만큼 확실하게 지켜지는 곳은 없습니다.

대신 차단 앱에는 불편한 점이 남습니다.

- 남들이 자주 막는 앱을 한 번에 차단하는 버튼을 만들 수 없습니다. 차단 앱이 앱 이름을 지정하지 못하기 때문입니다.
- 지금 어떤 앱을 차단 중인지 문장으로 알려 줄 수 없습니다.
- 사용자가 앱을 고르기는 했는지조차 개발사는 알 수 없습니다. “아무것도 안 막혀요”라는 문의가 오면 스크린샷을 주고받으며 확인해야 합니다.

Apple이 편의보다 개인정보를 택한 결과이고, Lagerland Apps는 옳은 선택이라고 봅니다.

## 방법마다 무엇을 막나요?

‘앱 차단’이라고 부르는 방식은 다섯 가지이고, 막는 지점이 서로 다릅니다. 가격보다 이 차이를 먼저 보는 편이 좋습니다.

| 방식 | 막는 것 | 못 막는 것 | 벗어나는 방법 | 오프라인 작동 | 맞는 사람 |
|---|---|---|---|---|---|
| **기본 스크린 타임** ([Apple 설정 안내](https://support.apple.com/ko-kr/guide/iphone/iphbfa595995/ios)) | 앱과 카테고리 시간 제한(iOS 27 ‘허용 시간’, iOS 26 이하 ‘앱 시간 제한’), 화면을 쉬는 시간대(iOS 27 ‘스크린 타임 시간 지정’, iOS 26 이하 ‘다운타임’), 콘텐츠 등급, 웹 콘텐츠. ‘모든 기기에서 공유’를 켜면 다른 기기에도 적용 | Apple이 정한 분류를 벗어난 것. 해제 조건도 바꿀 수 없음 | 내가 정한 비밀번호 입력, 또는 제한 무시 버튼 | 됨 | 아직 안 써 본 사람. 무료이고 Mac과 iPad에도 적용 |
| **Family Controls 차단 앱** (Opal, one sec, ScreenZen, Jomo, EarnLock) | 설치한 iPhone에서 고른 앱이나 Apple 카테고리. 지원하는 앱이라면 Safari의 웹 도메인도 | 알림, 다른 기기, 권한을 해제한 뒤의 모든 것 | 앱에 들어 있는 비상 해제, 그다음은 설정에서 권한 해제 | 됨. 차단 상태가 기기에 있고 iOS가 적용 | 기다리기나 비밀번호 입력 말고 다른 해제 조건을 원하는 사람 |
| **DNS나 VPN 콘텐츠 필터** ([NetworkExtension](https://developer.apple.com/documentation/networkextension){: hreflang="en"} (영문)) | 기기 전체의 도메인과 통신(고르지 않은 앱 포함) | 프로파일이 꺼져 있을 때의 셀룰러 통신, 앱 안의 암호화 DNS, 꼭 필요한 서비스와 CDN을 함께 쓰는 서비스 | 설정에서 VPN 끄기, 약 3번 탭 | 안 됨. 네트워크에서 거르는 방식 | 특정 앱보다 광고, 성인 사이트 같은 분류를 통째로 막으려는 사람 |
| **별도 기기나 잠금 상자** (피처폰, 타이머 금고, Brick의 NFC 태그) | 두고 온 기기의 모든 것 | 주변의 다른 화면 | 두고 온 물건을 직접 가져오기 | 됨 | 글쓰기, 식사, 잠처럼 한곳에서 보내는 한 시간이 문제인 사람 |
| **흑백 화면과 동선 늘리기** (색상 필터, 집중 모드, 홈 화면에서 앱 빼기) | 없음. 화면이 밋밋해지고 앱을 여는 데 시간이 더 걸릴 뿐 | 마음먹고 열면 전부 | 설정에서 3번 탭, 또는 Spotlight | 됨 | 이유 없이 앱을 열고 40분씩 보는 사람. 참기 힘든 충동에는 덜 맞음 |

고르지 않은 앱의 통신까지 막는 방식은 DNS나 VPN 필터뿐입니다. 그래서 성인 콘텐츠를 막는 데는 맞지만, 오전 9시부터 오후 5시까지 X 앱만 막는 용도로는 맞지 않습니다. VPN 방식에는 Apple 심사 규정이 있습니다. [App Store 심사 지침 5.4](https://developer.apple.com/kr/app-store/review/guidelines/)는 VPN 앱이 `NEVPNManager`를 써야 하고 조직으로 등록한 개발자만 제공할 수 있다고 정합니다. 콘텐츠 필터 권한도 Apple이 건마다 따로 내주므로 이런 앱은 많지 않습니다.

## 아이폰에서 Instagram을 차단할 수 있나요?

네, 앱은 막힙니다. 웹사이트, 알림, 다른 기기는 사정이 다릅니다.

**앱은 확실히 막힙니다.** 선택 화면에서 Instagram을 고르면 아이콘을 탭해도 앱이 실행되지 않고 차단 화면이 나옵니다. 화면 뒤에서 앱이 열리거나 피드가 새로 고쳐지지도 않습니다.

**웹사이트도 대체로 막힙니다.** `ShieldSettings.webDomains`는 Safari에 적용됩니다. 선택 화면에서 웹 콘텐츠를 고르면 Safari의 instagram.com도 앱처럼 막힙니다. 다른 브라우저나 앱 안에서 뜨는 웹 화면은 막힐지 장담하기 어려우니 믿지 않는 편이 좋습니다.

**알림은 차단 화면만으로는 막지 못합니다.** 차단 화면은 앱이 열리는 것을 막을 뿐이고 알림은 그대로 옵니다. 배지와 배너 때문에 앱을 열게 된다면 집중 모드가 더 맞고, 둘을 함께 써도 됩니다. 스크린 타임의 다운타임은 [앱과 알림을 함께 차단](https://support.apple.com/ko-kr/guide/iphone/iphb0c7313c9/26/ios/26)합니다(iOS 26 기준). 차단 앱 가운데 Brick은 [App Store 설명](https://apps.apple.com/kr/app/id6448794069){: hreflang="en"} (영문)에서 방해되는 앱과 그 알림을 함께 잠시 없앤다고 밝힙니다.

**다른 기기는 막지 못합니다.** 차단 상태는 그 iPhone에만 저장되므로 iPad, Mac, 회사 노트북에서는 그대로 열립니다. macOS의 Family Controls로는 이런 차단을 만들 수 없어서, Mac까지 막아 주는 차단 앱은 Mac에서 다른 방식을 씁니다.

## 절대 풀 수 없는 아이폰 앱 제한이 있나요?

내 기기라면 없습니다. Apple이 일부러 그렇게 만들었습니다. 앱 하나가 휴대폰을 영영 제한할 수 있다면 악성 앱이 나오는 순간 수많은 휴대폰을 못 쓰게 됩니다. 그래서 푸는 길은 늘 사용자에게 있습니다.

차이는 푸는 데 걸리는 시간과 그때 드는 수고에 있습니다. 쉬운 방법부터 적으면 이렇습니다.

| 푸는 방법 | 걸리는 시간 | 잃는 것 | 차단 앱이 아는지 |
|---|---|---|---|
| “지금 꼭 필요해요” 같은 버튼(있는 앱만) | 1~2번 탭, 5초 미만 | 없음 | 앎. 앱 안에서 일어나는 일 |
| 타이머나 심호흡 화면 기다리기 | 5~60초 | 주의력. 애초에 아끼려던 것 | 앎 |
| 수학 문제 풀기, 긴 문장 입력하기 | 20~60초 | 집중력. 일부러 쓰게 하는 방식 | 앎 |
| 차단 앱 삭제 | 약 10초(`denyAppRemoval`이 켜져 있으면 불가) | 설정, 사용 기록, 연속 기록 | 모름. 앱이 사라짐 |
| 설정에서 차단 앱의 권한 해제 | 위치를 알면 약 15초 | 모든 차단과 토큰 | 앎. [`authorizationStatus`](https://developer.apple.com/documentation/familycontrols/authorizationcenter/authorizationstatus){: hreflang="en"} (영문)로 확인 |
| 스크린 타임 자체를 끄기 | 약 20초 | 제한과 사용 기록 | 앎 |
| 기기를 지우고 복원하기 | 30분 이상 | 전부 | 모름 |
| 다른 사람이 스크린 타임 비밀번호를 가진 경우 | 혼자서는 못 풂 | 스스로 정할 자유. 작지 않지만 감수할 만할 때도 있음 | 해당 없음 |

`denyAppRemoval`을 켜면 차단 앱이 기기 전체에서 앱 삭제를 막습니다. 가장 쉽게 푸는 길 하나가 닫히는 셈입니다. 또 차단 앱은 자기 권한이 해제된 것을 알 수 있어서 언제 풀었는지도 압니다. 그 기록은 사용자에게 보여 주는 데까지만 써야 합니다.

그러니 ‘절대 못 푼다’는 문구로 앱을 고를 이유는 없습니다. 비교할 것은 앱을 열고 싶은 순간부터 실제로 열리기까지 몇 초가 걸리는지, 그 몇 초가 도움이 되는지입니다.

## 차단 앱을 고를 때 비교할 것

권한 해제에는 언제나 15초쯤이면 되니, 얼마나 단단히 막는지보다 풀 때 무엇을 치르는지를 비교하는 편이 낫습니다. 앱 안에서 스스로 정한 조건은 막상 앱을 열고 싶을 때 스스로 깎게 됩니다. [잠금을 푸는 비용은 앱 밖에 있어야 한다는 글](/journal/unlock-cost-outside-the-app/){: hreflang="en"} (영문)에서 다룬 문제입니다.

어차피 치를 비용이라면 나중에 도움이 되는 쪽이 좋습니다. 기다리기는 아끼려던 주의력만 쓰고 남는 것이 없습니다. 몸을 움직이면 그만큼은 하루 활동량으로 남습니다. 걸음 수 목표의 근거는 [하루 걷기 권장량](/ko/journal/how-many-steps-a-day-to-aim-for/)에, 앱 없이 화면을 줄이는 방법은 [디지털 디톡스](/ko/journal/digital-detox/)에 있습니다.

걷기가 누구에게나 맞는 조건은 아니며, 문제에 따라 더 잘 맞는 앱이 있습니다.

- **[one sec](/ko/alternatives/one-sec/):** 앱이 열리기 전에 심호흡이나 잠깐 멈춤, 질문을 넣습니다. 생각하기도 전에 손이 먼저 나간다면 잠금보다 이쪽이 맞습니다. 조건을 채워 이미 풀린 잠금은 이런 습관을 막지 못하기 때문입니다. Lagerland Apps의 앱과 달리 Android에서도 쓸 수 있습니다.
- **[Brick](/alternatives/brick/){: hreflang="en"} (영문):** NFC 태그라는 물건으로 잠그고 풉니다(약 59달러, 한 번 결제). 태그를 집에 두고 나오면 밖에서는 태그를 찍어 풀 수 없습니다. 대신 물건을 사고, 챙기고, 잃어버릴 걱정을 해야 합니다. [Unpluq](/alternatives/unpluq/){: hreflang="en"} (영문)도 같은 원리이고 구독이 붙습니다.
- **[ScreenZen](/ko/alternatives/screenzen/):** 무료로 쓸 수 있고, 열 때마다 기다리는 시간이 길어집니다. 유료 요금제가 있는 EarnLock보다 분명히 나은 점입니다.
- **[Opal](/ko/alternatives/opal/)과 [Jomo](/ko/alternatives/jomo/):** EarnLock보다 완성도가 높고, Jomo는 iPhone, iPad, Mac을 모두 지원합니다.

## 걸으면 풀리는 EarnLock

Lagerland Apps가 만든 [EarnLock 앱](/ko/apps/earnlock/)도 같은 세 가지 프레임워크를 쓰고, 푸는 조건만 걷기로 바꿨습니다. 고른 앱은 Apple 건강 앱으로 잰 하루 목표를 채울 때까지 잠겨 있습니다. 절반을 채우면 일부가 하루 한 번 약 1시간, 다 채우면 모두 자정까지 열립니다. 함께 잠근 웹사이트는 목표를 다 채워야 열립니다. 차단 화면에는 ‘잠금 해제까지 2,026 걸음’처럼 남은 양이 나옵니다. 걸음 수로 앱 하나를 잠그는 기능은 무료이고, 운동 시간과 활동 칼로리 목표, Apple Watch 앱이 있는 Premium은 {P_MONTHLY@earnlock}/월, {P_YEARLY@earnlock}/년 또는 {P_LIFETIME@earnlock} 1회 결제입니다.

한계도 다른 차단 앱과 같습니다. 알림은 막지 못하고, iPad와 Mac 버전은 없고, 설정에서 권한을 해제하면 모든 차단이 풀립니다. 정말 급할 때는 하루 한 번 수학 문제를 풀어 열 수 있습니다. 데이터 처리 원칙은 [투명성 보고서](/ko/transparency/)에 있습니다.

## 출처

2026년 12월 30일 확인했습니다.

- [Apple: iPhone에서 본인의 스크린 타임 설정하기](https://support.apple.com/ko-kr/guide/iphone/iphbfa595995/ios)
- [Apple: 스크린 타임 시간 지정 및 허용 시간 설정하기(iOS 27)](https://support.apple.com/ko-kr/guide/iphone/iphb0c7313c9/ios)
- [Apple: 다운타임과 앱 시간 제한(iOS 26)](https://support.apple.com/ko-kr/guide/iphone/iphb0c7313c9/26/ios/26)
- [Apple: 스크린 타임으로 콘텐츠 차단하기(iOS 26)](https://support.apple.com/ko-kr/guide/iphone/iph3ff83f3b1/26/ios/26)
- [Apple: App Store 심사 지침](https://developer.apple.com/kr/app-store/review/guidelines/)
- [Brick App Store 페이지](https://apps.apple.com/kr/app/id6448794069){: hreflang="en"} (영문)
