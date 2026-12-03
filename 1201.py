# # # ppe = 90
# # # education = 85
# # # equipment = 80
# # # workplace = 95
# # # procedure = 88

# # # total = ppe + education + equipment + workplace + procedure
# # # average = total / 5
# # # percent = total / 500 * 100

# # # weighted_ppe = ppe * 1.5
# # # weighted_education = education * 1.2

# # # weighted_total = weighted_ppe + weighted_education + equipment + workplace + procedure

# # # violation = 2
# # # deduction = violation * 5
# # # final_score = weighted_total - deduction

# # # print("Total:", total)
# # # print("Average:", average)
# # # print("Percent:", percent)
# # # print("Final Score:", final_score)

# # # print(13 / 4)
# # # print(13 // 4)
# # # print(13 % 4)

# # # STEP 1. Threshold
# # DANGER = 70
# # WARN = 50
# # SAFE = 30

# # # STEP 2. Single score comparison
# # score = 65

# # is_danger = score >= DANGER
# # is_warning = score >= WARN
# # is_safe = score <= SAFE

# # print("위험인가?", is_danger)
# # print("주의 이상인가?", is_warning)
# # print("안전인가?", is_safe)

# # print("is_danger의 자료형:", type(is_danger))


# # # STEP 3. Compare 3 workers
# # bob = 80
# # alice = 90
# # charlie = 90

# # print("bob > alice :", bob > alice)
# # print("alice == charlie :", alice == charlie)


# # # STEP 4. Chain comparison
# # print("0 <= 65 <= 100 :", 0 <= 65 <= 100)
# # print("0 <= 120 <= 100 :", 0 <= 120 <= 100)

# # # print("65점은 주의 구간(50~69)인가?", WARN <= score < DANGER)

# # # STEP 1. Worker Status

# # helmet = True
# # vest = True
# # safety_shoes = True

# # score = 85
# # work_time = 10

# # # STEP 2. Condition Check

# # all_ppe = helmet and vest and safety_shoes

# # any_off = not helmet or not vest or not safety_shoes

# # can_work = all_ppe and score >= 70 and 8 <= work_time <= 18

# # print("All PPE:", all_ppe)
# # print("Any OFF:", any_off)
# # print("Can Work:", can_work)

# # STEP 1. Timestamp

# ts = "2026-04-30 09:15:23"

# year = ts[0:4]
# month = ts[5:7]
# day = ts[8:10]

# hour = ts[11:13]
# minute = ts[14:16]
# second = ts[17:19]

# print("Year:", year + "년")
# print("Month:", month + "월")
# print("Day:", day + "일")

# print("Hour:", hour + "시")
# print("Minute:", minute + "분")
# print("Second:", second + "초")
# 로그 한 줄 문자열을 split으로 분해하기

# STEP 1. 로그 한 줄을 쉼표로 자르기

# log = "2026-04-30 09:15:23,CAM01,위험감지,78,김안전"

# STEP 4에서는 위 줄만 아래로 바꿔서 다시 실행 (코드는 그대로)

# log = "2026-04-30 10:02:11,CAM02,PPE미착용,65,이작업"

# parts = log.split(",")

# print("=" * 30)

# print("STEP 1. split 결과")

# print(parts)

# # print(f"조각 수: {len(parts)}")

# # STEP 2. 조각을 이름 있는 변수에 담기

# timestamp = parts[0]

# camera = parts[1]

# event_type = parts[2]

# score = int(parts[3])

# worker_name = parts[4]

# print("=" * 30)

# print("STEP 2. 필드 분리")

# print(f"시각: {timestamp}")

# print(f"카메라: {camera}")

# print(f"이벤트: {event_type}")

# print(f"점수: {score} (자료형: {type(score)})")

# print(f"작업자: {worker_name}")

# print(f"점수 + 10 = {score + 10}")

# # STEP 3. 두 번 자르기 - 날짜·시간 → 연월일·시분초

# dt = timestamp.split(" ")

# date = dt[0]

# time = dt[1]

# ymd = date.split("-")

# hms = time.split(":")

# print("=" * 30)

# print("STEP 3. 날짜·시간 분해")

# print(f"날짜: {date} / 시간: {time}")

# print(f"연: {ymd[0]}, 월: {ymd[1]}, 일: {ymd[2]}")

# print(f"시: {hms[0]}, 분: {hms[1]}, 초: {hms[2]}")

# # 슬라이싱 방식과 비교 (결과가 같아야 함)

# print(f"슬라이싱으로 연도: {timestamp[0:4]} / split으로 연도: {ymd[0]}")

# 정리 문장 (f-string으로 다시 합치기)

# print("=" * 30)

# print(f"[{ymd[1]}월 {ymd[2]}일 {hms[0]}:{hms[1]}] "

#       f"{camera}에서 {worker_name} 작업자 {event_type} (점수 {score})")

# print("=" * 30)

# 문자열 검색 - in / find / count

log = "[09:15:23] CAM01 위험감지 점수78 / CAM02 정상 / CAM01 위험감지"

# 1. in - 있는지 없는지 (True / False)

print("위험" in log)            # True

print("화재" in log)            # False

print("화재" not in log)        # True  ← '없는지' 확인

# 2. find - 어디에 있는지 (위치 번호)

print(log.find("CAM01"))        # 11

print(log.find("화재"))          # 결과: -1

# find 결과로 슬라이싱

pos = log.find("CAM02")

print(log[pos:])                # CAM02 정상 / CAM01 위험감지

print(log[pos:pos + 5])         # CAM02 (5글자)

# 3. count - 몇 번 나오는지

print(log.count("CAM01"))       # 2

print(log.count("정상"))         # 결과: 1

print(log.count("화재"))         # 결과: 0

print(log.count("위험"))         # 결과: 2 (두 번 나오기 때문)

# 4. 대소문자 구분

status = "WARN: helmet off"

print("warn" in status)                 # 결과: False

print("warn" in status.lower())         # True  ← 소문자로 맞춘 뒤 검색