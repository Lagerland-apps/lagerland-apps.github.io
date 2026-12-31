---
lang: ko
layout: journal
slug: apple-watch-hrv-without-a-baseline
ref: /journal/apple-watch-hrv-without-a-baseline/
permalink: /ko/journal/apple-watch-hrv-without-a-baseline/
translated_from: 2026-11-08
last_updated: 2026-12-30
date: 2026-12-30
title: "HRV 수치 해석: 정상 수치보다 내 평소 값을 봐야 하는 이유"
seo:
  title: "HRV 수치 해석: 정상 수치와 낮을 때 의미"
  description: "건강한 성인의 HRV(SDNN)는 약 5분 측정에서 평균 50ms, 연구별로 32~93ms입니다. 애플워치 HRV 수치는 평균표보다 내 평소 값과 비교해 읽습니다."
  keywords:
    - "hrv 수치"
    - "hrv 수치 해석"
    - "hrv 정상 수치"
    - "hrv 수치 낮으면"
    - "hrv 수치 의미"
    - "hrv 뜻"
    - "hrv 평균"
lede: "같은 42ms라도 어떤 사람에게는 잘 회복했다는 신호이고, 다른 사람에게는 눈여겨볼 만한 하락입니다. 어느 쪽인지는 평균표가 아닌 내 평소 값이 알려 줍니다."
quick_answer: "HRV 수치(SDNN)는 건강한 성인의 약 5분 측정을 모은 연구에서 평균 50ms였고, 연구별 평균은 32~93ms였습니다. 개인차가 커서 애플워치 HRV는 평균표보다 최근 60일 정도의 내 평소 값과 비교해야 의미를 알 수 있습니다."
excerpt: "HRV는 개인차가 커서 평균표만으로는 의미를 알기 어렵습니다. Apple Watch 수치를 최근 60일 정도의 내 평소 값과 비교해 읽습니다."
faq:
  - q: "HRV 42ms는 좋은 수치인가요, 나쁜 수치인가요?"
    a: "누구의 42ms인지에 따라 다릅니다. 최근 60일 평소 값이 38ms인 사람이라면 평소보다 높으니 잘 회복했다는 신호입니다. 평소 값이 80ms인 사람이라면 절반 수준이어서 심한 스트레스, 질병, 쌓인 운동 부하를 의심해 볼 만합니다."
  - q: "애플워치 HRV가 가슴 스트랩 측정값과 다른 이유는 무엇인가요?"
    a: "측정 방법과 조건이 다르기 때문입니다. Apple Watch는 낮이나 밤에 가만히 있을 때 손목의 광학 센서로 그때그때 재고, 가슴 스트랩은 심장의 전기 신호를 계속 기록합니다. 39명을 14일간 비교한 연구에서 Apple Watch 값은 가슴 스트랩보다 평균 8.31ms 낮았습니다. 시계의 값은 내 흐름을 보는 데 쓰고, 가슴 스트랩으로 만든 표와는 비교하지 않습니다."
  - q: "HRV는 같은 사람도 날마다 얼마나 달라지나요?"
    a: "꽤 크게 달라집니다. 건강한 39명을 같은 조건에서 이틀 연속 측정한 연구에서는 우연한 변동만으로도 SDNN이 전날의 0.5배에서 1.9배까지 나왔습니다. 그래서 하루치 값보다 7일 이동 평균을 60일 평소 값과 비교합니다."
  - q: "겨울에 HRV가 떨어지는 이유는 무엇인가요?"
    a: "추위, 짧은 낮, 줄어든 유산소 운동, 달라진 수면이 자율신경의 균형을 교감신경 쪽으로 기울이기 때문으로 봅니다. 겨울에 낮아지는 것은 흔한 일이고 그 자체로 병은 아닙니다. 변화가 뚜렷하지 않은 사람도 있습니다."
  - q: "Apple Watch는 RMSSD, SDNN, lnRMSSD 중 무엇을 기록하나요?"
    a: "Apple Watch의 HRV는 건강 앱에 SDNN(심장박동 간격의 표준편차, ms)으로 저장됩니다. iOS 27과 watchOS 27부터는 HealthKit에 RMSSD 항목도 추가됐습니다. 스포츠 과학에서 많이 쓰는 RMSSD와 그 자연로그인 lnRMSSD는 SDNN과 계산 방식이 달라 서로 환산할 수 없습니다. Observa 앱은 건강 앱의 SDNN을 내 평소 값과 비교합니다."
mentioned_apps:
  - observa
read_time: "읽는 시간 4분"
---

HRV(심박변이도) 수치에는 누구에게나 맞는 정상값이 없습니다. 건강한 성인을 약 5분 동안 측정한 27개 연구를 모으면 [SDNN 평균은 50ms(표준편차 16), 연구별 평균은 32~93ms](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2017.00258/full){: hreflang="en"} (영문)입니다. 개인차가 이만큼 크기 때문에, 몸 상태를 읽으려면 최근 60일 정도의 내 평소 값에서 얼마나 벗어났는지를 봅니다.

건강 앱에서 ‘심박 변이’를 열면 25인 날도 있고 45나 80인 날도 있습니다. “50ms는 넘어야 한다”, “30 아래면 걱정이다”라는 말은 누구에게나 정상 체온이 37°C라고 하는 것과 비슷합니다. 측정값은 맞아도 비교 대상을 잘못 잡은 셈입니다.

## HRV 뜻: 심장박동 간격의 변화

HRV는 한 박동과 다음 박동 사이의 시간이 얼마나 들쭉날쭉한지를 나타냅니다. Apple Watch가 기록하는 값은 SDNN, 곧 [정상 심장박동 간격(NN 간격)의 표준편차](https://developer.apple.com/documentation/healthkit/hkquantitytypeidentifier/heartratevariabilitysdnn){: hreflang="en"} (영문)이고 단위는 ms(밀리초)입니다. 일반적으로 높을수록 부교감신경(휴식과 소화)의 활동이 크고, 낮을수록 교감신경(긴장과 활동)의 활동이 큰 것으로 해석합니다. 꾸준히 높게 유지되는 HRV는 좋은 심폐 체력과 회복, 부교감신경 우위와 관련이 있습니다.

Apple Watch Series 12와 Apple Watch Ultra 4에서는 [‘심박수’ 앱의 ‘회복 심박 변이’](https://support.apple.com/ko-kr/120277)를 추가로 볼 수 있습니다. 회복 HRV와 전체 HRV는 [별개의 지표](https://www.apple.com/newsroom/2026/09/apple-advances-health-and-fitness-capabilities-using-apple-intelligence/){: hreflang="en"} (영문)입니다. Apple의 설명으로는 회복 HRV가 그날의 스트레스와 회복을, 전체 HRV가 심혈관 건강을 포함한 전반적인 건강을 보는 데 알맞습니다. 섞지 말고 같은 지표끼리 비교합니다.

## HRV 정상 수치와 나이별 평균

나이가 들면 HRV는 대체로 낮아집니다. 독일의 건강한 25~74세 1,906명을 누운 자세에서 5분 동안 측정한 [연구](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118308){: hreflang="en"} (영문)의 SDNN은 다음과 같습니다(평균±표준편차).

| 나이 | 여성(ms) | 남성(ms) |
|---|---|---|
| 25~34세 | 48.7±19.0 | 50.0±20.9 |
| 35~44세 | 45.4±20.5 | 44.6±16.8 |
| 45~54세 | 36.9±13.8 | 36.8±14.6 |
| 55~64세 | 30.6±12.4 | 32.8±14.7 |
| 65~74세 | 27.8±11.8 | 29.6±13.2 |

표준편차가 평균의 40% 안팎이어서 같은 나이대에서도 값이 넓게 퍼집니다. Apple Watch는 손목에서 재는 데다 자세와 시각도 일정하지 않아, 이 표와 그대로 견주기는 어렵습니다.

## 사람마다 값이 크게 다른 이유

- **나이**: HRV는 [나이가 들면서 낮아지는](https://pubmed.ncbi.nlm.nih.gov/9502641/){: hreflang="en"} (영문) 경향이 있습니다. 35ms인 45세와 70ms인 25세가 둘 다 자기 나이에 맞게 건강한 경우도 있습니다.
- **성별**: 여성의 평균은 [남성보다 조금 낮지만](https://pubmed.ncbi.nlm.nih.gov/26964804/){: hreflang="en"} (영문), 같은 성별 안의 차이가 훨씬 큽니다.
- **체력**: 지구력 운동을 꾸준히 하는 사람은 안정 시 HRV가 높은 편입니다. 소규모 [연구](https://pubmed.ncbi.nlm.nih.gov/15962191/){: hreflang="en"} (영문)에서 안정 시 SDNN 중앙값은 운동을 하지 않는 젊은 남성 11명이 59.1ms, 사이클 선수 10명이 89.9ms였습니다.
- **자세와 시각**: 누워 있을 때 가장 높고 앉았을 때, 서 있을 때 순으로 낮아집니다. 하루 중에는 밤에 높고 활동하는 시간에는 낮습니다.
- **측정 방법**: 건강한 39명을 14일간 비교한 [연구](https://pubmed.ncbi.nlm.nih.gov/39409260/){: hreflang="en"} (영문)에서 Apple Watch Series 9와 Ultra 2의 값은 가슴 스트랩보다 평균 8.31ms 낮았고, 평균 오차율은 약 29%였습니다.

그래서 내 42ms를 친구의 65ms와 비교해도 알 수 있는 것이 없습니다.

## 내 평소 값(60일 기준선)과 비교하기

믿고 해석할 만한 비교는 두 가지입니다.

- 오늘의 HRV(SDNN)가 내 7일 이동 평균보다 몇 % 높거나 낮은지
- 이번 주 평균이 내 60일 이동 평균보다 몇 % 높거나 낮은지

둘 다 나 자신과의 비교여서 앞에서 든 요인이 대부분 상쇄됩니다. 60일 사이에 나이와 성별은 그대로이고, 체력도 크게 바뀌지 않으며, 차고 있는 시계도 같습니다. 그래서 남는 차이는 최근 내 몸에 생긴 변화로 볼 수 있습니다.

60일로 잡는 이유는 세 가지입니다. 생리 주기가 두 번쯤 들어가 주기에 따른 변동이 평균에 묻힙니다. 보통의 훈련 주기(메조사이클)도 두 번쯤 들어가 단기간의 적응에 덜 휘둘립니다. 표준편차를 계산할 만큼 주 단위 기록도 쌓이는데, 기간이 더 짧으면 표준편차부터 믿기 어렵습니다.

비교할 때는 ms보다 %를 씁니다. HRV는 대략 로그정규 분포를 따르므로, 똑같이 5ms가 변해도 평소 값이 낮은 사람에게는 더 큰 변화입니다.

## HRV 수치가 낮은 날은 어떻게 보나요?

아침 값이 7일 평균보다 30% 낮다면 늦은 식사, 음주, 부족한 잠, 스트레스가 많았던 저녁, 막 시작된 병, 전날의 고강도 운동이 흔한 이유입니다. 별다른 이유 없이 오르내리는 날도 있습니다. [이틀 연속 같은 조건에서 측정한 연구](https://pubmed.ncbi.nlm.nih.gov/17381425/){: hreflang="en"} (영문)에서는 우연한 변동만으로도 둘째 날 SDNN이 첫날의 0.5배에서 1.9배까지 벌어졌습니다. 하루치 값 하나로 쉴지, 강하게 운동할지를 정할 수는 없습니다.

중요한 것은 낮은 값이 이어지는지입니다. 다음을 기준으로 봅니다.

- 평소 값보다 1표준편차 넘게 낮은 날이 3일 이어지면 의미 있는 변화로 봅니다.
- 술이나 고강도 운동처럼 짚이는 일이 있고 하루만 25% 떨어졌다면, 그 일의 영향이지 건강 상태를 보여 주는 값은 아닙니다.
- 짚이는 이유 없이 25% 떨어진 값이 72시간이 지나도 돌아오지 않으면, 앱으로 판단하지 말고 의사와 상의합니다.

술을 마신 날과 안 마신 날처럼 조건을 나눠 직접 비교해 본다면, 60일 안에 같은 조건의 기록이 10번 이상 쌓이고 두 조건의 차이가 1표준편차 이상일 때만 의미를 두는 정도가 적당합니다. 그보다 적은 기록으로 내린 결론은 짐작에 가깝습니다.

## 겨울에 HRV가 낮아지는 이유

겨울에는 추위, 짧은 낮, 줄어든 유산소 운동, 늘어난 실내 생활, 달라진 수면 때문에 평소 값이 내려갈 수 있습니다. 어느 것도 병은 아니고, 내려가는 정도는 사람마다 다릅니다. 26명을 여름과 겨울에 측정한 [러시아 북부 연구](https://pubmed.ncbi.nlm.nih.gov/27518888/){: hreflang="en"} (영문)에서는 바깥 환경에 더 많이 노출되는 구조대원 13명은 겨울에 부교감신경 지표가 낮아졌고, 연구직 13명은 유의한 변화가 없었습니다. 겨울에 값이 내려갔다고 몸에 이상이 생겼다고 단정하기보다, 낮아진 값을 겨울의 기준선으로 삼아 비교합니다.

## 내 수치를 낮추는 요인 찾기

늦은 시간의 운동, 술, 긴 화면 사용 뒤에 번번이 값이 떨어진다면 그 습관부터 바꿔 볼 수 있습니다. 값이 떨어진 것 자체보다 원인을 모르는 것이 문제입니다. 계절 말고도 감염병 유행, 질병, 생활 스트레스, 아기가 태어나는 일로 평소 값이 달라집니다. 기준선도 생활에 따라 움직인다고 보고 최근 60일로 계속 새로 잡습니다.

## Observa 앱에서 확인하기

Lagerland Apps가 만든 [Observa 앱](/ko/apps/observa/)은 건강 앱의 HRV(SDNN)를 내 기준선과 비교해 보여 줍니다. 추세는 7일까지 무료이고 30일, 90일, 365일은 프리미엄입니다. HRV는 매일의 ‘준비도’에 25% 반영되며, 점수가 달라진 이유는 ‘이 점수의 이유’에서 볼 수 있습니다. 분석은 기기 안에서 합니다. 질환을 감지하거나 진단하지는 않습니다.

심박수 자체가 궁금하다면 [안정 시 심박수 평균](/ko/journal/resting-heart-rate-by-age/)과 [수면 심박수](/ko/journal/heart-rate-while-sleeping/) 글에 표가 있습니다.

의료 조언이 아닙니다.

## 출처

2026년 12월 30일 확인했습니다.

- Apple Developer, [heartRateVariabilitySDNN](https://developer.apple.com/documentation/healthkit/hkquantitytypeidentifier/heartratevariabilitysdnn){: hreflang="en"} (영문), [heartRateVariabilityRMSSD](https://developer.apple.com/documentation/healthkit/hkquantitytypeidentifier/heartratevariabilityrmssd){: hreflang="en"} (영문)
- Apple 지원, [Apple Watch로 심박수 모니터링하기](https://support.apple.com/ko-kr/120277)
- Apple Newsroom, [2026년 9월 건강 기능 발표](https://www.apple.com/newsroom/2026/09/apple-advances-health-and-fitness-capabilities-using-apple-intelligence/){: hreflang="en"} (영문)
- Shaffer·Ginsberg, [HRV 지표와 기준값, Frontiers in Public Health, 2017](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2017.00258/full){: hreflang="en"} (영문)
- Voss 외, [성별과 나이가 단시간 HRV에 미치는 영향, PLOS ONE, 2015](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118308){: hreflang="en"} (영문)
- Umetani 외, [9개 연령대의 HRV, J Am Coll Cardiol, 1998](https://pubmed.ncbi.nlm.nih.gov/9502641/){: hreflang="en"} (영문)
- Koenig·Thayer, [HRV의 성별 차이 메타분석, 2016](https://pubmed.ncbi.nlm.nih.gov/26964804/){: hreflang="en"} (영문)
- Martinelli 외, [운동선수와 비운동선수의 HRV, 2005](https://pubmed.ncbi.nlm.nih.gov/15962191/){: hreflang="en"} (영문)
- O'Grady 외, [Apple Watch HRV와 안정 시 심박수의 타당성, Sensors, 2024](https://pubmed.ncbi.nlm.nih.gov/39409260/){: hreflang="en"} (영문)
- Pinna 외, [HRV 지표의 신뢰도, Clin Sci, 2007](https://pubmed.ncbi.nlm.nih.gov/17381425/){: hreflang="en"} (영문)
- Markov 외, [겨울과 여름의 HRV, 2016](https://pubmed.ncbi.nlm.nih.gov/27518888/){: hreflang="en"} (영문)
