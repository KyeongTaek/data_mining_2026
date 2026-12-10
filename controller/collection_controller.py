from service.kamis_collection_service import kamis_collection_service

start = input('시작 날짜(예: 20260101) >> ')
end = input('종료 날짜(예: 20261231) >> ')

service_type = input('소매/도매(소매: 01, 도매: 02) >> ')

kamis_collection_service(start, end, service_type)
