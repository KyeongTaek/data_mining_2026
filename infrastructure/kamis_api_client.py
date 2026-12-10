import urllib.request
import json
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

def kamis_api_client(start_yyyymmdd, end_yyyymmdd, service_type, pg_num: str):
    service_url = "https://apis.data.go.kr/B552845/perDay/price"
    
    service_key = os.getenv("KAMIS_API_KEY")
    parameters = "?serviceKey=" + service_key # 인증키
    
    parameters += "&returnType=JSON" # 결과는 json
    parameters += "&pageNo=" + pg_num # 페이지 번호
    parameters += "&numOfRows=1000" # 페이지당 결과 수
    parameters += "&cond[exmn_ymd::GTE]=" + start_yyyymmdd # 시작 날짜
    parameters += "&cond[exmn_ymd::LTE]=" + end_yyyymmdd # 종료 날짜
    parameters += "&cond[se_cd::EQ]=" + service_type # 구분코드. 소매: 01, 중도매: 02
    parameters += "&cond[ctgry_cd::EQ]=200" # 부류코드. 채소류 -> 200
    parameters += "&cond[item_cd::EQ]=211" # 품목코드. 배추 -> 211
#    parameters += "cond[vrty_cd::EQ]=" + # 품종코드. 빈칸으로 두면 어떻게 되는지 체크해보자
    parameters += "&cond[grd_cd::EQ]=04" # 등급코드. 소비자에게 가는 건 상품(04)
    # 시군구코드, 시장코드는 빈칸으로.
    parameters += "&selectable=exmn_ymd,se_nm,vrty_nm,sgg_nm,unit,unit_sz,mrkt_nm,exmn_dd_prc,exmn_dd_cnvs_prc" # 조사일자, 구분명, 품종명, 시군구명, 단위, 단위크기, 시장명, 조사일가격, 조사일kg환산가격

    url = service_url + parameters
    
    req = urllib.request.Request(url)
    try:
        resp = urllib.request.urlopen(req) # 전송
        if resp.getcode() == 200:
            print("[%s] Url Request Success" % datetime.now())
            ret_data = resp.read().decode('utf-8') # 바디
            
            return json.loads(ret_data)
    except Exception as e: # 에러 처리
        print(e)
        print("[%s] Error for URL: %s" % (datetime.now(), url))
        return None
