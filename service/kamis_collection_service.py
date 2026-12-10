from infrastructure import kamis_api_client as api_client
from infrastructure import csv_repository as csv_reposit

def kamis_collection_service(start_yyyymmdd, end_yyyymmdd, service_type):
    json_result = []
    result = []

    page_nm = 1 # 첫 페이지부터
    total_count = -1 # total_count 초기화
    while True:
        json_data = api_client.kamis_api_client(start_yyyymmdd, end_yyyymmdd, service_type, str(page_nm)) # 해당 페이지 정보 받아옴
        if json_data['response']['header']['resultCode'] == '0':
            if json_data['response']['body']['items'] == '': # 정보x 시
                print("데이터 끝...")
            else:
                for item in json_data['response']['body']['items']['item']:
                    exmn_ymd = item['exmn_ymd'] # 조사일자
                    se_nm = item['se_nm'] # 구분명
                    vrty_nm = item['vrty_nm'] # 품종명
                    sgg_nm = item['sgg_nm'] # 시군구명
                    unit = item['unit'] # 단위
                    unit_sz = item['unit_sz'] # 단위크기
                    mrkt_nm = item['mrkt_nm'] # 시장명
                    exmn_dd_prc = item['exmn_dd_prc'] # 조사일가격 
                    exmn_dd_cnvs_prc = item['exmn_dd_cnvs_prc'] # 조사일kg환산가격
                    
                    result.append([exmn_ymd, se_nm, vrty_nm, sgg_nm, unit, unit_sz, mrkt_nm, exmn_dd_prc, exmn_dd_cnvs_prc])
                    
                if total_count == -1: # total_count 할당한 적 없으면
                    total_count = json_data['response']['body']['totalCount'] # total_count 값으로 배정
                
                if total_count > 1000: # total_count가 한 페이지 크기인 1000보다 크면
                    total_count -= 1000
                    page_nm += 1 # 다음 페이지 가져옴
                else: # 필요한 페이지 충족
                    break
        else:
            print('OK가 아닙니다!')
            break

    csv_reposit.save_to_csv(result, ['exmn_ymd', 'se_nm', 'vrty_nm', 'sgg_nm', 'unit', 'unit_sz', 'mrkt_nm', 'exmn_dd_prc', 'exmn_dd_cnvs_prc'], start_yyyymmdd, end_yyyymmdd, service_type)
