---
lang: ko
layout: journal
slug: garbled-korean-file-names
permalink: /ko/journal/garbled-korean-file-names/
local_only: true
last_updated: 2026-12-30
date: 2026-12-30
title: "맥 자소분리 해결: 윈도우에서 깨지는 한글 파일명"
seo:
  title: "맥 자소분리 해결법: 한글 파일명 깨짐"
  description: "맥 자소분리는 한글 파일명이 자모가 풀린 NFD로 저장돼 생깁니다. 무료 앱 반디네이머나 터미널 명령으로 NFC로 바꿔 보내고, 윈도우에서도 고칠 수 있습니다."
  keywords:
    - 맥 자소분리
    - 맥 한글 자소분리 해결법
    - 맥 자소분리 프로그램
    - 맥 윈도우 한글 자소분리
    - 한글 파일명 깨짐
    - 압축파일 한글 깨짐
    - 자소분리 해결
lede: "맥에서 멀쩡하던 ‘회의록.txt’가 윈도우에서는 ‘ㅎㅚㅇㅢㄹㅗㄱ.txt’처럼 풀려 보일 때가 있습니다. 보내는 쪽에서 막을 수도 있고, 받은 쪽에서 고칠 수도 있습니다."
quick_answer: "맥 자소분리는 맥이 한글 파일명을 자모가 풀린 NFD로, 윈도우는 합쳐진 NFC로 쓰기 때문에 생깁니다. 보내기 전에 무료 앱 반디네이머나 터미널 명령으로 이름을 NFC로 바꾸고, 압축해서 보낼 때는 맥용 반디집을 씁니다. 이미 받은 파일은 윈도우용 반디네이머로 고치거나 이름을 새로 입력합니다."
excerpt: "Mac에서 보낸 한글 파일명이 Windows에서 자모로 풀려 보이는 이유와 보내는 쪽, 받는 쪽의 해결법을 설명합니다."
faq:
  - q: "맥에서 보낸 파일 이름이 ㅎㅏㄴㄱㅡㄹ처럼 보이는 이유는 무엇인가요?"
    a: "맥과 윈도우가 한글을 저장하는 형식이 다르기 때문입니다. 반디소프트 도움말에 따르면 macOS는 기본적으로 자모를 풀어 쓰는 NFD를, Windows는 글자를 합쳐 쓰는 NFC를 씁니다. 풀어 쓴 이름이 그대로 넘어가면 자모가 따로 보입니다."
  - q: "맥 자소분리를 해결하는 무료 프로그램이 있나요?"
    a: "네. 반디소프트의 반디네이머가 무료입니다. Mac용은 App Store에서, Windows용은 반디소프트 누리집에서 받습니다. 앱을 설치하지 않고 터미널 명령 한 줄로 바꾸는 방법도 있습니다."
  - q: "맥에서 만든 압축파일이 윈도우에서 한글이 깨지면 어떻게 하나요?"
    a: "이름이 자모로 풀려 보이면 NFD 문제이고, ‘蹂닿퀬’처럼 뜻 없는 글자가 나오면 인코딩을 잘못 읽은 것입니다. 앞의 경우는 이름을 NFC로 바꿔 다시 보내고, 뒤의 경우는 맥용 반디집으로 다시 압축하거나 파일명을 영문으로 바꿔 압축합니다."
  - q: "윈도우에서 받은 압축파일이 맥에서 깨지면 어떻게 하나요?"
    a: "파일명의 인코딩을 알아내 주는 압축 앱으로 다시 풉니다. 무료 앱 The Unarchiver와 유료 앱 반디집이 이 기능을 갖추고 있습니다. 반디집은 한국어 코드 페이지 949를 직접 지정할 수도 있습니다."
  - q: "Finder에서 파일 이름을 다시 쓰면 자소분리가 해결되나요?"
    a: "아니요. 반디소프트에 따르면 Finder에서 이름을 바꾸면 다시 NFD로 돌아갑니다. NFC로 바꾼 파일을 다른 폴더로 복사해 붙여 넣을 때도 마찬가지이므로, 변환은 보내기 직전에 합니다."
mentioned_apps:
  - mediakit
read_time: "읽는 시간 2분"
---

맥 자소분리는 한글 파일명이 자모가 풀린 형식(NFD)으로 저장된 채 Windows로 넘어가서 생깁니다. 보내기 전에 이름을 글자가 합쳐진 형식(NFC)으로 바꾸면 막을 수 있고, 이미 받은 파일도 Windows에서 고칠 수 있습니다.

| 상황 | 방법 |
|---|---|
| Mac에서 파일을 보내기 전 | 반디네이머(무료)나 터미널 명령으로 NFC로 바꾸기 |
| 압축해서 보낼 때 | 맥용 반디집(유료)으로 압축하기 |
| 이미 Windows에서 받은 파일 | Windows용 반디네이머(무료)로 바꾸거나 이름 새로 입력하기 |
| 앱을 설치하기 어려울 때 | 파일명을 영문과 숫자로 바꿔 보내기 |

## 맥에서 보낸 파일이 ㅎㅏㄴㄱㅡㄹ로 보이는 이유

[유니코드 정규화 표준](https://www.unicode.org/reports/tr15/){: hreflang="en"} (영문)에는 같은 글자를 합쳐 적는 NFC와 풀어 적는 NFD가 있습니다. 화면에는 똑같이 보여도 저장된 값이 다릅니다.

| 형식 | 저장 방식 | ‘한글’의 저장 값 |
|---|---|---|
| NFC | 음절을 한 글자로 | 2개(한, 글) |
| NFD | 초성, 중성, 종성을 따로 | 6개(ㅎ, ㅏ, ㄴ, ㄱ, ㅡ, ㄹ) |

[반디소프트 도움말](https://kr.bandisoft.com/bandizip.mac/help/explain-unicode-normalization/)에 따르면 macOS는 기본적으로 NFD를, Windows는 NFC를 씁니다. 그래서 Mac의 파일을 Windows로 복사하거나 이메일로 보내면 자모가 따로 보일 수 있습니다. Mac의 파일 시스템인 APFS는 [이름의 형식을 저장된 그대로 보존](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/APFS_Guide/FAQ/FAQ.html){: hreflang="en"} (영문)하므로, 풀린 이름이 저절로 합쳐지지는 않습니다. 영문과 숫자는 두 형식의 값이 같아 이 문제가 생기지 않습니다.

## 맥 자소분리 프로그램: 반디네이머

[반디네이머](https://kr.bandisoft.com/bandinamer/)는 파일명을 NFC로 바꿔 주는 반디소프트의 무료 앱입니다. Mac용은 [App Store](https://apps.apple.com/kr/app/bandinamer/id6451223045?mt=12)에 있고 macOS 11 이상에서 실행됩니다. Windows용은 Windows 10 이상에서 이미 받은 파일의 이름을 고칠 때 씁니다.

1. 반디네이머를 열고 파일이 있는 폴더를 즐겨찾기에 추가합니다.
2. 파일 목록에서 이름의 형식을 확인하고 바꿀 파일을 고릅니다.
3. [‘NFC 유니코드로 변환’](https://kr.bandisoft.com/bandizip.mac/howto/convert-nfd-filename/)을 클릭합니다.
4. Mac의 기본 Mail 앱에 첨부해 보냅니다.

보내는 앱도 가려 써야 합니다. 반디소프트는 다른 앱이 파일명을 강제로 NFD로 바꾸는 경우가 많아 기본 Mail 앱을 권합니다. 변환한 뒤 Finder에서 이름을 고치거나 다른 폴더로 복사해 붙여 넣어도 NFD로 돌아갑니다. 다른 앱으로 보냈는데 이름이 풀렸다면 받는 쪽에서 고칩니다. 파일이 몇 개뿐이라면 Windows에서 이름을 지우고 새로 입력해도 됩니다.

## 터미널로 폴더 안 파일명 한꺼번에 바꾸기

앱을 설치하지 않으려면 터미널을 씁니다. 보낼 파일의 사본을 새 폴더에 모으고 아래 한 줄을 붙여 넣습니다. ‘~/Desktop/보낼폴더’는 실제 폴더 경로로 바꿉니다.

```
cd ~/Desktop/보낼폴더 && find . -depth -mindepth 1 -print0 | perl -MUnicode::Normalize -MEncode -0ne 'chomp; m{(.*/)(.*)}s; $n=encode_utf8(NFC(decode_utf8($2))); rename $_,"$1$n" if $n ne $2'
```

macOS 27.3에서 시험해 보니 하위 폴더까지 이름이 모두 NFC로 바뀌고 파일 내용은 그대로였습니다. macOS에 들어 있는 perl을 쓰므로 따로 설치할 것은 없습니다. 지정한 폴더 자체의 이름은 바뀌지 않으니 영문으로 지어 두면 편합니다.

## 압축파일 한글 깨짐: 자소분리와 다른 문제

압축을 풀었을 때 자모가 풀리는 대신 ‘蹂닿퀬’처럼 뜻 없는 글자가 나온다면 인코딩 문제입니다. ‘보고서’를 UTF-8로 적은 이름을 Windows의 [한국어 코드 페이지 949](https://learn.microsoft.com/ko-kr/windows/win32/intl/code-page-identifiers)로 읽으면 이렇게 됩니다.

[ZIP 규격](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT){: hreflang="en"} (영문)에는 이름을 UTF-8로 적었다고 알리는 표시(범용 비트 11번)가 있습니다. macOS 27.3의 zip과 ditto 명령으로 압축해 보니 이름은 UTF-8인데 이 표시는 꺼져 있었습니다. 표시가 없으면 압축을 푸는 프로그램이 인코딩을 짐작해야 해서 이름이 깨질 수 있습니다.

### 맥에서 압축해 윈도우로 보낼 때

맥용 반디집은 파일명을 [기본적으로 NFC로 처리](https://kr.bandisoft.com/bandizip.mac/help/explain-unicode-normalization/)해, 압축한 파일을 Windows에서 풀어도 이름이 정상으로 보인다고 반디소프트는 설명합니다. Mac App Store에서 ￦33,000에 파는 유료 앱이며, 다른 압축 앱과의 차이는 [반디집 맥 비교](/ko/alternatives/bandizip-mac/)에 있습니다. 앱을 사지 않으려면 파일과 폴더 이름을 영문과 숫자로 바꾼 뒤 압축합니다.

### 윈도우에서 받은 압축파일이 맥에서 깨질 때

이름이 949로 적힌 ZIP을 macOS 27.3의 ditto 명령으로 풀어 보니 ‘견적서.txt’가 ‘∞ﬂ¿˚º≠.txt’로 나왔습니다. 이럴 때는 무료 앱 [The Unarchiver](/ko/alternatives/the-unarchiver/)로 풀어 봅니다. 파일명의 인코딩을 알아내 글자가 깨지지 않게 하는 기능이 있습니다. 반디집에도 [코드 페이지 자동 인식](https://kr.bandisoft.com/bandizip.mac/help/codepage-autodetect-problem/)이 있지만 추정이라 가끔 틀리고, 그럴 때는 터미널에서 [-cp:949 옵션](https://kr.bandisoft.com/bandizip.mac/help/parameter/)으로 지정합니다.

## MediaKit 앱으로 할 수 있는 일

Lagerland Apps가 만든 [MediaKit](/ko/apps/mediakit/) 앱은 iPhone, iPad, Mac에서 ZIP을 만들고 풉니다. 파일을 서버에 올리지 않고 기기 안에서 처리하며, 압축 도구는 설치 후 3일이 지나면 Pro가 필요합니다. 자소분리를 고치는 앱은 아니므로 파일명은 위 방법으로 먼저 바꿉니다. 사진을 Windows로 보낼 때 이름은 멀쩡한데 열리지 않는다면 [HEIC를 JPG로 바꾸는 방법](/ko/journal/heic-to-jpg-on-iphone/)을 봅니다.

## 출처

2026년 12월 30일 확인했습니다.

- 반디소프트: [반디네이머](https://kr.bandisoft.com/bandinamer/), [자소 분리 문제 예방하기](https://kr.bandisoft.com/bandizip.mac/howto/convert-nfd-filename/), [유니코드 정규화, NFC와 NFD](https://kr.bandisoft.com/bandizip.mac/help/explain-unicode-normalization/), [코드 페이지 자동 인식](https://kr.bandisoft.com/bandizip.mac/help/codepage-autodetect-problem/), [커맨드 라인 파라미터](https://kr.bandisoft.com/bandizip.mac/help/parameter/)
- [Unicode Standard Annex #15](https://www.unicode.org/reports/tr15/){: hreflang="en"} (영문)
- [Apple File System Guide](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/APFS_Guide/FAQ/FAQ.html){: hreflang="en"} (영문)
- [.ZIP File Format Specification](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT){: hreflang="en"} (영문)
- [Microsoft의 코드 페이지 식별자](https://learn.microsoft.com/ko-kr/windows/win32/intl/code-page-identifiers)
