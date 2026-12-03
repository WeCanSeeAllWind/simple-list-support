# 지원 페이지 검토·검증 기록

기존 공개 주소와 별도 `WeCanSeeAllWind/simple-list-support` 저장소를 유지한 로컬 변경안입니다. 기준 커밋은 `641ab55577ea3657d25890ddd3a71d45f0c44aa1`, 작업 브랜치는 `codex/support-all-languages`입니다. 원격 push·기본 브랜치 병합·운영 배포는 실행하지 않았습니다. 기존 다른 작업 폴더나 미커밋 변경을 삭제·덮어쓰지 않았습니다.

## 최종 언어 목록과 근거

| 언어 | 코드 | 지원 페이지 |
| --- | --- | --- |
| 한국어 | ko | ko/index.html |
| 영어 | en | index.html |
| 일본어 | ja | ja/index.html |
| 독일어 | de | de/index.html |
| 프랑스어 | fr | fr/index.html |
| 스페인어 | es | es/index.html |
| 이탈리아어 | it | it/index.html |
| 네덜란드어 | nl | nl/index.html |
| 폴란드어 | pl | pl/index.html |
| 포르투갈어(포르투갈) | pt-PT | pt-PT/index.html |

Simple List 앱의 `HomeBoard/Shared/AppLanguageSupport.swift` 식별자 10개, `HomeBoard/Resources/Localizable.xcstrings`의 전체 언어 집합, Xcode 프로젝트의 knownRegions(Base 제외)가 정확히 일치합니다. 한국어·영어·일본어만으로 추정하지 않았습니다. 각 언어에 기존 16개 주제와 가족 공유 안내 1개를 포함한 17개 주제, 문의·화면 모드·목차·언어 선택 이름을 제공합니다.

번역 작성·문맥 검토 주체는 Codex이며 별도 외부 번역 서비스는 사용하지 않았습니다. 기존 세 언어의 변경 없는 본문은 재사용하고, 새 일곱 언어는 기존 지원 내용과 대조하여 번역했습니다. 설정·동기화·공유 용어는 앱 카탈로그와 대조했고, 일본어 친구 용어는 友だち로 통일했습니다. 원어민 외부 검수는 수행하지 않았습니다. 자동 정합성 검사를 원어민 표현 검수로 간주하지 않습니다.

## 가족 공유·구매·목록 권한

- 모든 참여자에게 검증된 프리미엄 권한이 필요합니다. 직접 구매와 Apple 가족 공유의 대상 구매로 받은 권한을 함께 안내합니다.
- 동일 Apple 가족 그룹의 구매자와 다른 구성원 최대 5명, 가족 대표의 구입 항목 공유, 구매자·수신 구성원의 자기 구매 공유, 가려지지 않은 앱과 Apple의 계정·국가/지역·구매 대상 조건을 명시했습니다.
- 각자 본인의 Apple 계정을 사용하며 구매자의 로그인 계정을 공유하도록 안내하지 않습니다. App Store 구매 계정과 목록용 iCloud 연결을 구분합니다.
- 앱의 친구 초대, Apple 가족 구성원 관계, 소유자의 목록 공유·읽기/편집 권한을 따로 설명합니다. 가족 공유만으로 친구 연결이나 목록 공개가 되지 않습니다.
- 기존 ‘참여자마다 별도 구매’ 안내를 제거했습니다. 재구매로 누락된 구매 권한이나 소유자가 회수한 목록 권한을 복구하도록 안내하지 않습니다.

근거는 앱 `PurchaseEntitlementPolicy`의 검증된 직접 구매·familyShared 허용 경로와 최신 App Store 문구, [Apple의 비소모성 인앱 구매 가족 공유 조건](https://developer.apple.com/help/app-store-connect/configure-in-app-purchase-settings/turn-on-family-sharing-for-in-app-purchases/) 및 [Apple의 구입 항목 공유 안내](https://support.apple.com/guide/iphone/share-purchases-iph4cd8953e2/ios)입니다. 실제 가족 계정의 구매·이용 권한 전달은 검증하지 않았습니다. 실결제, 가족 등록·구매 공유·계정 설정 변경은 하지 않았습니다.

## 검증 결과

- 초기 가로 링크 목록은 사용자께서 길다고 지적하신 뒤, 현재 언어만 표시하는 네이티브 드롭다운으로 교체했습니다. 본문 17px, 선택기 16px, 선택기 높이 44px를 유지합니다. 닫힌 상태에서 언어 링크 열 개는 표시되지 않습니다.
- 최종 드롭다운으로 320×720·390×844·1440×900 화면에서 전체 10개 언어, 총 30개 전환을 실행했습니다. 실제 페이지 언어·선택된 값·선택지 10개·상대 경로가 일치했고 가로 넘침이 없었습니다. 데스크톱 헤더는 한 줄입니다.
- native select를 실제로 열고 방향키·Return으로 한국어에서 영어로 이동했습니다. 키보드 입력으로도 전환됩니다.
- 뒤로가기 시 브라우저가 떠나기 직전 선택 값을 복원해 본문과 어긋나는 현상을 재현했습니다. pageshow에서 문서 언어로 복원하도록 수정한 뒤, 전체 10개 언어의 뒤로가기·앞으로가기 10쌍과 한국어 새로고침에서 본문과 선택 값의 일치를 재검증했습니다. 언어 전환 후 정적 HTML과 CSS는 같으므로 앞선 30개 화면 폭·타이포 검증을 재사용했습니다.
- 밝은 화면·어두운 화면을 캡처해 확인했습니다. 기존 목차 앵커와 키보드 본문 바로가기의 main 포커스를 확인했습니다. 최종 브라우저 경고·오류 로그는 없었습니다.
- 실제 GitHub Pages와 같은 `/simple-list-support/` 하위 경로에서 언어 전환과 개인정보 링크를 검사했습니다. 한국어·일본어는 각 기존 방침, 영어 및 신규 일곱 언어는 기존 영어 방침으로 연결됩니다. 신규 언어에는 링크가 영어임을 표시합니다.
- 정적 검증에서 10개 언어의 생성 결과·17개 주제·중복 ID·전체 언어 링크와 드롭다운 선택지·로컬 파일과 앵커·Pages 경로·mailto 대상 일치를 확인했습니다. 기존 개인정보 문서 3개, 초대 처리, Simple Keyboard와 공용 스타일·스크립트 등 기존 27개 파일은 기준 소스와 바이트 단위로 같습니다.
- 로컬 HTTP 검사에서 당시 지원 문서·개인정보 문서·공용 자산 16개가 모두 200이었습니다. 이후 추가한 드롭다운 스크립트는 실제 브라우저에서 로드·이벤트·뒤로가기 동작을 검증했습니다. 최종 정적 검사 결과는 별도 JSON에 보존합니다.
- 공개 지원 페이지 및 공개 개인정보 주소 3개는 읽기 전용 GET으로 모두 HTTP 200이었습니다. Apple 안내는 CLI GET에서 429를 받았으므로 같은 조건으로 재시도하지 않았습니다. 지원 페이지에서 링크를 실제 클릭한 브라우저에서는 Apple의 한국어 공식 안내로 정상 이동해 본문을 확인했습니다.
- 문의 버튼 10개의 `mailto:whitewind.flows@gmail.com?subject=Simple%20List` 대상과 인코딩, 화면 표시를 확인했습니다. 이메일은 발송하지 않았으며 실제 수신 여부는 미검증입니다.
- Impeccable 정적 검사에서 스페인어의 재구매 금지 등 복구 안내를 문체 패턴으로 잡은 경고 1건이 있었습니다. 결제 관련 의미를 보존하기 위해 유효한 안내를 제거하지 않았으며, 검사 전체를 무경고로 보고하지 않습니다.

이 검증은 Codex 인앱 브라우저에서 화면 폭을 지정한 검사입니다. 실물 iPhone/iPad의 터치·네이티브 선택 창, 다른 브라우저 엔진, VoiceOver 실제 낭독, JavaScript를 끈 브라우저의 실행은 미검증입니다. noscript 정적 링크의 존재·목적지는 정적 검사로 확인했습니다. 앱 코드 변경이 없으므로 iOS·Mac 앱 빌드나 XCTest를 반복하지 않았습니다.

## 변경 파일

- 수정: `index.html`, `ko/index.html`, `ja/index.html`.
- 신규 지원 페이지: `de/index.html`, `fr/index.html`, `es/index.html`, `it/index.html`, `nl/index.html`, `pl/index.html`, `pt-PT/index.html`.
- 신규 원문: `content/{ko,en,ja,de,fr,es,it,nl,pl,pt-PT}.json`.
- 신규 UI 자산: `support.css`, `support-language.js`. 기존 개인정보 페이지에는 적용하지 않습니다.
- 신규 생성·검증 도구: `scripts/build_support.py`, `scripts/validate_support.py`, `.gitignore`.
- 신규 안내·검증 기록: `README.md`, `VALIDATION.md`, `validation/static.json`.

앱 저장소에는 지시에 따른 대화 기록과 검토 산출물만 남깁니다. 앱 기능·네트워크 로직·개인정보처리방침 본문은 수정하지 않았습니다.
