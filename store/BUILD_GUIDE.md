# Google Play Store 출시 가이드 — 흰머리 쏙쏙 (Gray Hair Pop)

## 패키지 안에 들어 있는 파일
- `web/index.html` — 최신 7개국어 게임 원본
- `web/brand-icon.png` — 메인메뉴·앱 아이콘 원본
- `web/manifest.json` — 웹앱 매니페스트
- `icon-512x512.png` — **Google Play 스토어 등록용 512×512 아이콘**
- `feature-graphic-1024x500.png` — **Google Play 대표 그래픽(배너)**
- `privacy-policy.html` — **개인정보처리방침 페이지** (이메일 주소만 본인 걸로 교체 후 GitHub Pages·Notion·블로그 등에 올려 공개 URL 확보)
- `store-listing-7lang.md` — **7개국어 제목·짧은 설명·자세한 설명 복붙용**

## 1단계: Google Play 개발자 계정 가입
1. https://play.google.com/console 접속
2. 구글 계정 로그인 → 개인 개발자 가입 (**$25 1회 결제**, 신분증 인증)

## 2단계: PC에서 Android 앱(`.aab`) 빌드 (Capacitor)
PC(Windows/Mac)에 **Node.js**와 **Android Studio** 설치 후 터미널에서 실행:

```bash
mkdir gray-hair-pop-app && cd gray-hair-pop-app
npm init -y
npm install @capacitor/core @capacitor/cli @capacitor/android
npx cap init "Gray Hair Pop" "com.jang.grayhairpop" --web-dir web
# 이 패키지의 web/ 폴더를 그대로 gray-hair-pop-app/web/ 로 복사
npx cap add android
npx cap sync
npx cap open android
```

Android Studio가 열리면:
1. `Build` → `Generate Signed Bundle / APK...` → **Android App Bundle (`.aab`)** 선택
2. **키스토어(Keystore) 새로 생성** (비밀번호와 `.jks` 파일 꼭 안전한 곳에 백업!)
3. `release` 모드로 빌드 → **`app-release.aab`** 생성 완료!

## 3단계: Google Play Console 업로드
1. `앱 만들기` → 이름 `흰머리 쏙쏙` / 기본 언어 `한국어` / `게임` / `무료`
2. `스토어 등록정보`에 이 패키지의 `icon-512x512.png`, `feature-graphic-1024x500.png`, 휴대폰 캡처 2~8장, `store-listing-7lang.md` 문구 입력
3. `앱 콘텐츠` → `privacy-policy.html`을 올린 공개 URL 등록
4. `비공개 테스트`에 `app-release.aab` 업로드 → **신규 개인 계정은 테스터 12명 이상 · 14일 유지** 후 프로덕션(정식 출시) 신청!

## 4단계: 수익화(선택 — 출시 전 또는 업데이트 시)
- **광고 수익 (AdMob)**: `@capacitor-community/admob` 플러그인 연동 → 보상형 광고(`광고 보고 +5초` 등) / 하단 배너 추가
- **정산**: AdMob `$100` 이상 매달 21~26일 한국 은행 계좌 송금
