# workers = ["김안전", "이작업", "박관리", "정안전"]
# scores = [78, 65, 92, 45]

# # (1) 명단을 하나씩 순회
# for worker in workers:
#     print(f"{worker} 점검 중...")

# # (2) 번호(i)로 두 명단을 함께
# for i in range(len(workers)):
#     print(f"{workers[i]}: {scores[i]}점")

# # (3) range로 N명 시뮬레이션
# for n in range(1, 4):
#     print(f"작업자 {n}번 입장")

# # (4) 문자열 순회
# for ch in "CAM07":
#     print(ch, end="-")
# print()

# (1) 5번 알림
# count = 0
# while count < 5:
#     print(f"알림 #{count + 1}")
#     count += 1

# # (2) 누적 100 이상이 될 때까지
# total = 0
# while total < 100:
#     total += 25
#     print(f"누적 {total}")

# # (3) 카운트다운
# sec = 3
# while sec > 0:
#     print(f"대피 {sec}초 전")
#     sec -= 1
# print("대피 시작")

# exit_cmds = ["q", "quit", "종료"]
# total = 0

# while True:
#     cmd = input("위험 점수 입력 (q로 종료): ").strip().lower()

#     if cmd in exit_cmds:
#         print("종료")
#         break
#     elif not cmd:
#         continue

#     total += int(cmd)
#     print(f"입력 {cmd}점, 누적 {total}점")

# print(f"최종 누적 {total}점")
# events = ["정상 09:00", "정상 09:15", "치명적 위험 09:30", "정상 09:45"]

# # (1) 이벤트 검사 + break
# for event in events:
#     print(f"검사: {event}")
#     if "치명적" in event:
#         print("🚨 즉시 중단 - 관제실 호출")
#         break

# # (2) 임계값을 넘는 첫 점수에서 멈추기
# scores = [30, 45, 82, 50, 95]
# for s in scores:
#     if s >= 80:
#         print(f"첫 위험 점수 {s} 발견")
#         break
#     print(f"{s}점 정상")

# (1) 빈 줄 / 공백 줄 건너뛰기
# logs = ["09:00 정상", "", "09:15 위험", "   ", "09:30 정상"]

# for log in logs:
#     if not log.strip():
#         continue
#     print(f"처리: {log}")


# # (2) 주석 줄(#으로 시작) 건너뛰기
# config_lines = ["# 카메라 설정", "CAM01=ON", "# 끈 카메라", "CAM02=OFF"]

# for line in config_lines:
#     if line[0] == "#":
#         continue
#     print(f"설정: {line}")


# # (3) 무효 점수(0~100 밖) 건너뛰기
# scores = [78, -1, 92, 150, 45]

# for s in scores:
#     if not (0 <= s <= 100):
#         continue
#     print(f"유효 점수 {s}")

# cameras = ["CAM01", "CAM02", "CAM03"]
# workers = ["김안전", "이작업", "박관리", "정안전"]

# # (1) 카메라 × 작업자 매트릭스
# total = 0
# for cam in cameras:
#     print(f"[{cam}]")
#     for w in workers:
#         total += 1
#         print(f"  → {w}")
# print(f"총 {total}건 ({len(cameras)} × {len(workers)})")

# # (2) 시간대 × 카메라 점검표
# for hour in range(9, 12):
#     line = f"{hour:02d}시 |"
#     for cam in cameras:
#         line += f" {cam} ✓"
#     print(line)
# workers = ["김안전", "이작업", "박관리", "정안전"]
# helmets = [True, False, True, False]
# vests = [True, True, False, False]

# # (1)(2) 헬멧 미착용 수 세기 + 이름 출력
# no_helmet = 0
# for i in range(len(workers)):
#     if not helmets[i]:
#         no_helmet += 1
#         print(f"✗ {workers[i]} 헬멧 미착용")
# print(f"미착용 {no_helmet}명 / 전체 {len(workers)}명")

# # (3) 헬멧과 조끼 모두 착용한 사람 세기
# both = 0
# for i in range(len(workers)):
#     if helmets[i] and vests[i]:
#         both += 1
# print(f"완전 착용 {both}명")

# workers = ["김안전", "이작업", "박관리", "정안전", "최작업"]

# # (1) 번호 매기기
# for i, name in enumerate(workers, start=1):
#     print(f"{i}번 작업자: {name}")

# # (2) 진행 표시 [1/5]
# for i, name in enumerate(workers, start=1):
#     print(f"[{i}/{len(workers)}] {name} 점검 중...")

# # (3) 첫 번째와 마지막만 다르게
# for i, name in enumerate(workers, start=1):
#     if i == 1:
#         print(f"{name} - 첫 점검")
#     elif i == len(workers):
#         print(f"{name} - 마지막 점검")

# workers = ["김안전", "이작업", "박관리"]
# times = ["09:00", "09:15", "09:30"]
# ppe = [True, False, True]

# # (1) 두 명단 zip
# for name, time in zip(workers, times):
#     print(f"{time} {name} 입장")

# # (2) 세 명단 zip + 조건
# for name, time, p in zip(workers, times, ppe):
#     mark = "✓" if p else "✗"
#     print(f"{mark} {time} {name}")

# # (3) enumerate + zip : 괄호로 묶어서 받는다
# for i, (name, time) in enumerate(zip[tuple[str, str]](workers, times), start=1):
#     print(f"{i}. {name} {time}")

# events = ["CAM01", "CAM02", "CAM01", "CAM03", "CAM01", "CAM02"]

# # (1) 카메라별 발생 횟수 세기
# cam01 = 0
# cam02 = 0
# cam03 = 0

# for event in events:
#     if event == "CAM01":
#         cam01 += 1
#     elif event == "CAM02":
#         cam02 += 1
#     elif event == "CAM03":
#         cam03 += 1
# print(f"CAM01: {cam01}회, CAM02: {cam02}회, CAM03: {cam03}회")

# # (2) 가장 많이 발생한 카메라 찾기
# if cam01 >= cam02 and cam01 >= cam03:
#     print("최다발생 : CAM01")
# elif cam02 >= cam01 and cam02 >= cam03:
#     print("최다발생 : CAM02")
# else:
#     print("최다발생 : CAM03")

# # (3) 모든 카메라 발생 횟수 합산
# print(f"합계  {cam01 + cam02 + cam03}회 / 이벤트 {len(events)}건")


# 심야 = 0
# 아침 = 0
# 정규 = 0
# 야간 = 0

# for hour in range(24):
#     if 0 <= hour <= 5:
#         상태 = "심야"
#         아이콘 = "🌙"
#         기준 = 50
#         심야 += 1

#     elif 6 <= hour <= 8:
#         상태 = "아침 점검"
#         아이콘 = "🌅"
#         기준 = 60
#         아침 += 1

#     elif 9 <= hour <= 17:
#         상태 = "정규 작업"
#         아이콘 = "☀️"
#         기준 = 70
#         정규 += 1

#     else:
#         상태 = "야간"
#         아이콘 = "🌆"
#         기준 = 60
#         야간 += 1

#     print(f"{hour:02d}:00 {아이콘} {상태} (경보 기준 {기준}점)")

# print(f"심야 {심야}h, 아침 {아침}h, 정규 {정규}h, 야간 {야간}h")

# times = ["09:00", "10:00", "11:00", "12:00", "13:00"]
# scores = [25, 35, 78, 45, 82]

# (1) 점수 합계 구하기
# total = 0

# for s in scores:
#     total += s

# print(f"합계 {total}, 평균 {total / len(scores):.1f}")

# # (2) 최고 점수와 시간 찾기
# max_score = scores[0]
# max_time = times[0]

# for time, score in zip(times, scores):
#     if score > max_score:
#         max_score = score
#         max_time = time

# print(f"최고 {max_score}점 ({max_time})")

# # (3) 70점 이상인 시간대 출력
# for time, score in zip(times, scores):
#     if score >= 70:
#         print(f"⚠️ {time} {score}점")


detections = "OOOXOOXXXOOOOXXOOOOO"

# (1) 변수 준비
위반 = 0
연속 = 0

# (2) 프레임 검사
for i, ch in enumerate(detections, start=1):

    if ch == "X":
        위반 += 1
        연속 += 1
        print(f"프레임 {i:02d}: 안전모 미착용")

        # (3) 3프레임 연속 미착용 확인
        if 연속 == 3:
            print(f"🚨 프레임 {i:02d}: 3프레임 연속 미착용 - 알림")

    else:
        연속 = 0

# (4) 전체 위반 비율 계산
비율 = 위반 / len(detections) * 100

print(f"전체 {len(detections)}프레임 중 위반 {위반}회 ({비율:.0f}%)")
