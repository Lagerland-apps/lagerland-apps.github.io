# Privacy and terms brief: Korean, writers and reviewers

Legal texts. Read `_i18n/ko-writer-brief.md` and `_i18n/ko.md` first. English source `apps/<slug>/privacy/index.html` (Clippet also `apps/clippet/terms/index.html`), structure from the
`es-mx/` twin only. Output `ko/apps/<slug>/privacy/index.html`.

- Sentence by sentence, exact meaning: every obligation, permission, qualifier ("may", "only", "not", "if", "optional", "on your device", "knowingly"), list item and section, in the same
  order and scope. Nothing added, softened or strengthened. Precision beats style, but every sentence is correct, plain Korean: split long English sentences where the logic stays intact.
- **합니다체** throughout. Drop "you"; where the grammar needs a subject: 사용자. "We" = Lagerland Apps. No legal reference (개인정보 보호법, GDPR) the English lacks. No dashes.
- The app: "<App> 앱은 …" at first mention in a paragraph, then drop it.
- `last_updated` and `translated_from` = the ENGLISH policy's `last_updated`. Never `app_name`, `contact_email`, `back_url`. `title: "개인정보 처리방침"`. Goful keeps `sitemap: false`, `noindex: true`.
- `seo.title`: “<App> 개인정보 처리방침” (30 or fewer; add nothing). Description 50 to 100 characters, 5 to 7 keywords.
- Run `python3 <scratch>/tools/lint.py <files>` before handing back. No build, map, stamp or git, no other agents.

## Terms (one per concept, on every page)

| English | Korean |
|---|---|
| privacy policy / this policy explains | 개인정보 처리방침 / 이 방침은 …을 설명합니다 |
| what it processes and the choices you have | 처리하는 정보와 사용자가 선택할 수 있는 사항 |
| personal information, personal data | 개인정보 |
| process (an app or Apple, information) | 처리하다; "Apple may process limited data" = Apple이 제한된 데이터를 처리할 수 있습니다 |
| collect, store, keep, share, transmit, upload, delete | 수집, 저장, 보관, 공유, 전송, 업로드, 삭제 |
| sell / use for advertising | 판매 / 광고에 사용 |
| on your device / on the device only | 기기에 / 기기에만 |
| third party / third-party SDK | 제3자 / 제3자 SDK |
| analytics / advertising / tracking / attribution / crash reporting | 분석 / 광고 / 추적 / 기여도 측정(어트리뷰션) / 충돌 보고 |
| privacy manifest / tracking domains / Required Reason API | 개인정보 매니페스트(Privacy Manifest) / 추적 도메인 / Required Reason API |
| private iCloud database / iCloud Backup / iCloud Drive | 비공개 iCloud 데이터베이스 / iCloud 백업 / iCloud Drive |
| Apple acts as the storage provider | Apple이 저장소 제공자 역할을 합니다 |
| does not operate its own servers | 자체 서버를 운영하지 않습니다 |
| Keychain / iCloud Keychain | 키체인 / iCloud 키체인 |
| network request / networking code | 네트워크 요청 / 네트워크 통신 코드 |
| under its own / Apple's own privacy policy (subject Apple) | Apple의 개인정보 처리방침에 따라 |
| purchase handled entirely by Apple | 구입은 모두 Apple이 처리합니다 |
| payment details / Apple Account / purchase history | 결제 정보 / Apple 계정 / 구입 내역 |
| Ask to Buy / Family Sharing / Screen Time | 구입 요청 / 가족 공유 / 스크린 타임 |
| permission the app asks for | 접근 권한 |
| health data (generic) / Apple Health | 건강 데이터 / Apple 건강 앱 |
| from time to time | 필요에 따라 |
| Any changes will be reflected on this page | 변경 사항은 이 페이지에 반영합니다 |
| the effective date / "Last updated" date will be updated accordingly | 그에 맞춰 시행일 / ‘최종 업데이트’ 날짜도 바꿉니다 |
| published on this page before the version it describes is released | 해당 버전이 출시되기 전에 이 페이지에 게시합니다 |
| not directed at children under 13 | 만 13세 미만 아동을 대상으로 하지 않습니다 |
| intended for general audiences and is not specifically directed at … | 일반 사용자를 위한 앱이며, 만 13세 미만 아동을 특별히 대상으로 하지 않습니다 |
| we do not knowingly collect personal information from children | 아동의 개인정보를 알면서 수집하지 않습니다 |
| your data protection authority / lodge a complaint | 거주 지역의 개인정보 보호 감독기관 / 민원을 제기하다 |
| if you write to us, we use your email only to answer you | 이메일을 보내시면, 이메일 주소는 답변하는 데에만 사용합니다 |
| access, correction, deletion, a copy, restrict, withdraw consent | 열람, 정정, 삭제, 사본 제공, 처리 제한, 동의 철회 |

Refund clause, same words everywhere:
- intro: “<App> 구입에 대해 Apple에 환불을 요청하면, Apple이 판단을 위해 Lagerland Apps에 정보를 요청할 수 있습니다. 구입하면, Lagerland Apps가 그 구입에 관한 다음 정보로 답할 수 있다는 데 동의하는 것입니다.”
- items: “구입한 항목이 제공되어 앱에서 사용할 수 있었는지” / “구입하기 전에 앱의 무료 버전을 사용할 수 있었는지” / “Lagerland Apps가 환불 승인과 거절 중 무엇을 원하는지”
- closing: “…은 보내지 않습니다. <App> 앱이 그 데이터를 사용자의 기기에 보관하며, Lagerland Apps는 가지고 있지 않기 때문입니다. 모든 환불은 Apple이 최종적으로 결정합니다.” (list exactly what the English lists)

Reviewers compare each page with the English sentence by sentence and fix every drift; reply in under 200 words: meaning fixes (before, after), terms standardized, terms a Korean
lawyer should see, English-side issues.

## Recurring sentences settled from the drafts (binding on every policy; X = app name)

| English | Korean |
|---|---|
| This policy explains what information X processes, how it is used, and the choices you have. | 이 방침은 X 앱이 처리하는 정보, 정보의 사용 방식, 사용자가 선택할 수 있는 사항을 설명합니다. |
| Privacy is a core part of the app's design. / a core principle of the app | 개인정보 보호는 앱 설계의 핵심입니다. / 앱의 핵심 원칙입니다. |
| X does not use third-party analytics, advertising, or tracking services. | X 앱은 제3자의 분석, 광고, 추적 서비스를 사용하지 않습니다. |
| Apple may process limited data as part of services you choose to use, such as A, B | A, B 등 사용자가 사용하기로 선택한 서비스의 일부로 Apple이 제한된 데이터를 처리할 수 있습니다. |
| X processes the information you choose to enter into the app | X 앱은 사용자가 앱에 입력하기로 선택한 정보를 처리합니다. |
| (By default,) all data is stored locally on your device. | (기본적으로) 모든 데이터는 기기에 저장됩니다. |
| If you connect Apple Health, X may read health-related data such as … | Apple 건강 앱을 연결하면, X 앱은 HealthKit으로 … 등 건강 관련 데이터를 읽을 수 있습니다. |
| used only to … inside the app | 앱 안에서 …에만 사용됩니다 |
| X does not sell, share, or use health data for advertising (purposes). | X 앱은 건강 데이터를 광고 목적으로 판매하거나 공유하거나 사용하지 않습니다. (one reading, the literal one, on every page) |
| health data is never transmitted to third-party marketing services | 건강 데이터는 제3자 마케팅 서비스로 절대 전송되지 않습니다. |
| X is not directed at children under 13, and we do not knowingly collect personal information from children. | X 앱은 만 13세 미만 아동을 대상으로 하지 않으며, Lagerland Apps는 아동의 개인정보를 알면서 수집하지 않습니다. |
| We may update this privacy policy from time to time. Any changes will be reflected on this page, and the "Last updated" date will be updated accordingly. | 이 개인정보 처리방침은 필요에 따라 업데이트할 수 있습니다. 변경 사항은 이 페이지에 반영하며, 그에 맞춰 ‘최종 업데이트’ 날짜도 바꿉니다. |
| … on your device (and in your own iCloud, if you use iCloud sync) | 사용자의 기기에 (iCloud 동기화를 사용하는 경우 사용자 본인의 iCloud에도) |
| iCloud sync is optional and set separately on each device. | iCloud 동기화는 선택 사항이며 기기마다 따로 설정합니다. |
| Like any internet request, these reach the services with your device's IP address. | 모든 인터넷 요청과 마찬가지로, 이 요청은 기기의 IP 주소와 함께 해당 서비스에 전달됩니다. |
| Support emails are kept only as long as needed to help you. We answer within one month. | 문의 이메일은 사용자를 돕는 데 필요한 기간 동안만 보관합니다. 한 달 안에 답변합니다. |
| end-to-end encrypted / Advanced Data Protection / private key | 종단간 암호화 / 고급 데이터 보호 / 개인 키 |
| a one-person developer (AppMeta Pulse) | 개발사: the owner's rule of 2026-12-27 bans one-person wording; the English page still has it (ISSUES) |
| This policy explains what X processes, where it is kept, and the choices you have | 이 방침은 X 앱이 처리하는 정보, 그 정보가 보관되는 곳, 사용자가 선택할 수 있는 사항을 설명합니다. |
| We don't send your A, B, or any other personal data (refund closing) | 사용자의 A, B나 그 밖의 개인정보는 보내지 않습니다. |
| Apple may process limited data as part of these services according to your device and account settings | 기기 및 계정 설정에 따라 이러한 서비스의 일부로 Apple이 제한된 데이터를 처리할 수 있습니다. |
| securely stored in your personal iCloud account and synced across your devices using Apple's infrastructure | 사용자의 개인 iCloud 계정에 안전하게 저장되고, Apple의 인프라를 사용해 사용자의 여러 기기 간에 동기화됩니다. |
| never sees your payment details or your Apple Account, and receives only Apple's confirmation of the purchase | 결제 정보나 Apple 계정을 절대 볼 수 없으며, Apple의 구입 확인만 받습니다. |
| Apple handles the payment under its own privacy policy | 결제는 Apple이 Apple의 개인정보 처리방침에 따라 처리합니다. |
| the privacy manifest declares no tracking, no tracking domains and no collected data | 개인정보 매니페스트(Privacy Manifest)에는 추적, 추적 도메인, 수집하는 데이터가 없다고 선언되어 있습니다. |
| asks for no permissions (at all) | X 앱은 접근 권한을 (전혀) 요청하지 않습니다. |
| no account to create, no email address to hand over, no sign-in of any kind | 만들 계정도, 알려 줄 이메일 주소도 없으며, 어떤 형태의 로그인도 없습니다. |
| that website's own privacy practices apply | 해당 웹사이트의 개인정보 처리 관행이 적용됩니다. |
| Because it collects no personal information from anyone, it collects none from children | 누구의 개인정보도 수집하지 않으므로 아동의 개인정보도 수집하지 않습니다. |
| Parents can manage purchases with Ask to Buy, Family Sharing and Screen Time | 부모는 구입 요청, 가족 공유, 스크린 타임으로 구입을 관리할 수 있습니다. |
| This policy will always describe the version of X currently on the App Store | 이 방침은 항상 현재 App Store에 있는 X 버전을 설명합니다. |
| Any change will be published on this page before the version it describes is released, and the date above will change with it | 모든 변경 사항은 해당 버전이 출시되기 전에 이 페이지에 게시하며, 위의 날짜도 함께 바꿉니다. |
| If you back up your device to iCloud or a computer, your data may be included in that backup under your Apple settings | 기기를 iCloud나 컴퓨터에 백업하는 경우, Apple 설정에 따라 X 앱의 데이터가 그 백업에 포함될 수 있습니다. |
| Lagerland Apps does not hold any of your personal data | Lagerland Apps는 사용자의 개인정보를 전혀 보유하지 않습니다. |
| You can ask us to delete that correspondence, and you have the right to complain to your data protection authority | 주고받은 이메일의 삭제를 요청할 수 있으며, 거주 지역의 개인정보 보호 감독기관에 민원을 제기할 권리가 있습니다. |
