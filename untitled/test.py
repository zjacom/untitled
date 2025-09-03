import os
from dotenv import load_dotenv
from pybit.unified_trading import HTTP

def get_specific_balance(api_key, api_secret):
    session = HTTP(
        testnet=True,   # True면 Testnet 환경, False면 실거래소
        api_key=api_key,
        api_secret=api_secret
    )

    # 계정 잔고 조회 (USDT 지갑 예시)
    balance = session.get_wallet_balance(accountType="UNIFIED")  
    print(balance)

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
        get_specific_balance(API_KEY, API_SECRET)
