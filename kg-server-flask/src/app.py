from flask import Flask, request, jsonify
from flask_cors import CORS
from services.crawler_service import CrawlerService
from services.quiz_service import QuizService

app = Flask(__name__)
CORS(app)  # 안드로이드 앱 등 외부 통신을 위해 허용

crawler = CrawlerService()
quiz_gen = QuizService()

@app.route('/health', methods=['GET'])
def health_check():
    """서버 상태 확인용 엔드포인트"""
    return jsonify({"status": "healthy", "message": "Kuiz-Genius Backend is running!"})

@app.route('/api/generate-quiz', methods=['POST'])
def generate_quiz():
    """
    사용자로부터 키워드를 받아 퀴즈를 생성하는 메인 API
    Request Body: { "keyword": "Python" }
    """
    data = request.get_json()
    
    if not data or 'keyword' not in data:
        return jsonify({"error": "Keyword is required"}), 400
    
    keyword = data['keyword']
    
    # 1. Learn: 웹 크롤링을 통한 정보 수집
    raw_text = crawler.crawl_by_keyword(keyword)
    
    # 2. Share & High: 수집된 정보를 퀴즈 형태로 가공하여 가치 증대
    quiz_data = quiz_gen.generate_quiz(raw_text, keyword)
    
    return jsonify(quiz_data)

if __name__ == '__main__':
    # LSH Philosophy: 끊임없는 도전과 성장을 위해 서버를 가동합니다.
    print("-" * 50)
    print("Kuiz-Genius Backend Server Starting...")
    print("Philosophy: Learn, Share, High")
    print("-" * 50)
    app.run(host='0.0.0.0', port=5000, debug=True)
