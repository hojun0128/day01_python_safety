# import numpy as np
# from PIL import Image
# import matplotlib.pyplot as plt

# # 주어진 데이터
# PATH = "data/cctv_day.png"
# ZONE = (130, 225, 180, 310)            # y1, y2, x1, x2 (위험구역)
# THRESHOLDS = [150, 180, 200, 230, 250]
#
#
# def to_gray(rgb):
#     # 초록을 더 무겁게 보면 사람 눈이 느끼는 밝기에 가깝다
#     weights = np.array([0.299, 0.587, 0.114])
#     # 세 색을 가중해 더하면 채널이 하나인 밝기 화면이 된다
#     return (rgb.astype(np.float64) * weights).sum(axis=2).astype(np.uint8)
#
#
# def count_bright(gray, zone, limit):
#     # 기준 이상인 칸만 밝다고 센다
#     whole = int((gray >= limit).sum())
#     inside = int((zone >= limit).sum())
#     # 구역 밖은 전체에서 안쪽을 빼면 된다
#     return whole, inside, whole - inside
#
#
# # 색 사진을 배열로 읽어 흑백으로 바꾼다
# rgb = np.array(Image.open(PATH))
# gray = to_gray(rgb)
# # 끝 번호는 포함되지 않으므로 225, 310 앞에서 위험구역이 끝난다
# y1, y2, x1, x2 = ZONE
# zone = gray[y1:y2, x1:x2]
# print(f"화면 {gray.shape}, 위험구역 {zone.shape}")
# print("기준 |     전체 |   구역 안 |   구역 밖")
#
# # 구역 안 밝은 칸이 200개 미만이 되는 첫 기준을 찾는다
# first_under = None
# for limit in THRESHOLDS:
#     whole, inside, outside = count_bright(gray, zone, limit)
#     print(f"{limit:>3} | {whole:>8} | {inside:>9} | {outside:>9}")
#     # 노란 테두리가 빠지는 지점은 처음 200개 미만이 된 기준이다
#     if first_under is None and inside < 200:
#         first_under = limit
#
# print(f"구역 안 200개 미만이 되는 첫 기준: {first_under}")
#
# # 200 이상인 칸만 남기고 어두운 곳은 0으로 지운다
# bright = np.where(gray >= 200, gray, 0).astype(np.uint8)
# # 0은 검정, 255는 흰색으로 고정해 밝은 곳만 저장한다
# plt.imsave("bright_200.png", bright, cmap="gray", vmin=0, vmax=255)
# print("저장: bright_200.png")
# # 창문 빛은 구역 밖에 있어서 안전모 기준으로는 걸러지지 않는다
# print("[운영 메모] 구역 밖 밝은 픽셀 대부분은 창문 빛이다. 200은 안전모를 잡으면서 노란 테두리를 빼는 값이지만, 창문은 기준값만으로는 못 거른다.")

# import numpy as np
#
# # 출력 예의 지난주→이번 주 칸을 구역 순서로 되돌린 것이다
# zones = ["A구역", "B구역", "C구역", "D구역", "E구역"]
# last_week = np.array([8, 5, 10, 4, 6])
# this_week = np.array([5, 7, 4, 4, 9])
#
# # 이번 주에서 지난주를 빼면 늘어난 만큼이 남는다
# delta = this_week - last_week
# # 두 주를 더하면 구역별 2주 합계가 된다
# two_weeks = last_week + this_week
# print(f"증감: {delta} / 2주 합계: {two_weeks}")
#
# # 지난주가 0이 아니므로 증감을 지난주로 나눠 백분율로 본다
# rate = np.round(delta / last_week * 100, 1)
# print(f"증감률(%): {rate}")
#
# # 증감이 가장 큰 칸과 가장 작은 칸의 이름이 최대 증가·감소다
# print(f"최대 증가: {zones[delta.argmax()]} / 최대 감소: {zones[delta.argmin()]}")
#
# # 이번 주 1건당 5점이므로 건수에 5를 곱한다
# penalty = this_week * 5
# print(f"벌점: {penalty} 총 {penalty.sum()} 점")
#
# for i in range(len(zones)):
#     # 0보다 크면 증가, 작으면 감소, 0이면 같음이다
#     if delta[i] > 0:
#         change = "증가"
#     elif delta[i] < 0:
#         change = "감소"
#     else:
#         change = "같음"
#     print(f"{zones[i]}: {last_week[i]} → {this_week[i]} ({change})")

# import numpy as np
# import matplotlib.pyplot as plt
#
# # 주어진 데이터 : 야간 CCTV 일부 (작업자 머리와 조명 반사)
# night = np.array([[30, 35, 40, 38, 32, 30],
#                   [34, 80, 85, 40, 36, 31],
#                   [36, 82, 90, 42, 35, 33],
#                   [31, 36, 41, 39, 120, 125],
#                   [30, 33, 37, 36, 118, 122]], dtype=np.uint8)
#
# # uint8은 255를 넘으면 다시 0부터라서, 계산은 넓은 정수로 한다
# wide = night.astype(np.int64)
# # 100을 더해도 255를 넘기 전에 잘라야 흰 점으로 넘치지 않는다
# brighter = np.clip(wide + 100, 0, 255).astype(np.uint8)
# # 2.5를 곱하면 조명이 255를 넘으므로 그 이상은 255로 막는다
# contrasted = np.clip(wide * 2.5, 0, 255).astype(np.uint8)
# # 어두운 칸일수록 반전하면 밝아진다
# inverted = (255 - wide).astype(np.uint8)
#
# # 이름과 배열을 같은 칸에 맞춰 최댓값과 255 개수를 본다
# names = ["원본", "+100", "×2.5", "반전"]
# images = [night, brighter, contrasted, inverted]
# for name, image in zip(names, images):
#     # 255인 칸만 세면 잘리거나 넘친 곳이 보인다
#     capped = int((image == 255).sum())
#     print(f"{name:<6}최대 {image.max()}  255인 칸 {capped}개")
#
# # 이 줄의 최댓값은 125라서, uint8에 100을 더해도 225로 남고 한 바퀴 돌지 않는다
# wrapped = night + 100
# # 4번째 줄은 0부터 세면 3번 칸이다
# print(f"넘침 예: {wrapped[3]}")
#
# # 원본과 대비를 살린 그림을 가로로 붙여 나란히 본다
# compared = np.hstack((night, contrasted))
# # 0은 검정, 255는 흰색으로 고정해야 밝기 차이가 왜곡되지 않는다
# plt.imshow(compared, cmap="gray", vmin=0, vmax=255)
# plt.show()

# import numpy as np
#
# # 주어진 데이터
# zones = ["A구역", "B구역", "C구역", "D구역"]
# days = ["월", "화", "수", "목", "금", "토", "일"]
# week = np.array([[3, 1, 4, 2, 0, 1, 0],
#                  [2, 2, 1, 5, 3, 0, 0],
#                  [0, 1, 0, 1, 2, 4, 3],
#                  [1, 1, 2, 1, 1, 1, 1]])
# np.random.seed(3)
# screen = np.random.randint(40, 80, size=(6, 8))
# screen[4, :] += 120                     # 4행에 형광등 빛
#
# # 행마다 더하면 구역 합, 열마다 더하면 요일 합이다
# zone_sum = week.sum(axis=1)
# day_sum = week.sum(axis=0)
# print(f"구역별: {zone_sum} {zone_sum.shape}")
# print(f"요일별: {day_sum} {day_sum.shape}")
#
# # 구역은 가장 많았던 하루, 요일은 네 구역의 평균이 특징이다
# zone_max = week.max(axis=1)
# day_mean = np.round(week.mean(axis=0), 1)
# print(f"구역별 최대: {zone_max}")
# print(f"요일별 평균: {day_mean}")
#
# # 합이 가장 큰 칸 번호로 이름 목록에서 고른다
# print(f"최다 요일: {days[day_sum.argmax()]} / 최다 구역: {zones[zone_sum.argmax()]}")
#
# # 표준편차가 크면 요일마다 건수가 들쭉날쭉하다
# zone_std = np.round(week.std(axis=1), 1)
# print(f"구역별 표준편차: {zone_std} → 들쭉날쭉: {zones[zone_std.argmax()]}")
#
# # 행 평균은 가로로, 열 평균은 세로로 모은 밝기다
# row_mean = screen.mean(axis=1)
# col_mean = screen.mean(axis=0)
# print(f"가장 밝은 행: {row_mean.argmax()} / 가장 밝은 열: {col_mean.argmax()}")

# import numpy as np
#
# # 주어진 데이터
# zones = ["A구역", "B구역", "C구역", "D구역"]
# week = np.array([[3, 1, 4, 2, 0, 1, 0],
#                  [2, 2, 1, 5, 3, 0, 0],
#                  [0, 1, 0, 1, 2, 4, 3],
#                  [1, 0, 2, 1, 1, 0, 1]])
# day_w = np.array([1, 1, 1, 1, 1, 2, 2])
# zone_risk = np.array([3, 2, 1, 1])
#
# # (4, 7)에 (7,)를 곱하면 각 열에 그 요일 가중치가 적용된다
# weighted = week * day_w
# print(weighted, weighted.shape)
#
# # 가로 한 줄 (4,)는 열 수 7과 안 맞으므로 세로 (4, 1)로 세운다
# risk_col = zone_risk.reshape(zone_risk.shape[0], 1)
# print("구역 위험도 shape:", risk_col.shape)
#
# # 요일 가중치와 구역 위험도를 표 전체에 한 번에 곱한다
# score = weighted * risk_col
# print(score)
#
# # 행마다 더하면 그 구역의 위험 점수다
# zone_score = score.sum(axis=1)
# print(f"위험 점수: {zone_score} → 최고 {zones[zone_score.argmax()]}")
#
# try:
#     # (4,)는 마지막 축이 7이 아니라 4라서 표에 바로 곱할 수 없다
#     week * zone_risk
# except ValueError as error:
#     print(f"ValueError: {error}")

# import numpy as np
# from PIL import Image
# import matplotlib.pyplot as plt
#
# # 주어진 데이터 : data/cctv_day.png (세로 240 × 가로 320 컬러 사진)
# PATH = "data/cctv_day.png"
#
# # 사진 파일을 빨강·초록·파랑 배열로 읽는다
# image = np.array(Image.open(PATH))
# # 모양은 세로, 가로, 색 순서이고 칸은 0~255다
# print(image.shape, image.dtype)
# height, width = image.shape[:2]
# print(f"가로 {width} × 세로 {height}")
#
# # 배열은 [세로, 가로]라서 x는 열, y는 행이다
# helmet = image[112, 70]
# vest = image[140, 70]
# print(f"안전모: {helmet} / 조끼: {vest}")
#
# # 0번 색이 빨강 채널이고, 색 축이 빠져 평면이 된다
# red = image[:, :, 0]
# print(f"빨강 채널: {red.shape}")
#
# # 사람 눈이 느끼는 밝기에 맞춘 빨강·초록·파랑 가중치다
# weights = np.array([0.299, 0.587, 0.114])
# # 세 색을 가중해 더한 뒤 0~255 정수로 맞춘다
# gray = (image.astype(np.float64) * weights).sum(axis=2).astype(np.uint8)
# # 어두운 곳을 밝게 보려면 255에서 뺀다
# inverted = 255 - gray
# # 200 이상만 남기고 나머지는 검게 지운다
# bright = np.where(gray >= 200, gray, 0).astype(np.uint8)
# bright_count = int((gray >= 200).sum())
# # 전체 칸 수로 나누면 밝은 픽셀 비율이 된다
# ratio = bright_count / gray.size * 100
# print(f"밝은 픽셀 {bright_count}개 ({ratio:.1f}%)")
#
# # 흑백, 반전, 밝은 곳만 가로로 이어 한 장으로 비교한다
# compared = np.hstack((gray, inverted, bright))
# print(f"비교 화면: {compared.shape}")
# # 0은 검정, 255는 흰색으로 고정해 저장한다
# plt.imsave("compare.png", compared, cmap="gray", vmin=0, vmax=255)

# import numpy as np
#
# # 주어진 데이터
# noise = np.array([62, 60, 58, 61, 63, 70, 78, 84, 88, 86, 83, 79,     # 0~11시 소음(dB)
#                   76, 82, 87, 89, 85, 80, 72, 68, 65, 63, 62, 61])    # 12~23시
# hours = np.arange(24)
#
# # 센서가 2dB 낮게 재므로 모든 시각에 2를 더한다
# fixed = noise + 2
# # 가장 큰 값의 칸 번호가 최대 소음 시각이다
# peak = fixed.argmax()
# print(f"보정 후 평균: {fixed.mean():.1f} dB / 최대: {fixed.max()} dB {hours[peak]} 시")
#
# # 85dB 이상인 시각만 골라 귀마개가 필요한 시간을 본다
# high = hours[fixed >= 85]
# print(f"85dB 이상: {len(high)} 시간 → {high} 시")
#
# # 80 이상 85 미만은 위험 직전인 주의 구간이다
# caution = hours[(fixed >= 80) & (fixed < 85)]
# print(f"주의(80~84): {caution} 시")
#
# # 8시부터 17시까지는 18시 앞에서 자른다
# work = fixed[8:18]
# work_ratio = (work >= 85).sum() / work.size * 100
# print(f"업무시간 85dB 이상 비율: {work_ratio:.0f}%")
#
# # 85 이상을 먼저 위험으로 두고, 그다음 80 이상을 주의로 덮지 않게 겹친다
# status = np.where(fixed >= 85, "위험", np.where(fixed >= 80, "주의", "정상"))
# print(f"12~17시: {status[12:18]}")
#
# # 85 이상이 처음 나온 시각부터 마지막 시각까지가 조치 구간이다
# print("[관리자 보고]")
# print(f"  85dB 이상이 하루 {len(high)}시간, 업무시간의 {work_ratio:.0f}%입니다.")
# print(f"  {high[0]}~{high[-1]}시 작업자는 귀마개 착용을 점검해야 합니다.")

# import numpy as np
#
# # 주어진 데이터 : 행 = 카메라, 열 = 8시 ~ 19시 평균 밝기
# cams = np.array(["입구", "통로", "설비동", "창고"])
# light = np.array([[80, 82, 85, 84, 83, 81, 60, 40, 35, 33, 32, 30],    # 입구
#                   [70, 72, 71, 73, 72, 70, 66, 62, 58, 57, 55, 54],    # 통로
#                   [45, 44, 46, 47, 45, 44, 43, 42, 41, 40, 40, 39],    # 설비동
#                   [90, 92, 95, 96, 94, 93, 91, 88, 85, 83, 82, 80]])   # 창고
# hours = np.arange(8, 20)
#
# # 행은 카메라, 열은 시각이라 표 크기를 먼저 확인한다
# print(f"표 크기: {light.shape}")
# # 카메라마다 12시간을 평균 내고 소수 첫째 자리로 맞춘다
# cam_mean = light.mean(axis=1).round(1)
# print(f"카메라별 평균: {cam_mean}")
# # 같은 시각의 네 카메라 평균이 가장 작은 열이 가장 어두운 시각이다
# darkest = hours[light.mean(axis=0).argmin()]
# print(f"가장 어두운 시각: {darkest} 시")
#
# # 밝기 50 미만을 어두운 칸으로 표시한다
# dark = light < 50
# # 행마다 더하면 그 카메라가 어두운 시간 수다
# dark_count = dark.sum(axis=1)
# print(f"어두운 시간 수: {dark_count}")
# # 12시간 중 6시간 이상이면 하루 절반 이상 어두운 카메라다
# half_dark = cams[dark_count >= 6]
# print(f"하루 절반 이상 어두운 카메라: {half_dark}")
#
# # 설비동만 2배가 되도록 행마다 곱할 배율을 세로로 세운다
# gain = np.array([1, 1, 2, 1], dtype=float).reshape(4, 1)
# # 곱한 값이 화면 밝기 0~255를 넘지 않게 자른다
# fixed = np.clip(light * gain, 0, 255)
# print(f"보정 후 카메라별 최저: {fixed.min(axis=1)}")
#
# # 보정 뒤에도 50 미만이면 아직 어두운 칸이다
# still_dark = fixed < 50
# # 그런 칸의 전체 개수와, 하나라도 있는 카메라 이름
# still_count = int(still_dark.sum())
# still_cams = cams[still_dark.any(axis=1)]
# print(f"보정해도 어두운 칸: {still_count} 개 → {still_cams}")
#
# # 열 수와 같으면 하루 12시간이 전부 50 미만인 카메라다
# always_dark = cams[dark_count == light.shape[1]][0]
# # 보정 뒤에도 어두운 카메라가 50 미만이 되기 시작한 시각
# night_start = hours[(light[still_dark.any(axis=1)][0]) < 50][0]
# print("[관리자 보고]")
# print(f"  {always_dark} 카메라는 하루 내내 50 미만이라 2배 보정이 필요합니다.")
# print(f"  {still_cams[0]} 카메라는 {night_start}시 이후 어두워져 야간 조명 설치를 검토해야 합니다.")

import numpy as np

# 주어진 데이터 : AI 탐지 결과 9건 (중심 좌표는 사진 cctv_day.png 기준)
labels = np.array(["사람", "사람", "지게차", "사람", "박스", "사람", "지게차", "사람", "사람"])
scores = np.array([0.95, 0.88, 0.91, 0.45, 0.60, 0.72, 0.83, 0.38, 0.93])
x = np.array([70, 198, 250, 220, 140, 290, 40, 300, 120])
y = np.array([150, 180, 170, 200, 90, 140, 215, 210, 160])

# 탐지 순서가 0번부터가 되도록 번호를 만든다
ids = np.arange(labels.size)
# x 180~309, y 130~224 안에 중심이 있으면 위험구역 안이다
inside = (x >= 180) & (x <= 309) & (y >= 130) & (y <= 224)
print(f"구역 안 탐지: {inside.sum()} 건 → {ids[inside]}")

# 구역 안의 사람이고 신뢰도 0.5 이상이면 침입이다
intrusion = inside & (labels == "사람") & (scores >= 0.5)
# 번호, 좌표, 신뢰도를 침입 건마다 한 줄로 적는다
for number in ids[intrusion]:
    print(f"  침입 {number}번 : 위치 ({x[number]}, {y[number]}), 신뢰도 {scores[number]}")

# 구역 안 사람이지만 신뢰도 0.5 미만이면 다시 봐야 한다
recheck = inside & (labels == "사람") & (scores < 0.5)
print(f"재확인 대상: {ids[recheck]}")

# 위험구역 밖이면서 지게차인 것만 센다
outside_fork = (~inside) & (labels == "지게차")
print(f"구역 밖 지게차: {outside_fork.sum()} 대")

# 침입을 먼저 두고, 재확인은 확인, 나머지는 표시하지 않는다
status = np.where(intrusion, "침입", np.where(recheck, "확인", "-"))
print(f"상태: {status}")

# 침입 인원과 재확인 건수로 설비 정지 여부를 한 줄에 적는다
print("[관리자 보고]")
print(f"  위험구역에 작업자 {intrusion.sum()}명 진입, 재확인 {recheck.sum()}건. 설비 정지 여부를 확인해야 합니다.")
