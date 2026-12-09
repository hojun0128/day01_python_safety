# def show_header():
#     print("=" * 16 + " 안전관제 시스템 v1.0 " + "=" * 16)

# #____

# # (2) 매개변수 1개 : 작업자 인사
# def greet_worker(name):
#     print(f"{name}님, 오늘도 안전한 하루 되세요")

# greet_worker("김안전")
# greet_worker("이안전")

# # (3) 숫자를 받는 함수
# def show_score(score):
#     print(f"현재 위험 점수: {score}점")

# show_score(45)
# show_score(82)

# # (4) 매개변수 3개 : 이벤트 로그
# def log_event(time, camera, event):
#     print(f"[{time}] {camera} : {event}")

# log_event("10:20", "CAM01", "위험구역침범")
# log_event("10:20", "CAM01", "위험구역침범")
# (1) 계산해서 출력
# def calc_risk(base, violations, factor):
#     score = base + violations * 10
#     print(f"최종 위험 점수: {score}")

# calc_risk(20, 2, 1.5)

# # (2) 계산 과정까지 출력
# def calc_risk_detail(base, violations, factor):
#     penalty = violations * 10
#     before = base + penalty
#     final = before * factor
#     print(f"기본 점수: {base}")
#     print(f"PPE 위반: {violations}건 × 10점 = {penalty}")
#     print(f"가중 전 점수: {base} + {penalty} = {before}")
#     print(f"최종 위험 점수: {before} × {factor} = {final}")

# calc_risk_detail(20, 2, 1.5)

# # (3) 보호구별 점수 : 헬멧 30, 조끼 20, 마스크 10 (미착용일 때)
# def ppe_penalty(helmet, vest, mask):
#     total = 0
#     if not helmet:
#         total += 30
#     if vest:
#         total += 20
#     if not mask:
#         total += 10
#     print(f"보호구 위반 점수: {total}점")

# ppe_penalty(True, False, False)

# (1) 숫자 반환
# def add_risk(base, violations):
#     return base + violations * 10

# # (2) 문자열 반환 : 90 매우위험 / 70 위험 / 50 주의 / 30 관심 / 정상
# def get_grade(score):
#     if score >= 90:
#         return "매우위험"
#     elif score >= 70:
#         return "위험"
#     elif score >= 50:
#         return "주의"
#     elif score >= 30:
#         return "관심"
#     return "정상"

# # (3) True/False 반환
# def is_dangerous(score):
#     return score >= 70

# # (4) 함수 결과를 다른 함수에 넘기기
# total = add_risk(40, 3)
# grade = get_grade(total)
# print(f"점수 {total} → {grade}, 위험? {is_dangerous(total)}")
# print(f"점수 25 → {get_grade(25)}, 위험? {is_dangerous(25)}")

# (1) 제목을 = 로 감싼 헤더
# def print_header(title):
#     print("=" * 40)
#     print(title)
#     print("=" * 40)

# # (2) 레벨별 아이콘 알림 : 위험 🚨 / 주의 ⚠️ / 그 외 ℹ️
# def print_alert(level, message):
#     if level == "위험":
#         icon = "🚨"
#     elif level == "주의":
#         icon = "⚠️"
#     else:
#         icon = "ℹ️"
#     print(f"{icon} [{level}] {message}")

# # (3) 작업자 카드
# def print_worker_card(name, wid, score):
#     print("+" + "-" * 28 + "+")
#     print(f"  {name} ({wid})")
#     print(f"  안전 점수: {score}점")
#     print("+" + "-" * 28 + "+")

# print_header("일일 안전 점검")
# print_alert("위험", "PPE 미착용 감지 - CAM03")
# print_alert("정보", "점검 완료")
# print_worker_card("김안전", "W001", 45)
# (1) 기준 이상 개수 세기
# def count_danger(scores, limit):
#     count = 0
#     for s in scores:
#         if s >= limit:
#             count += 1
#     return count

# # (2) 미착용자 이름 목록 : 이름과 착용 여부가 짝
# def find_missing(names, helmets):
#     missing = []
#     for name, ok in zip(names, helmets):
#         if not ok:
#             missing.append(name)
#     return missing

# # (3) 평균
# def average(scores):
#     return sum(scores) / len(scores)

# scores = [78, 65, 92, 45, 70]
# names = ["김안전", "이작업", "박관리"]
# helmets = [True, False, False]
# print(f"70점 이상 {count_danger(scores, 70)}명, 80점 이상 {count_danger(scores, 80)}명")
# print(f"헬멧 미착용: {find_missing(names, helmets)}")
# print(f"평균 {average(scores):.1f}점")

# (1) 기준값 기본 70
# def is_dangerous(score, limit=70):
#     return score >= limit

# # (2) 보호구 기본값은 착용(True) : 안 쓴 것만 알려 준다
# def check_ppe(helmet=True, vest=True, mask=True):
#     missing = []
#     if not helmet:
#         missing.append("헬멧")
#     if not vest:
#         missing.append("조끼")
#     if not mask:
#         missing.append("마스크")
#     return missing

# # (3) 알림 : 기본 레벨 "주의"
# def alert(message, level="주의"):
#     print(f"[안전관제] {level}: {message}")

# print(is_dangerous(75), is_dangerous(75, 80))
# print(check_ppe(), check_ppe(vest=False))
# alert("점검 시작")
# alert("화재 감지", "위험")

# 슬라이드 18. 실습 - 키워드 인수로 함수 호출
# 

# (1) 작업자 n명 인사
# def greet_workers(names):
#     print(f"총 {len(names)}명 점검 시작")
#     for name in names:
#         print(f"  {name}님, 안전한 하루 되세요")

# greet_workers("김안전", "이작업")
# greet_workers("박관리", "정안전", "최현장")

# # (2) 팀 이름 + 점수 n개
# def calc_team_score(team, scores):
#     avg = sum(scores) / len(scores)
#     print(f"{team}: 평균 {avg:.1f}, 최고 {max(scores)}, 최저 {min(scores)}")

# calc_team_score("A팀", 78, 65, 92)
# calc_team_score("B팀", 85, 70)

# # (3) 알림 설정 : 기본 설정에 받은 옵션만 덮어쓴다
# def configure_alert(options):
#     settings = {"threshold": 70, "sound": True, "repeat": 1}
#     for key, value in options.items():
#         settings[key] = value
#     print(settings)

# configure_alert()
# configure_alert(threshold=80, repeat=3)

# (1) 세 값 반환
# def calc_stats(scores):
#     avg = sum(scores) / len(scores)
#     return avg, max(scores), min(scores)

# avg, high, low = calc_stats([78, 65, 92, 45, 70])
# print(f"평균 {avg:.1f}, 최고 {high}, 최저 {low}")

# # (2) 결과와 오류를 함께 : 성공 (값, None) / 실패 (None, 메시지)
# def check_score(score):
#     if 0 <= score <= 100:
#         return score, None
#     return None, "0~100 사이의 값이어야 합니다."

# for s in [85, 150]:
#     value, err = check_score(s)
#     if value is None:
#         print(f"{s}: 오류 - {err}")
#     else:
#         print(f"{s}: 정상 값 {value}")

# THRESHOLD = 70

# # (1) 지역 변수는 함수 안에서만
# def judge(score):
#     inside = score >= THRESHOLD
#     return inside

# print(judge(80))
# # print(inside)                 # 주석을 풀면 NameError

# # (2) global 없이 바꾸려 하면? → 함수 안에 새 지역 변수가 생길 뿐
# count = 0
# def add_wrong():
#     count = 100
# add_wrong()
# print(f"global 없이: {count}")

# # (3) global로 바꾸기 (권장하지 않음)
# def add_global():
#     global count
#     count += 1
# add_global()
# print(f"global 사용: {count}")

# # (4) 권장 : 값을 받아서 돌려준다
# def add_return(c):
#     return c + 1
# count = add_return(count)
# print(f"return 사용: {count}")


# (1) 한 줄 docstring
# def is_dangerous(score):
#     """70점 이상인지 확인한다."""
#     return score >= 70

# # (2) 여러 줄 docstring : Args / Returns
# def calc_team_stats(scores):
# #     """팀 점수의 평균과 최고 점수를 계산한다.

# #     Args:
# #         scores: 점수 리스트
# #     Returns:
# #         (평균, 최고 점수) 튜플
# #     """
# #     return sum(scores) / len(scores), max(scores)

# # # (3) 확인
# # print(is_dangerous.__doc__)
# # print(calc_team_stats.__doc__)
# workers = [("김안전", 78, "A팀"), ("이작업", 92, "B팀"),
#            ("박관리", 65, "A팀"), ("정안전", 85, "B팀")]

# # (1) 점수 높은 순
# by_score = sorted(workers, key=lambda w: w[1], reverse=True)
# print("점수순:", [w[0] for w in by_score])

# # (2) 이름순 / 팀순
# by_name = sorted(workers, key=lambda w: w[0])
# print("이름순:", [w[0] for w in by_name])

# # (3) 위험 1순위 작업자
# top = by_score[0]
# print(f"최우선 점검: {top[0]} ({top[1]}점, {top[2]})")

# Before: global로 합계·건수를 직접 바꿈
# total_score = 0
# event_count = 0
# def add_event_old(score):
#     global total_score, event_count
#     total_score += score
#     event_count += 1

# scores = [45, 82, 67, 90]

# # (1) 점수 하나를 더하고, 새 합계와 새 건수를 돌려준다
# def add_event(score, total, count):
#     return total + score, count + 1

# # (2) 평균. 건수가 0이면 0
# def average(total, count):
#     if count == 0:
#         return 0
#     return total / count

# # (3) 출력만 담당
# def show_status(total, count):
#     print(f"이벤트 {count}건, 합계 {total}, 평균 {average(total, count)}")

# total = 0
# count = 0
# for s in scores:
#     total, count = add_event(s, total, count)

# show_status(total, count)
# print(f"빈 기록 평균: {average(0, 0)}")

# 문자열 점수를 함수 체인으로 검사·보정·판정
raw = ["85", " 42 ", "", "120", "-5", "63"]

# (1) 공백 제거 후 정수. 빈 값이면 오류
def parse_score(text):
    text = text.strip()
    if text == "":
        return None, "빈 값"
    return int(text), None

# (2) 0 미만은 0, 100 초과는 100
def normalize(score):
    if score < 0:
        return 0
    if score > 100:
        return 100
    return score

# (3) 70↑ 위험 / 50↑ 주의 / 정상
def to_grade(score):
    if score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    return "정상"

# (4) ①~③을 차례로. 오류면 바로 끝낸다
def process(text):
    score, err = parse_score(text)
    if err is not None:
        return None, None, err
    score = normalize(score)
    return score, to_grade(score), None

# (5) 한 건씩 출력하고 등급별 개수를 돌려준다
def process_all(texts):
    counts = {}
    for text in texts:
        score, grade, err = process(text)
        if err is not None:
            print(f"{text!r} → 오류: {err}")
            continue
        print(f"{text!r} → {score}점 {grade}")
        counts[grade] = counts.get(grade, 0) + 1
    return counts

print(f"등급별: {process_all(raw)}")

# 카메라: (프레임별 감지 O=착용 X=미착용, 이벤트 목록)
cams = {
    "CAM01": ("OOOXOOXXXOOOOXXOOOOO",
              [{"type": "PPE미착용"}, {"type": "정상"}, {"type": "PPE미착용"}]),
    "CAM03": ("XXXXOOOOOOXXXOOOOOOO",
              [{"type": "위험구역침범"}, {"type": "PPE미착용"}]),
}

# (1) X 프레임 수
def count_violations(detections):
    count = 0
    for ch in detections:
        if ch == "X":
            count += 1
    return count

# (2) X가 n번 연속된 순간의 프레임 번호. 한 구간에서 한 번만
def find_alert_frames(detections, n=3):
    frames = []
    streak = 0
    for i, ch in enumerate(detections):
        if ch == "X":
            streak += 1
            if streak == n:
                frames.append(i + 1)
        else:
            streak = 0
    return frames

# (3) 이벤트에서 key 값별 건수
def count_by(events, key):
    counts = {}
    for event in events:
        value = event[key]
        counts[value] = counts.get(value, 0) + 1
    return counts

# (4) 요약 3줄. 출력은 하지 않는다
def summarize(name, detections, events):
    total = len(detections)
    violations = count_violations(detections)
    ratio = violations / total * 100
    alerts = find_alert_frames(detections)
    by_type = count_by(events, "type")
    return [
        f"[{name}] 위반 {violations}/{total}프레임 ({ratio:.0f}%)",
        f"  연속 알림 프레임: {alerts}",
        f"  이벤트: {by_type}",
    ]

for name, (detections, events) in cams.items():
    for line in summarize(name, detections, events):
        print(line)

print(f"CAM03 2연속 기준: {find_alert_frames(cams['CAM03'][0], 2)}")

