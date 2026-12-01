# sep: 여러 값 사이에 들어갈 구분 문자
print("김안전", "이작업", "박관리", sep=", ")
print("2026", "04", "30", sep="-")

# end: 출력이 끝날 때 붙일 문자 (기본값은 줄바꿈)
print("처리 중", end="")
print("...")

# 안전관제 로그 형식
print("CAM01", "위험감지", sep="/")

# CSV / 날짜 / 경로 / 탭 형식
print("CAM01", "위험감지", "2026-04-30 09:15", sep=",")
print(2026, 4, 30, sep="-")
print("logs", "2026", "events.csv", sep="/")
print("점검", end="")
print("...")
print("CAM01", "09:15", sep="\t")
