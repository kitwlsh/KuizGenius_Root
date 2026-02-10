import requests
from bs4 import BeautifulSoup
from googlesearch import search

class CrawlerService:
    """
    Learn: 새로운 정보를 탐색하고 수집하는 단계
    Google 검색 결과를 기반으로 관련 웹 페이지의 내용을 크롤링합니다.
    """
    
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

    def get_search_results(self, keyword, num_results=3):
        """
        키워드를 기반으로 구글 검색 결과 URL 리스트를 반환합니다.
        """
        results = []
        try:
            # googlesearch-python 라이브러리 사용
            for url in search(keyword, num=num_results, stop=num_results, pause=2):
                results.append(url)
        except Exception as e:
            print(f"Search Error: {e}")
        return results

    def extract_content(self, url):
        """
        특정 URL의 웹 페이지에서 주요 텍스트 본문을 추출합니다.
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 불필요한 태그 제거 (스크립트, 스타일 등)
                for script in soup(["script", "style"]):
                    script.decompose()
                
                # 본문 텍스트 추출 (단순화된 방식)
                text = soup.get_text(separator=' ', strip=True)
                return text[:2000]  # 분석을 위해 상위 2000자만 반환
        except Exception as e:
            print(f"Crawling Error ({url}): {e}")
        return ""

    def crawl_by_keyword(self, keyword):
        """
        키워드로 검색하고 내용을 수집하여 통합된 텍스트를 반환합니다.
        """
        urls = self.get_search_results(keyword)
        combined_text = ""
        for url in urls:
            content = self.extract_content(url)
            combined_text += f"\n--- Source: {url} ---\n{content}\n"
        
        return combined_text
