# Kuiz-Genius Phase 1 백엔드 개발 완료 보고서

**LSH (Learn, Share, High)** 철학을 담아, 사용자의 키워드를 기반으로 정보를 수집하고 퀴즈를 생성하는 Flask 백엔드 초안 개발을 완료했습니다.

## 1. 주요 구현 내용
- **Learn (탐색)**: `googlesearch-python`과 `BeautifulSoup`을 사용하여 키워드 관련 웹 페이지 내용을 크롤링합니다.
- **Share & High (공유 및 가치 증대)**: 수집된 텍스트에서 키워드가 포함된 중요 문장을 추출하여 퀴즈 형식(JSON)으로 변환합니다.
- **API 서버**: Flask를 사용하여 안드로이드 등 외부 클라이언트와 통신할 수 있는 API 엔드포인트를 구축했습니다.

## 2. 프로젝트 폴더 구조
```text
Kuiz-Genius/
├── docs/                      # 프로젝트 관련 문서
│   ├── implementation_plan.md
│   └── walkthrough.md
├── src/
│   ├── app.py                 # Flask 메인 서버
│   └── services/
│       ├── crawler_service.py # 크롤링 로직
│       └── quiz_service.py    # 퀴즈 생성 로직
├── tests/
│   └── test_backend.py        # 유닛 테스트
├── requirements.txt           # 필요 라이브러리
├── postman_sample.json        # Postman 테스트 샘플
└── venv/                      # 가상 환경 (자동 생성됨)
```

## 3. 실행 방법 (Python 가상 환경 설정 포함)

### 가상 환경 활성화 및 라이브러리 설치
Windows PowerShell 기준입니다.
```powershell
# 1. 가상 환경 생성 (이미 생성했다면 생략)
python -m venv venv

# 2. 가상 환경 활성화
.\venv\Scripts\activate

# 3. 필수 라이브러리 설치
pip install -r requirements.txt
```

### 서버 실행
```powershell
python src/app.py
```
- 서버 주소: `http://localhost:5000`
- API 경로: `POST /api/generate-quiz` (Body: `{"keyword": "검색어"}`)

## 4. 안드로이드 JSON 파싱 가이드

안드로이드(Kotlin/Retrofit2/Gson)에서 백엔드 응답을 처리하는 예시입니다.

### Data Class 정의 (Kotlin)
```kotlin
data class QuizResponse(
    val keyword: String,
    val total_quizzes: Int,
    val quizzes: List<QuizItem>,
    val philosophy: String
)

data class QuizItem(
    val id: Int,
    val question: String,
    val options: List<String>,
    val answer: String,
    val explanation: String
)
```

### 파싱 전략
1. **Retrofit2** 라이브러리를 사용하여 API 호출을 정의합니다.
2. **GsonConverterFactory**를 사용하여 JSON을 `QuizResponse` 객체로 자동 변환합니다.
3. 퀴즈 화면에서 `options` 리스트를 `RecyclerView` 혹은 버튼 세트로 바인딩하여 사용자에게 보여줍니다.
4. 정답 확인 시 `answer` 필드와 대조하고, 해설이 필요한 경우 `explanation` 필드를 토스트 메시지나 결과 화면에 표시합니다.

## 5. 테스트 결과
- `pytest`를 통해 3개의 핵심 유닛 테스트를 통과했습니다. (상태 확인, 에러 처리, 키워드 기반 응답 생성)

> [!TIP]
> **LSH의 가치**: 이 코드는 단순한 크롤러를 넘어, 정보를 가공하여 학습자에게 전달하는 첫걸음입니다. 추후 LLM API를 연동하여 더 자연스러운 문제를 생성해 보세요!
