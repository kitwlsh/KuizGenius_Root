import json
import re

class QuizService:
    """
    Share & High: 수집된 지식을 공유하고, 더 높은 가치(퀴즈)로 승화시키는 단계
    크롤링된 내용을 기반으로 퀴즈용 JSON 데이터를 생성합니다.
    """

    def generate_quiz(self, text, keyword):
        """
        수집된 텍스트를 분석하여 퀴즈 리스트를 생성합니다.
        (현재 버전은 키워드 기반의 패턴 매칭을 사용하는 초안입니다.)
        """
        
        # 실제 구현에서는 LLM(OpenAI 등)을 연동하는 것이 가장 이상적입니다.
        # 이 코드에서는 LSH 철학을 담아 구조적인 JSON을 만드는 로직에 집중합니다.
        
        quizzes = []
        
        # 간단한 퀴즈 생성 로직 (예시용 문장 추출)
        sentences = re.split(r'[.!?]\s+', text)
        relevant_sentences = [s for s in sentences if keyword.lower() in s.lower() and len(s) > 20]
        
        # 최대 3개의 퀴즈 생성
        for i, sentence in enumerate(relevant_sentences[:3]):
            quiz = {
                "id": i + 1,
                "question": f"'{keyword}'와(과) 관련된 다음 내용 중 빈칸에 들어갈 적절한 단어는? \n\n\" {sentence.replace(keyword, '_____')} \"",
                "options": [
                    keyword,
                    "Unknown",
                    "None of above",
                    "Incorrect Data"
                ],
                "answer": keyword,
                "explanation": f"본문 내용: {sentence}. 이 내용은 '{keyword}'의 주요 특징을 설명합니다. (LSH: 지식의 가치를 높이는 공유)"
            }
            quizzes.append(quiz)

        # 만약 검색 결과가 부족할 경우 기본 퀴즈 반환
        if not quizzes:
            quizzes.append({
                "id": 1,
                "question": f"'{keyword}'에 대해 더 자세히 학습해 볼까요?",
                "options": ["예", "네", "물론이죠", "당연하죠"],
                "answer": "예",
                "explanation": "검색된 내용이 부족하여 기본 학습 모드로 전환합니다."
            })

        return {
            "keyword": keyword,
            "total_quizzes": len(quizzes),
            "quizzes": quizzes,
            "philosophy": "LSH (Learn, Share, High) - 배우고 공유하며 더 높은 곳으로"
        }
