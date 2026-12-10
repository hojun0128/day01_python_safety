# import json, os
# os.makedirs("events", exist_ok=True)
# events = [
#     {"발생시각": "2026-12-03 09:05", "위치": "A구역", "유형": "헬멧미착용", "심각도": "상", "신뢰도": 0.92, "스냅샷경로": "snap_001.jpg"},
#     {"발생시각": "2026-12-03 09:40", "위치": "B구역", "유형": "지게차근접", "심각도": "상", "신뢰도": 0.88, "스냅샷경로": "snap_002.jpg"},
#     {"발생시각": "2026-12-03 10:15", "위치": "A구역", "유형": "통로점유", "심각도": "하", "신뢰도": 0.75, "스냅샷경로": "snap_003.jpg"},
#     {"발생시각": "2026-12-03 11:02", "위치": "C구역", "유형": "조끼미착용", "심각도": "중", "신뢰도": 0.81, "스냅샷경로": "snap_004.jpg"},
#     {"발생시각": "2026-12-03 11:30", "위치": "A구역", "유형": "끼임위험접근", "심각도": "상", "신뢰도": 0.95, "스냅샷경로": "snap_005.jpg"},
# ]

# # (1) 한글이 보이게, 들여쓰기 2로 저장
# with open("events/today.json", "w", encoding="utf-8") as f:
#     json.dump(events, f, ensure_ascii=False, indent=2)

# # (2) 다시 읽기
# with open("events/today.json", "r", encoding="utf-8") as f:
#     loaded = json.load(f)
# print(type(loaded), len(loaded), "건")

# # (3) 첫 이벤트의 위치·유형, 마지막 이벤트 신뢰도와 자료형
# print(loaded[0]["위치"], loaded[0]["유형"])
# print(loaded[-1]["신뢰도"], type(loaded[-1]["신뢰도"]))

# # (4) 하루 묶음으로 저장 : {"date", "count", "events"}
# day = {"date": "2026-12-03", "count": len(loaded), "events": loaded}
# with open("events/day_20261203.json", "w", encoding="utf-8") as f:
#     json.dump(day, f, ensure_ascii=False, indent=2)
# print("저장:", list(day.keys()))

# import json
# with open("data/config.json", "r", encoding="utf-8") as f:
#     config = json.load(f)
# print("현장:", config["site"])

# # (1) 구역별 이름·위험도·카메라 수
# for zone, info in config["zones"].items():
#     print(f"{zone} {info['name']} 위험도 {info['risk']} 카메라 {len(info['cameras'])}대")

# # (2) 위험도 "상" 구역의 카메라 모으기
# cams = []
# for zone, info in config["zones"].items():
#     if info["risk"] == "상":
#         cams = cams + info["cameras"]
# print("상 구역 카메라:", cams)

# # (3) 이벤트 신뢰도를 구역 기준과 비교
# events = [("A구역", 0.78), ("B구역", 0.78), ("D구역", 0.90), ("E구역", 0.95)]
# for zone, conf in events:
#     info = config["zones"].get(zone)
#     if info is None:
#         print(f"{zone}: 설정 없음")
#     elif conf >= info["min_confidence"]:
#         print(f"{zone} {conf}: 경보")
#     else:
#         print(f"{zone} {conf}: 보류 (기준 {info['min_confidence']})")

# # (4) 알림 받을 사람
# print("알림:", ", ".join(config["notify"]))



# import csv
# import json
# import os

# os.makedirs("events", exist_ok=True)

# # (1) CSV → 딕셔너리 리스트 → JSON
# # 신뢰도는 문자열에서 숫자(float)로 변환

# with open("events/standard.csv", "r", encoding="utf-8-sig") as f:
#     rows = list(csv.DictReader(f))

# for r in rows:
#     r["신뢰도"] = float(r["신뢰도"])

# with open("events/standard_events.json", "w", encoding="utf-8") as f:
#     json.dump(rows, f, ensure_ascii=False, indent=2)


# # (2) JSON → CSV (다시 표로)

# with open("events/standard_events.json", "r", encoding="utf-8") as f:
#     data = json.load(f)

# with open("events/back_to.csv", "w", encoding="utf-8-sig", newline="") as f:
#     writer = csv.DictWriter(f, fieldnames=data[0].keys())
#     writer.writeheader()
#     writer.writerows(data)


# # (3) 비교 : 건수, 첫 행, 신뢰도 자료형

# with open("events/back_to.csv", "r", encoding="utf-8-sig") as f:
#     back = list(csv.DictReader(f))

# print("CSV", len(rows), "→ JSON", len(data), "→ CSV", len(back))

# print("첫 행 같은가?", back[0]["발생시각"] == rows[0]["발생시각"])

# print(
#     "신뢰도 자료형: JSON",
#     type(data[0]["신뢰도"]),
#     "/ CSV",
#     type(back[0]["신뢰도"])
# )


# # (4) 파일 크기 비교 (바이트)

# print(
#     "크기: CSV",
#     os.path.getsize("events/standard.csv"),
#     "/ JSON",
#     os.path.getsize("events/standard_events.json")
# )
# (1) 로그 한 줄 → 이벤트 딕셔너리
# def parse_line(line):
#     parts = line.split()
#     return {"발생시각": parts[0], "수준": parts[2], "위치": parts[3],
#             "유형": parts[4], "신뢰도": float(parts[5])}

# print(parse_line("2026-12-03 09:05:12 WARN A구역 헬멧미착용 0.91\n"))

# # (2) 여러 줄 → 리스트
# lines = ["2026-12-03 09:05:12 WARN A구역 헬멧미착용 0.91",
#          "2026-12-03 09:20:44 INFO B구역 정상 0.99",
#          "2026-12-03 09:33:05 WARN C구역 조끼미착용 0.72"]
# events = [parse_line(l) for l in lines]
# print(len(events), "건")

# # (3) WARN만 "시각 구역 유형"
# for e in events:
#     if e["수준"] == "WARN":
#         print(e["발생시각"], e["위치"], e["유형"])

# # (4) 출입 기록 한 줄 (쉼표 구분) → 딕셔너리
# def parse_access(line):
#     t, wid, zone, direction, helmet, vest = line.split(",")
#     return {"시각": t, "사번": wid, "구역": zone, "방향": direction,
#             "PPE": helmet == "Y" and vest == "Y"}

# print(parse_access("08:10,W004,B구역,IN,Y,N"))
# with open("data/control_log_96_261210_Question.txt", "r", encoding="utf-8") as f:
#     lines = f.readlines()

# # CASE A : WARN 줄
# warn = [l.strip() for l in lines if "WARN" in l]
# print("A) WARN", len(warn), "줄")

# # CASE B : 특정 유형 (지게차근접) - 시각과 구역만
# forklift = [l for l in lines if "지게차근접" in l]
# print("B) 지게차근접", len(forklift), "줄")
# for l in forklift:
#     print("  ", l.split()[0], l.split()[3])

# # CASE C : D구역 (칸이 4개 이상인 줄만 보고 판단)
# d_zone = []
# for l in lines:
#     p = l.split()
#     if len(p) >= 4 and p[3] == "D구역":
#         d_zone.append(l.strip())
# print("C) D구역", len(d_zone), "줄")

# # CASE D : 날짜로 시작하는 ERROR 줄 → "시각 구역"
# err = [l for l in lines if len(l.split()) >= 2 and " ERROR " in l]
# for l in err:
#     print("D) 장비 오류:", l.split()[1], l.split()[3])

# def parse_line(line):
#     parts = line.strip().split()

#     if len(parts) < 6:
#         raise ValueError("데이터 형식 오류")

#     return {
#         "발생시각": parts[0] + " " + parts[1],
#         "수준": parts[2],
#         "위치": parts[3],
#         "유형": parts[4],
#         "신뢰도": float(parts[5])
#     }



# def parse_file(path):
#     events, bad = [], []
#     num = 0

#     with open(path, "r", encoding="utf-8") as f:
#         for line in f:
#             num += 1

#             # 빈 줄과 #으로 시작하는 주석 줄 제외
#             if not line.strip() or line.startswith("#"):
#                 continue

#             try:
#                 events.append(parse_line(line))

#             except (ValueError, IndexError):
#                 bad.append(num)

#     return events, bad



# events, bad = parse_file(
#     "data/control_log_96_261210_Question.txt"
# )

# print("처리", len(events), "건 / 깨진 줄 번호:", bad)



# levels = {}

# for e in events:
#     levels[e["수준"]] = levels.get(e["수준"], 0) + 1

# print("수준별:", levels)



# rate = len(events) / (len(events) + len(bad)) * 100

# print(f"처리율: {rate:.0f}%")


# from datetime import datetime

# FMT = "%Y-%m-%d %H:%M:%S"

# def parse_line(line):
#     parts = line.strip().split()
#     return {
#         "발생시각": parts[0] + " " + parts[1],
#         "수준": parts[2],
#         "위치": parts[3],
#         "유형": parts[4],
#         "신뢰도": float(parts[5])
#     }

# events = []

# with open("data/control_log_96_261210_Question.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         try:
#             events.append(parse_line(line))
#         except (IndexError, ValueError):
#             continue

# # (1) 문자열 시각 → datetime
# for e in events:
#     e["dt"] = datetime.strptime(e["발생시각"], FMT)

# warns = [e for e in events if e["수준"] == "WARN"]

# # (2) 09:00~10:00 WARN 개수
# start, end = datetime(2026, 12, 3, 9, 0), datetime(2026, 12, 3, 10, 0)
# n = 0

# for e in warns:
#     if start <= e["dt"] < end:
#         n += 1

# print("09시대 WARN:", n, "건")

# # (3) 시간대별 WARN
# by_hour = {}

# for e in warns:
#     h = e["dt"].hour
#     by_hour[h] = by_hour.get(h, 0) + 1

# print("시간대별:", by_hour)

# # (4) WARN 사이 가장 긴 공백
# longest, at = 0, None

# for i in range(1, len(warns)):
#     gap = (warns[i]["dt"] - warns[i - 1]["dt"]).total_seconds() / 60

#     if gap > longest:
#         longest = gap
#         at = warns[i - 1]["dt"]

# print(f"가장 긴 공백: {longest:.0f}분 ({at.strftime('%H:%M')} 이후)")


# import json
# import os
# from datetime import datetime

# FMT = "%Y-%m-%d %H:%M:%S"

# def parse_line(line):
#     parts = line.strip().split()
#     return {
#         "발생시각": parts[0] + " " + parts[1],
#         "수준": parts[2],
#         "위치": parts[3],
#         "유형": parts[4],
#         "신뢰도": float(parts[5])
#     }


# def parse_file(path):
#     events, bad = [], []

#     with open(path, "r", encoding="utf-8") as f:
#         for line in f:
#             if not line.strip() or line.startswith("#"):
#                 continue

#             try:
#                 events.append(parse_line(line))
#             except (IndexError, ValueError):
#                 bad.append(line)

#     return events, len(bad)


# def count_by(events, key):
#     result = {}

#     for e in events:
#         value = e[key]
#         result[value] = result.get(value, 0) + 1

#     return result


# def summarize(events, bad):
#     warns = [e for e in events if e["수준"] == "WARN"]

#     zone_count = count_by(warns, "위치")
#     type_count = count_by(warns, "유형")

#     avg = round(sum([e["신뢰도"] for e in warns]) / len(warns), 2)

#     errors = []

#     for e in events:
#         if e["수준"] == "ERROR":
#             dt = datetime.strptime(e["발생시각"], FMT)
#             errors.append(dt.strftime("%H:%M") + " " + e["위치"])

#     summary = {
#         "처리": len(events),
#         "깨진줄": bad,
#         "WARN": len(warns),
#         "구역별": zone_count,
#         "유형별": type_count,
#         "평균신뢰도": avg,
#         "장비오류": errors
#     }

#     return summary


# events, bad = parse_file("data/control_log_96_261210_Question.txt")

# summary = summarize(events, bad)

# print(json.dumps(summary, ensure_ascii=False, indent=2))

# os.makedirs("reports", exist_ok=True)

# with open("reports/log_summary_20261203.json", "w", encoding="utf-8") as f:
#     json.dump(summary, f, ensure_ascii=False, indent=2)

# print("JSON 저장 완료!")

# import csv
# import json
# import os


# def load_config(path):
#     with open(path, "r", encoding="utf-8") as f:
#         config = json.load(f)

#     return config


# def load_events(path):
#     events = []

#     with open(path, "r", encoding="utf-8-sig") as f:
#         reader = csv.DictReader(f)

#         for e in reader:
#             e["confidence"] = float(e["confidence"])
#             events.append(e)

#     return events


# def decide(event, config):
#     zones = config.get("zones", config.get("구역별", config))

#     zone = event["zone"]

#     if zone not in zones:
#         return "설정없음"

#     setting = zones[zone]

#     if event["confidence"] < float(setting["min_confidence"]):
#         return "보류"

#     if setting["risk"] == "상" and event["severity"] == "상":
#         return "즉시경보"

#     return "기록"


# def run(events, config):
#     counts = {
#         "즉시경보": 0,
#         "보류": 0,
#         "기록": 0,
#         "설정없음": 0
#     }

#     for e in events:
#         e["판정"] = decide(e, config)
#         counts[e["판정"]] += 1

#     return counts


# config = load_config("data/config.json")

# event_path = "data/standard_events.csv"

# if not os.path.exists(event_path):
#     event_path = "data/standard_events_94_261210_Question_1.csv"

# events = load_events(event_path)

# before = run(events, config)

# for e in events:
#     e["판정_전"] = e.pop("판정")


# zones = config.get("zones", config.get("구역별", config))

# zones["A구역"]["min_confidence"] = 0.7
# zones["D구역"]["min_confidence"] = 0.75

# after = run(events, config)

# for e in events:
#     e["판정_후"] = e.pop("판정")


# print("기준 변경 전:", before)
# print("기준 변경 후:", after)

# for key in before:
#     print(f"{key}: {before[key]}건 → {after[key]}건")


# os.makedirs("events", exist_ok=True)

# with open("events/decisions.csv", "w", newline="", encoding="utf-8-sig") as f:
#     writer = csv.DictWriter(f, fieldnames=list(events[0].keys()))
#     writer.writeheader()
#     writer.writerows(events)

# print("판정 결과 저장 완료!")


# import csv, json, os

# CONFIG = "data/config.json"
# EVENTS = "data/standard_events_94_261210_Question_1.csv"


# def load_config(path):
#    with open(path, "r", encoding="utf-8-sig") as f:
#        config = json.load(f)

#    return config


# def load_events(path):
#    events = []

#    with open(path, "r", encoding="utf-8-sig") as f:
#        reader = csv.DictReader(f)

#        if reader.fieldnames is None:
#            raise ValueError("CSV 파일에 열 제목이 없습니다.")

#        reader.fieldnames = [name.strip() for name in reader.fieldnames]

#        zone_col = None
#        confidence_col = None
#        severity_col = None

#        for name in reader.fieldnames:
#            if name in ["위치", "구역", "zone", "Zone"]:
#                zone_col = name
#            elif name in ["신뢰도", "confidence", "Confidence"]:
#                confidence_col = name
#            elif name in ["심각도", "severity", "Severity"]:
#                severity_col = name

#        if zone_col is None or confidence_col is None or severity_col is None:
#            raise ValueError(f"CSV 열 이름을 확인하세요: {reader.fieldnames}")

#        for e in reader:
#            e["_zone"] = e[zone_col].strip()
#            e["_confidence"] = float(e[confidence_col])
#            e["_severity"] = e[severity_col].strip()

#            events.append(e)

#    return events


# def decide(event, config):
#    zones = config["zones"]
#    zone = event["_zone"]

#    if zone not in zones:
#        return "설정없음"

#    setting = zones[zone]

#    if event["_confidence"] < float(setting["min_confidence"]):
#        return "보류"

#    if setting["risk"] == "상" and event["_severity"] == "상":
#        return "즉시경보"

#    return "기록"


# def run(events, config):
#    counts = {
#        "즉시경보": 0,
#        "보류": 0,
#        "기록": 0,
#        "설정없음": 0
#    }

#    for e in events:
#        e["판정"] = decide(e, config)
#        counts[e["판정"]] += 1

#    return counts


# config = load_config(CONFIG)
# events = load_events(EVENTS)

# before = run(events, config)

# for e in events:
#    e["판정_전"] = e["판정"]

# zones = config["zones"]

# zones["A구역"]["min_confidence"] = 0.7
# zones["D구역"]["min_confidence"] = 0.75

# after = run(events, config)

# for e in events:
#    e["판정_후"] = e["판정"]

# print("기준 변경 전:", before)
# print("기준 변경 후:", after)

# for key in before:
#    print(f"{key}: {before[key]}건 → {after[key]}건")

# os.makedirs("events", exist_ok=True)

# save_events = []

# for e in events:
#    row = {}

#    for key, value in e.items():
#        if not key.startswith("_") and key not in ["판정", "판정_전", "판정_후"]:
#            row[key] = value

#    row["판정"] = e["판정_후"]
#    save_events.append(row)

# if save_events:
#    with open("events/decisions.csv", "w", newline="", encoding="utf-8-sig") as f:
#        writer = csv.DictWriter(f, fieldnames=list(save_events[0].keys()))
#        writer.writeheader()
#        writer.writerows(save_events)

# print("판정 결과 저장 완료!")

# 기준을 낮추면 보류되던 이벤트가 즉시경보나 기록으로 바뀔 수 있다.
# 하지만 실제 위험이 아닌 상황까지 경보하는 오탐이 증가할 수 있다.


import csv, json, os
from datetime import datetime

ACCESS = "data/access_log.csv"
CONFIG = "data/config.json"


def to_time(text):
    return datetime.strptime("2026-12-03 " + text, "%Y-%m-%d %H:%M")


def calc_stays(rows):
    inside = {}
    stays = []

    for row in rows:
        key = (row["사번"], row["구역"])

        if row["방향"] == "IN":
            inside[key] = to_time(row["시각"])
        elif row["방향"] == "OUT" and key in inside:
            entered = inside.pop(key)
            left = to_time(row["시각"])
            minutes = (left - entered).total_seconds() // 60
            stays.append({
                "사번": row["사번"],
                "구역": row["구역"],
                "입장": entered,
                "퇴장": left,
                "분": int(minutes),
            })

    missing = []
    for (worker_id, zone), entered in inside.items():
        missing.append({
            "사번": worker_id,
            "구역": zone,
            "입장": entered.strftime("%H:%M"),
        })

    return stays, missing


access = ACCESS
if not os.path.exists(access):
    access = "data/access_log_101_261210_Question.csv"

with open(CONFIG, "r", encoding="utf-8") as f:
    config = json.load(f)

with open(access, "r", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

stays, missing = calc_stays(rows)

over = 0
for stay in stays:
    limit = config["zones"][stay["구역"]]["max_stay_min"]
    if stay["분"] > limit:
        over += 1
        entered = stay["입장"].strftime("%H:%M")
        left = stay["퇴장"].strftime("%H:%M")
        print(f"{stay['사번']} {stay['구역']} {entered}~{left} {stay['분']}분  ← 초과 (기준 {limit}분)")

print(f"체류 초과: {over} 건")
print("퇴장 기록 없음:", missing)
