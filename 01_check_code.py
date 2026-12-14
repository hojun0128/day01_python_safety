import csv


def load_access(path):
    # 출입 CSV를 열어서 한 줄씩 딕셔너리로 만든다
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def count_entries_by_zone(rows):
    # 구역 이름 → 입장 횟수
    counts = {}

    for row in rows:
        # 퇴장은 입장 건수가 아니다
        if row.get("방향") != "IN":
            continue

        zone = row.get("구역")
        # 구역 칸이 비어 있으면 셀 수 없다
        if not zone:
            continue

        # 처음 보는 구역은 0에서 시작하고 1을 더한다
        counts[zone] = counts.get(zone, 0) + 1

    # 입장 줄이 하나도 없으면 1위를 고를 수 없다
    if not counts:
        return counts, None

    # 횟수가 가장 큰 구역 이름을 고른다
    top = max(counts, key=counts.get)
    return counts, top


# 문제 파일 이름은 access_log.csv 인데, 폴더에는 아래 이름으로 들어 있다
rows = load_access("data/access_log_101_261210_Question.csv")
counts, top = count_entries_by_zone(rows)
print("구역별 입장:", counts)
print("가장 붐빈 구역:", top)
