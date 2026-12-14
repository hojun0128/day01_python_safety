# import csv


# def load_access(path):
#     # 출입 CSV를 열어서 한 줄씩 딕셔너리로 만든다
#     with open(path, "r", encoding="utf-8") as f:
#         return list(csv.DictReader(f))


# def count_entries_by_zone(rows):
#     # 구역 이름 → 입장 횟수
#     counts = {}

#     for row in rows:
#         # 퇴장은 입장 건수가 아니다
#         if row.get("방향") != "IN":
#             continue

#         zone = row.get("구역")
#         # 구역 칸이 비어 있으면 셀 수 없다
#         if not zone:
#             continue

#         # 처음 보는 구역은 0에서 시작하고 1을 더한다
#         counts[zone] = counts.get(zone, 0) + 1

#     # 입장 줄이 하나도 없으면 1위를 고를 수 없다
#     if not counts:
#         return counts, None

#     # 횟수가 가장 큰 구역 이름을 고른다
#     top = max(counts, key=counts.get)
#     return counts, top


# # 문제 파일 이름은 access_log.csv 인데, 폴더에는 아래 이름으로 들어 있다
# rows = load_access("data/access_log_101_261210_Question.csv")
# counts, top = count_entries_by_zone(rows)
# print("구역별 입장:", counts)
# print("가장 붐빈 구역:", top)


# def parse_line(line):
#     # 앞뒤 공백을 지우고 칸 단위로 나눈다
#     parts = line.strip().split()
#     return {
#         "발생시각": parts[0] + " " + parts[1],  # 날짜와 시각을 한 칸으로 붙인다
#         "수준": parts[2],
#         "위치": parts[3],
#         "유형": parts[4],
#         "신뢰도": float(parts[5]),  # 글자를 소수로 바꾼다. N/A면 여기서 실패한다
#     }


# def filter_events(events, level="WARN", zone=None, min_conf=None):
#     # 조건에 남은 이벤트만 담을 리스트
#     result = []

#     for event in events:
#         # 수준이 다르면 이번 이벤트는 버린다
#         if event["수준"] != level:
#             continue
#         # 구역을 지정했는데 그 구역이 아니면 버린다
#         if zone is not None and event["위치"] != zone:
#             continue
#         # 기준보다 낮은 신뢰도는 버린다. 같은 값은 남긴다
#         if min_conf is not None and event["신뢰도"] < min_conf:
#             continue
#         result.append(event)

#     return result


# events = []
# # 문제 이름은 control_log.txt 인데, 폴더에는 아래 이름으로 들어 있다
# with open("data/control_log_96_261210_Question.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         try:
#             events.append(parse_line(line))
#         except (IndexError, ValueError):
#             # 빈 줄, 주석, 칸이 부족한 줄, 신뢰도가 숫자가 아닌 줄은 건너뛴다
#             continue

# print("WARN 전체:", len(filter_events(events)))
# print("A구역 WARN:", len(filter_events(events, zone="A구역")))
# print("신뢰도 0.9 이상:", [e["발생시각"][11:16] for e in filter_events(events, min_conf=0.9)])
# print("ERROR:", len(filter_events(events, level="ERROR")))


# 요구사항 : 신뢰도 0.7 이상만 알림, fire·smoke = critical / 나머지 warning,
#           표준 라이브러리만, timestamp는 ISO 형식, 필수 키가 없으면 None
# 5단계 : 시그니처 → 의존성 → 핵심 로직(경계값 0.7, 0.699) → 적합성(도메인) → 예외(엣지)

# 받은 코드
# import pandas as pd
#
# def make_alert(d: dict):
#     if d["confidence"] > 0.7:
#         return None
#     levels = {"fire": "critical"}
#     return {"message": f"{d['label']} 감지 ({d['confidence'] * 100:.0f}%)",
#             "level": levels.get(d["label"], "warning"),
#             "timestamp": datetime.now().isoformat(timespec="seconds")}

# 찾은 문제 : 5단계 순서
# 1) 시그니처: def make_alert(d: dict) 는 항상 딕셔너리를 받는 것처럼만 적혀 있다.
#    None을 돌려줄 수 있는데 반환 타입이 없고, 이름 d만으로는 label·confidence가 필수인지 안 보인다.
# 2) 의존성: pandas는 표준 라이브러리가 아니고 쓰지도 않는다. datetime은 쓰면서 import가 없어 NameError가 난다.
# 3) 핵심 로직: confidence > 0.7 이면 None이라 비교가 반대다.
#    0.9는 알림이 안 나가고, 0.699는 알림이 나간다. 0.7은 > 에 안 걸려 우연히 알림이 된다.
#    0.7 미만일 때만 None이어야 한다.
# 4) 적합성: critical은 fire만 있다. 불·연기 도메인에서는 smoke도 critical인데 warning이 된다.
# 5) 예외: label이나 confidence가 없으면 d["label"]에서 KeyError가 난다. 필수 키가 없으면 None이어야 한다.

# 수정 요청 (4원칙)
# 위치: make_alert. 메시지 문장과 ISO 시각 형식은 유지한다.
# 현상: 높은 신뢰도는 알림이 없고, smoke는 warning이며, 키가 없으면 죽는다. pandas와 datetime import도 어긋난다.
# 원인: 반환 타입이 없고, 부등호가 뒤집혀 있고, levels에 smoke가 없고, 키를 바로 꺼낸다.
# 완료: 0.7은 critical, 0.699는 None, smoke 0.9는 critical, person 0.95는 warning, label이 없으면 None.

# import json
# from datetime import datetime


# def make_alert(event: dict) -> dict | None:
#     # 필수 키가 없으면 알림을 만들지 않는다
#     if "label" not in event or "confidence" not in event:
#         return None
#     # 0.7보다 낮으면 알림 없음. 0.7은 포함한다
#     if event["confidence"] < 0.7:
#         return None
#     # fire와 smoke만 critical, 나머지는 warning
#     levels = {"fire": "critical", "smoke": "critical"}
#     return {
#         "message": f"{event['label']} 감지 ({event['confidence'] * 100:.0f}%)",
#         "level": levels.get(event["label"], "warning"),
#         "timestamp": datetime.now().isoformat(timespec="seconds"),
#     }


# # 테스트 : 고친 뒤 아래 결과가 요구사항과 맞는지 확인
# tests = [{"label": "fire", "confidence": 0.7}, {"label": "fire", "confidence": 0.699},
#          {"label": "smoke", "confidence": 0.9}, {"label": "person", "confidence": 0.95},
#          {"confidence": 0.9}]

# for item in tests:
#     print(item, "→", make_alert(item))


# # 실습 106: 관제 로그를 읽고 WARN 요약을 만든다
# def parse_line(line):
#     # 앞뒤 공백을 지우고 칸 단위로 나눈다
#     parts = line.strip().split()
#     return {
#         "발생시각": parts[0] + " " + parts[1],  # 날짜와 시각을 한 칸으로 붙인다
#         "수준": parts[2],
#         "위치": parts[3],
#         "유형": parts[4],
#         "신뢰도": float(parts[5]),  # 숫자가 아니면 여기서 실패해 깨진 줄이 된다
#     }


# def parse_file(path):
#     # 정상 이벤트와 깨진 줄 수를 따로 쌓는다
#     events, bad = [], 0
#     # 한글이 깨지지 않게 utf-8로 연다
#     with open(path, "r", encoding="utf-8") as f:
#         for line in f:
#             # 빈 줄과 # 주석은 로그가 아니므로 깨진 줄에 넣지 않는다
#             if not line.strip() or line.startswith("#"):
#                 continue
#             try:
#                 # 칸이 6개이고 신뢰도가 숫자인 줄만 남긴다
#                 events.append(parse_line(line))
#             except (IndexError, ValueError):
#                 # 칸 부족이거나 신뢰도가 N/A이면 깨진 줄이다
#                 bad += 1
#     return events, bad


# def count_by(events, key):
#     # 같은 키의 개수를 센다
#     counts = {}
#     for e in events:
#         # 처음 보는 값은 0에서 시작하고 1을 더한다
#         counts[e[key]] = counts.get(e[key], 0) + 1
#     return counts


# def summarize(events, bad):
#     # 평균과 유형 집계는 WARN만 대상으로 한다
#     warns = [e for e in events if e["수준"] == "WARN"]
#     # 분모는 WARN 수다. 전체 이벤트로 나누면 평균이 내려간다
#     avg = sum([e["신뢰도"] for e in warns]) / len(warns)
#     return {"처리": len(events), "깨진줄": bad, "WARN": len(warns),
#             "구역별": count_by(warns, "위치"),
#             # 유형별은 구역(위치)가 아니라 위반 종류로 센다
#             "유형별": count_by(warns, "유형"),
#             "평균신뢰도": round(avg, 2)}


# # 문제 이름은 control_log.txt 이고, 폴더에는 아래 파일로 들어 있다
# events, bad = parse_file("control_log_106_261211_Question.txt")
# print(json.dumps(summarize(events, bad), ensure_ascii=False))


# # 실습 107: 위반 시각을 시 단위로 세고, 가장 많은 시를 고른다

# # 기능 후보 [A] 작업자별 총 체류 시간 [B] 시간대별 위반 건수 [C] 위반 2건 이상 작업자 CSV 내보내기
# # 1) prompt_log.md에 5요소 프롬프트  2) 의사코드 검토  3) 코드 받기  4) 줄마다 내 말로 주석
# # 5) 검증 5단계 체크와 테스트  6) 리포트·보고에 반영  7) commit·push
# # 아래 [10일차 추가] 자리에 새 함수를 넣으세요
# import csv, json, os
# from datetime import datetime, timedelta

# def load_json(path):
#     with open(path, "r", encoding="utf-8") as f:
#         return json.load(f)

# def load_access(path):
#     with open(path, "r", encoding="utf-8") as f:
#         return list(csv.DictReader(f))

# def to_time(hhmm):
#     return datetime.strptime("2026-12-03 " + hhmm, "%Y-%m-%d %H:%M")

# def check_entry(row, workers):
#     """입장 한 건의 위반 유형 리스트"""
#     info = workers.get(row["사번"])
#     if info is None:
#         return ["미등록"]
#     found = []
#     if row["구역"] not in info["허가구역"]:
#         found.append("미허가구역")
#     if not info["안전교육"]:
#         found.append("교육미이수")
#     if row["헬멧"] != "Y" or row["조끼"] != "Y":
#         found.append("PPE미착용")
#     return found

# def check_stays(rows, config):
#     """체류초과·퇴장누락 위반 리스트 (시각, 사번, 구역, 유형)"""
#     inside, found = {}, []
#     for r in rows:
#         key = (r["사번"], r["구역"])
#         if r["방향"] == "IN":
#             inside[key] = r["시각"]
#         elif key in inside:
#             t_in = inside.pop(key)
#             minutes = (to_time(r["시각"]) - to_time(t_in)).total_seconds() / 60
#             if minutes > config["zones"][r["구역"]]["max_stay_min"]:
#                 found.append((t_in, r["사번"], r["구역"], "체류초과"))
#     for key, t_in in inside.items():
#         found.append((t_in, key[0], key[1], "퇴장누락"))
#     return found

# def analyze(rows, workers, config):
#     found = []
#     for r in rows:
#         if r["방향"] == "IN":
#             for kind in check_entry(r, workers):
#                 found.append((r["시각"], r["사번"], r["구역"], kind))
#     found = found + check_stays(rows, config)
#     result = []
#     for t, wid, zone, kind in sorted(found):
#         name = workers.get(wid, {}).get("이름", "미등록자")
#         result.append({"시각": t, "사번": wid, "이름": name, "구역": zone, "유형": kind})
#     return result

# def count_by(items, key):
#     counts = {}
#     for it in items:
#         counts[it[key]] = counts.get(it[key], 0) + 1
#     return counts

# def make_report(rows, violations):
#     by_kind = count_by(violations, "유형")
#     by_name = count_by(violations, "이름")
#     top_kind = sorted(by_kind.items(), key=lambda kv: kv[1], reverse=True)[0]
#     top_zone = sorted(count_by([v for v in violations if v["유형"] == top_kind[0]], "구역").items(),
#                       key=lambda kv: kv[1], reverse=True)[0][0]
#     repeat = [n for n, c in by_name.items() if c >= 3]
#     entries = len([r for r in rows if r["방향"] == "IN"])
#     lines = [f"오늘 입장 {entries}건에서 위반 {len(violations)}건이 확인되었습니다.",
#              f"가장 많은 위반은 {top_kind[0]}({top_kind[1]}건)이며 {top_zone}에서 가장 많았습니다.",
#              f"위반 3건 이상 작업자({', '.join(repeat)})는 면담과 교육이 필요합니다."]
#     return {"date": "2026-12-03", "입장": entries, "위반": len(violations),
#             "유형별": by_kind, "작업자별": by_name, "구역별": count_by(violations, "구역"),
#             "보고": lines, "상세": violations}

# # ===== [10일차 추가] =====

# # ===== [10일차 추가 끝] =====

# # # 이 폴더에는 data가 없다. 출입 파일은 access_analyzer 쪽에 있다
# # data_dir = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "access_analyzer", "data"))
# # workers = load_json(os.path.join(data_dir, "workers.json"))
# # config = load_json(os.path.join(data_dir, "config.json"))
# # rows = load_access(os.path.join(data_dir, "access_log.csv"))
# # violations = analyze(rows, workers, config)
# # report = make_report(rows, violations)
# # folder = os.path.join("safety_note", "day09")
# # os.makedirs(folder, exist_ok=True)
# # with open(os.path.join(folder, "access_report_20261203.json"), "w", encoding="utf-8") as f:
# #     json.dump(report, f, ensure_ascii=False, indent=2)
# # print("유형별:", report["유형별"])
# # print("작업자별:", report["작업자별"])
# # print("구역별:", report["구역별"])
# # for v in violations[:5]:
# #     print(" ", v["시각"], v["이름"], v["구역"], v["유형"])
# # print("  ... 총", len(violations), "건")
# # print("[관리자 보고]")
# # for line in report["보고"]:
# #     print(" ", line)


# # ===== AI로 만든 코드 - 줄마다 내 말로 주석 =====
# def load_certs(path):
#     # 교육 이수 표를 연다. 한글 이름이 깨지지 않게 utf-8로 읽는다
#     with open(path, "r", encoding="utf-8") as f:
#         # 한 사람·한 교육을 딕셔너리로 만든다
#         return list(csv.DictReader(f))


# def judge_cert(row, today):
#     # 이수일 글자를 날짜로 바꾼다
#     done = datetime.strptime(row["이수일"], "%Y-%m-%d").date()
#     # 만료일은 이수일에 유효일수를 더한 날이다
#     expire = done + timedelta(days=int(row["유효일수"]))
#     # 오늘보다 만료일이 이르면 남은 일수는 음수다
#     left = (expire - today).days
#     # 음수는 만료, 0일부터 30일까지는 임박, 그 밖은 정상
#     if left < 0:
#         status = "만료"
#     elif left <= 30:
#         status = "임박"
#     else:
#         status = "정상"
#     # 판정을 원래 행에 붙여 돌려준다
#     judged = dict(row)
#     judged["만료일"] = expire.isoformat()
#     judged["남은일수"] = left
#     judged["상태"] = status
#     return judged


# def count_status(rows):
#     # 출력 예와 같은 순서로 0부터 센다
#     counts = {"만료": 0, "임박": 0, "정상": 0}
#     for row in rows:
#         # 그 상태 칸에 1을 더한다
#         counts[row["상태"]] += 1
#     return counts


# def save_alert_csv(rows, path):
#     # 조치가 필요한 교육만 표로 남긴다
#     fields = ["사번", "이름", "교육명", "만료일", "남은일수", "상태"]
#     with open(path, "w", encoding="utf-8", newline="") as f:
#         # 없는 칸은 빼고 헤더와 행을 쓴다
#         writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
#         writer.writeheader()
#         writer.writerows(rows)


# def notice_line(row):
#     # 만료는 며칠 지났는지, 임박은 며칠 남았는지를 문장으로 만든다
#     if row["남은일수"] < 0:
#         detail = f"{-row['남은일수']}일 지남 → 해당 작업 투입 금지"
#     else:
#         detail = f"{row['남은일수']}일 남음 → 만료 전 재이수"
#     return f"- {row['이름']}({row['사번']}) {row['교육명']} : {detail}"


# def save_notice(rows, path, today):
#     # 게시판에 붙일 알림문. 첫 줄은 기준일이다
#     lines = [f"[교육·자격 만료 알림] {today.isoformat()} 기준"]
#     for row in rows:
#         # 남은 일수가 적은 순으로 이미 정렬돼 있다
#         lines.append(notice_line(row))
#     with open(path, "w", encoding="utf-8") as f:
#         f.write("\n".join(lines) + "\n")


# def show_certs(rows):
#     # 화면에는 정상까지 포함해 남은 일수가 적은 순으로 보여 준다
#     for row in rows:
#         print(f"{row['상태']} {row['이름']} {row['교육명']} 만료일 {row['만료일']} 남은 {row['남은일수']} 일")


# # 문제 이름은 data/certs.csv 이고, 폴더에는 아래 파일로 들어 있다
# today = datetime.strptime("2026-12-11", "%Y-%m-%d").date()
# certs = [judge_cert(row, today) for row in load_certs("certs_109_261211_Question_2.csv")]
# # 만료가 오래된 사람부터 나오게 남은 일수로 정렬한다
# certs.sort(key=lambda row: row["남은일수"])
# show_certs(certs)
# status_counts = count_status(certs)
# print("상태별:", status_counts)
# # 정상은 저장하지 않는다. 만료와 임박만 조치 대상이다
# alerts = [row for row in certs if row["상태"] != "정상"]
# os.makedirs("alerts", exist_ok=True)
# save_alert_csv(alerts, os.path.join("alerts", "cert_alerts.csv"))
# save_notice(alerts, os.path.join("alerts", "notice_20261211.txt"), today)
# print(f"저장: alerts/cert_alerts.csv {len(alerts)} 건 / alerts/notice_20261211.txt")
# print(f"[교육·자격 만료 알림] {today.isoformat()} 기준")
# for alert in alerts:
#     print(notice_line(alert))
# # ===== AI 코드 끝 =====ㅎ