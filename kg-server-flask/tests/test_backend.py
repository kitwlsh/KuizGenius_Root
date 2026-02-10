import sys
import os
import pytest
from flask import json

# 프로젝트 루트 경로를 path에 추가하여 src 모듈을 찾을 수 있게 함
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    """서버 상태 확인 API 테스트"""
    response = client.get('/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'

def test_generate_quiz_no_data(client):
    """데이터 없이 호출 시 에러 응답 확인"""
    response = client.post('/api/generate-quiz', json={})
    assert response.status_code == 400

def test_generate_quiz_with_keyword(client):
    """키워드 전송 시 정상적인 JSON 응답 확인"""
    # 실제 크롤링이 발생하므로 네트워크 상태에 따라 느려질 수 있음
    test_keyword = "Python"
    response = client.post('/api/generate-quiz', json={"keyword": test_keyword})
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert "keyword" in data
    assert data["keyword"] == test_keyword
    assert "quizzes" in data
    assert isinstance(data["quizzes"], list)
    assert "philosophy" in data
