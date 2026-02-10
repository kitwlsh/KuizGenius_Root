# 구현 계획 - Kuiz-Genius 백엔드 (Phase 1)

이 계획은 사용자의 키워드를 기반으로 구글 검색 결과를 크롤링하고, 이를 퀴즈 데이터(JSON)로 요약해주는 Flask 기반 백엔드 개발을 다룹니다. 이 프로젝트는 **LSH (Learn, Share, High)** 철학을 따릅니다.

## 사용자 확인 필요

> [!IMPORTANT]
> 구글 검색을 직접 크롤링하는 것은 제한될 수 있습니다. 초기 버전은 `googlesearch-python` 라이브러리를 사용하지만, 실제 서비스 단계에서는 Google Custom Search API와 같은 공식 API 사용을 권장합니다.
> 현재 단계의 요약 로직은 단순 분석 패턴을 따르며, 추후 LLM(OpenAI 등) 연동을 통해 고도화할 수 있습니다.

## 주요 변경 사항

### 프로젝트 설정
#### [NEW] .gitignore
파이썬 표준 gitignore 설정.
#### [NEW] requirements.txt
필요 라이브러리: `flask`, `requests`, `beautifulsoup4`, `googlesearch-python`, `pytest`.

### 백엔드 핵심 logic
#### [NEW] src/app.py
Flask 애플리케이션의 엔트리 포인트.
#### [NEW] src/services/crawler_service.py
구글 검색 수행 및 웹 페이지 콘텐츠 추출 로직.
#### [NEW] src/services/quiz_service.py
추출된 텍스트를 퀴즈 포맷(JSON)으로 가공하는 로직 (LSH 철학 주석 포함).

### 테스트 및 샘플
#### [NEW] tests/test_backend.py
API 엔드포인트 및 서비스 로직 유닛 테스트.
#### [NEW] postman_sample.json
Postman 테스트를 위한 요청/응답 샘플 데이터.

## 검증 계획

### 자동화 테스트
- `pytest`를 실행하여 크롤러 성능 및 퀴즈 생성 로직 검증.
- `curl` 또는 Postman을 이용한 API 응답 확인.

### 수동 검증
- Flask 서버 실행 후 다양한 키워드로 `/generate-quiz` 엔드포인트 테스트.
- 코드 내 LSH 철학이 담긴 주석 확인.
