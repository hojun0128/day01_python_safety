# import math

# # (1) 두 점 사이 거리
# def distance(x1, y1, x2, y2):
#     return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# # (2) 설비 중심에서 반경 radius 안이면 위험 : (위험 여부, 거리) 반환
# def in_danger(worker, center, radius=150):
#     d = distance(worker[0], worker[1], center[0], center[1])
#     return d <= radius, d

# center = (400, 300)
# workers = {"김안전": (420, 350), "이작업": (700, 300), "박관리": (300, 200)}
# for name, pos in workers.items():
#     danger, d = in_danger(pos, center)
#     status = "위험" if danger else "안전"
#     print(f"{name}: 거리 {d:.1f} → {status}")

# # (3) 통로 230m를 카메라 한 대가 40m씩 맡으면 몇 대?
# print(f"필요 카메라: {math.ceil(230/40)}대")

# import random
# random.seed(7)

# # (1) 작업자 5명의 위험 점수 (0~100)
# names = ["김안전", "이작업", "박관리", "정안전", "최현장"]
# scores = {}
# for name in names:
#     scores[name] = random.randint(0, 100)
# print(scores)

# # (2) 오늘 순찰할 구역 2곳 (겹치지 않게)
# zones = ["A구역", "B구역", "C구역", "D구역"]
# print("순찰:", random.sample(zones, 2))

# # (3) 프레임 10장 감지 결과 : 30% 확률로 X
# frames = ""
# for i in range(10):
#     if random.random() < 0.3:
#         frames += "X"
#     else:
#         frames += "O"
# print("감지:", frames, "/ 위반", frames.count("X"))

# from datetime import datetime, timedelta

# # (1) 근무 시작과 8시간 뒤 교대 시각
# start = datetime(2026, 12, 3, 8, 30)
# end = start + timedelta(hours=8)
# print("근무:", start.strftime("%H:%M"), "~", end.strftime("%H:%M"))

# # (2) 이벤트 시각 문자열 → 근무 시작 후 몇 분째?
# logs = ["2026-12-03 09:15", "2026-12-03 11:40", "2026-12-03 16:05"]
# for text in logs:
#     t = datetime.strptime(text, "%Y-%m-%d %H:%M")
#     minutes = int((t - start).total_seconds() // 60)
#     print(f"{text} → 근무 {minutes}분째")

# # (3) 파일 이름용 날짜 문자열
# print("events_" + start.strftime("%Y-%m-%d") + ".csv")

# import os

# # (1) 오늘 쓸 폴더 3개 만들기
# for folder in ["events", "snapshots", "reports"]:
#     os.makedirs(folder, exist_ok=True)
#     print(folder, "준비:", os.path.exists(folder))

# # (2) 날짜별 이벤트 파일 경로
# day = "20261203"
# path = os.path.join("events", day + ".csv")
# print("경로:", path)
# print("이미 있나?", os.path.exists(path))

# # (3) 스냅샷 이름에서 확장자 분리 → 이미지만
# for name in ["snap_001.jpg", "snap_002.png", "memo.txt"]:
#     stem, ext = os.path.splitext(name)
#     if ext in (".jpg", ".png"):
#         print("  이미지:", stem)


# (1) 모듈 전체를 가져와 점(.)으로 쓰기
# from safety_utils import *
# THRESHOLD = 70

# def calc_risk(base, violations, factor=1.0):
#     return (base + violations * 10) * factor

# def get_grade(score):
#     if score >= 90:
#         return "매우위험"
#     elif score >= THRESHOLD:
#         return "위험"
#     elif score >= 50:
#         return "주의"
#     return "정상"

# def format_line(name, score):
#     return f"{name}: {score:.0f}점 ({get_grade(score)})"
# (1) 문자열 → 정수, 실패하면 None
# def to_int(text):
#     try:
#         return int(text)
#     except ValueError:
#         return None

# print(to_int("85"), to_int("8 5"), to_int(""))

# # (2) 평균 : 빈 리스트면 0
# def safe_average(scores):
#     try:
#         return sum(scores) / len(scores)
#     except ZeroDivisionError:
#         return 0

# print(safe_average([70, 80]), safe_average([]))

# # (3) 작업자 조회 : 없는 ID면 "미등록"
# workers = {"W001": "김안전", "W002": "이작업"}
# def find_worker(wid):
#     try:
#         return workers[wid]
#     except KeyError:
#         return "미등록"

# print(find_worker("W001"), find_worker("W009"))

# # (4) 여러 값 변환 : 성공·실패 개수
# raw = ["85", "abc", "42", "", "91"]
# ok, fail = 0, 0
# for r in raw:
#     try:
#         int(r)
#         ok += 1
#     except ValueError:
#         fail += 1
# print(f"성공 {ok}건, 실패 {fail}건")

# 

# import os
# os.makedirs("notes", exist_ok=True)

# # (1) 한글을 cp949로 저장
# with open("notes/cp949_memo.txt", "w", encoding="cp949") as f:
#     f.write("A구역 헬멧 미착용\n")

# # (2) utf-8로 읽으면? → 에러를 잡아 이유 출력
# try:
#     with open("notes/cp949_memo.txt", "r", encoding="utf-8") as f:
#         print(f.read())
# except UnicodeDecodeError:
#     print("utf-8로는 못 읽음 → 저장한 약속표(cp949)와 다르다")

# # (3) 저장한 약속표로 읽어 utf-8로 다시 저장 (통일)
# with open("notes/cp949_memo.txt", "r", encoding="cp949") as f:
#     text = f.read()
# with open("notes/utf8_memo.txt", "w", encoding="utf-8") as f:
#     f.write(text)
# print("utf-8로 변환 저장:", text.strip())

# # (4) 없는 파일이면 빈 리스트
# def read_lines(path):
#     try:
#         with open(path, "r", encoding="utf-8") as f:
#             return f.readlines()
#     except FileNotFoundError:
#         return []

# print(len(read_lines("notes/utf8_memo.txt")), len(read_lines("notes/none.txt")))

# # 
# import csv, os
# os.makedirs("events", exist_ok=True)
# PATH = "events/standard.csv"
# FIELDS = ["발생시각", "위치", "유형", "심각도", "신뢰도", "스냅샷경로"]
# events = [
#     {"발생시각": "2026-12-03 09:05", "위치": "A구역", "유형": "헬멧미착용", "심각도": "상", "신뢰도": 0.92, "스냅샷경로": "snap_001.jpg"},
#     {"발생시각": "2026-12-03 09:40", "위치": "B구역", "유형": "지게차근접", "심각도": "상", "신뢰도": 0.88, "스냅샷경로": "snap_002.jpg"},
#     {"발생시각": "2026-12-03 10:15", "위치": "A구역", "유형": "통로점유", "심각도": "하", "신뢰도": 0.75, "스냅샷경로": "snap_003.jpg"},
#     {"발생시각": "2026-12-03 11:02", "위치": "C구역", "유형": "조끼미착용", "심각도": "중", "신뢰도": 0.81, "스냅샷경로": "snap_004.jpg"},
#     {"발생시각": "2026-12-03 11:30", "위치": "A구역", "유형": "끼임위험접근", "심각도": "상", "신뢰도": 0.95, "스냅샷경로": "snap_005.jpg"},
# ]

# # (1) DictWriter로 저장
# with open(PATH, "w", encoding="utf-8", newline="") as f:
#     writer = csv.DictWriter(f, FIELDS)
#     writer.writeheader()
#     writer.writerows(events)

# # (2) DictReader로 읽어 전체 출력
# with open(PATH, "r", encoding="utf-8") as f:
#     rows = list(csv.DictReader(f))
# for r in rows:
#     print(r["발생시각"][11:], r["위치"], r["유형"], r["심각도"])

# # (3) 심각도 "상"만 / 위치별 건수
# high = [r["유형"] for r in rows if r["심각도"] == "상"]
# print("상 등급:", high)
# counts = {}
# for r in rows:
#     counts[r["위치"]] = counts.get(r["위치"], 0) + 1
# print("위치별:", counts)

# # (4) 신뢰도는 문자열로 읽힌다 → float로 바꿔 평균
# avg = sum([float(r["신뢰도"]) for r in rows]) / len(rows)
# print(f"평균 신뢰도: {avg:.2f}")

# import random
# from datetime import datetime, timedelta
# random.seed(2026)
# ZONES = ["A구역", "B구역", "C구역"]
# TYPES = ["헬멧미착용", "조끼미착용", "위험구역침범", "정상"]
# FIELDS = ["발생시각", "위치", "유형", "점수"]
# start = datetime(2026, 12, 3, 9, 0)

# # (1) 시각 한 건. 유형을 먼저 뽑고 점수 범위를 정한다
# def make_event(t):
#     kind = random.choice(TYPES)
#     if kind == "정상":
#         score = random.randint(0, 40)
#     else:
#         score = random.randint(50, 100)
#     return {
#         "발생시각": t.strftime("%Y-%m-%d %H:%M"),
#         "위치": random.choice(ZONES),
#         "유형": kind,
#         "점수": score,
#     }

# # (2) 직전 시각에서 3~20분씩 더해 n건
# def generate(n, start):
#     events = []
#     t = start
#     for _ in range(n):
#         t = t + timedelta(minutes=random.randint(3, 20))
#         events.append(make_event(t))s
#     return events

# os.makedirs("events", exist_ok=True)
# filename = "sim_" + start.strftime("%Y%m%d") + ".csv"
# path = os.path.join("events", filename)
# made = generate(10, start)

# with open(path, "w", encoding="utf-8", newline="") as f:
#     writer = csv.DictWriter(f, fieldnames=FIELDS)
#     writer.writeheader()
#     writer.writerows(made)

# with open(path, "r", encoding="utf-8") as f:
#     rows = list(csv.DictReader(f))

# print(f"{len(rows)}건 저장 → events/{filename}")
# for r in rows[:3]:
#     print(f"  {r['발생시각']} {r['위치']} {r['유형']} {r['점수']}")
# print(f"마지막 이벤트: {rows[-1]['발생시각']}")
