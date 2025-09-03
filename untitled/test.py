import os
from binance.client import Client
from dotenv import load_dotenv

def get_specific_balance(api_key, api_secret, coin):
    print("Hello")
    """특정 코인 잔고 조회 함수"""
    try:
        client = Client(api_key, api_secret)
        balance = client.get_asset_balance(asset=coin)
        total = float(balance['free']) + float(balance['locked'])
        print(f"{coin} 잔고: {total}")
        return total
    except Exception as e:
        print(f"오류: {e}")
        return 0

# 사용 예시
if __name__ == "__main__":
    load_dotenv(".env", override=True)  # 프로젝트 루트의 .env 파일
    
    # 환경변수에서 API 키 가져오기
    API_KEY = os.getenv('BINANCE_API_KEY')
    API_SECRET = os.getenv('BINANCE_API_SECRET')
    
    if not API_KEY or not API_SECRET:
        print("API 키가 설정되지 않았습니다. .env 파일을 확인하세요.")
    else:
        # 특정 코인 잔고 조회
        get_specific_balance(API_KEY, API_SECRET, "BTC")
