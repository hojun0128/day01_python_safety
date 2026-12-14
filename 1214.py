# import numpy as np
#
# # 주어진 데이터
# scores = [78, 92, 65, 85, 70]
# zone_week = [[3, 1, 4, 2, 0],
#              [2, 2, 1, 5, 3],
#              [0, 1, 0, 1, 2]]
# mixed = [1, 2.5, 3]
#
#
# def describe(arr, name):
#     # 모양·차원·칸 수·자료형을 한 줄로 붙여 출력 예와 같은 형식으로 본다
#     print(f"{name}: shape={arr.shape} ndim={arr.ndim} size={arr.size} dtype={arr.dtype}")
#
#
# # 작업자 5명 점수는 한 줄짜리 정수 배열이면 된다
# score_arr = np.array(scores, dtype=np.int64)
# # 구역 3개 × 월~금 5일은 표 형태라 2차원 정수 배열로 둔다
# zone_arr = np.array(zone_week, dtype=np.int64)
# # 5×5 흑백 '+' : 가운데 행·열만 흰색(255), 나머지는 검정(0)
# sign_arr = np.array([[0, 0, 255, 0, 0],
#                      [0, 0, 255, 0, 0],
#                      [255, 255, 255, 255, 255],
#                      [0, 0, 255, 0, 0],
#                      [0, 0, 255, 0, 0]], dtype=np.uint8)
# # 정수와 소수가 섞여 있어 소수 배열로 맞춰 담는다
# mixed_arr = np.array(mixed, dtype=np.float64)
#
# # 네 배열의 모양을 같은 함수로 한 줄씩 찍는다
# describe(score_arr, "점수")
# describe(zone_arr, "구역×요일")
# describe(sign_arr, "표지")
# describe(mixed_arr, "섞인 값")
# # 2차원 표에서 앞 숫자는 행, 뒤 숫자는 열이다
# print(f"행 수: {zone_arr.shape[0]} 열 수: {zone_arr.shape[1]}")

# import numpy as np
#
# # 주어진 데이터
# conf = [0.92, 0.78, 0.65, 0.41]
# pixels = [0, 100, 200, 250]
#
# # 신뢰도를 배열로 담아 100을 한 번에 곱한다
# conf_arr = np.array(conf) * 100
# # 퍼센트는 정수로 보고, 출력 예의 자료형인 int64로 맞춘다
# percent = conf_arr.astype(np.int64)
# # 정수 퍼센트와 자료형을 한 줄에 찍는다
# print(f"퍼센트: {percent} {percent.dtype}")
#
# # 나눗셈이 소수로 나오게 정수를 다시 실수로 바꾼다
# percent_float = percent.astype(np.float64)
# # 100으로 나누면 원래 신뢰도 크기로 돌아온다
# restored = percent_float / 100
# print(f"다시 실수: {restored}")
#
# # 픽셀은 0~255만 담는 uint8로 만든다
# pixel_u8 = np.array(pixels, dtype=np.uint8)
# print(f"픽셀: {pixel_u8} {pixel_u8.dtype}")
#
# # uint8은 255를 넘으면 0부터 다시 세므로 260이 4가 된다
# added_u8 = pixel_u8 + 10
# # int64에는 255 제한이 없어 260이 그대로 남는다
# added_i64 = pixel_u8.astype(np.int64) + 10
# print(f"uint8 + 10: {added_u8}")
# print(f"int64 + 10: {added_i64}")
#
# # 같은 칸끼리 비교해 값이 어긋난 곳만 고른다
# for i in range(len(pixels)):
#     # 같으면 이번 칸은 넘어간다
#     if added_u8[i] == added_i64[i]:
#         continue
#     # 감긴 칸의 원래 값과 두 자료형의 결과를 보여 준다
#     print(f"{i}번 칸 : {pixels[i]} + 10 → uint8 {added_u8[i]} / int64 {added_i64[i]}")

# import numpy as np
# import matplotlib.pyplot as plt
#
# # 세로 60, 가로 80을 0으로 채우면 검정 화면이 된다
# black = np.zeros((60, 80), dtype=np.uint8)
# # 같은 크기를 128로 채우면 중간 회색이 된다
# gray = np.full((60, 80), 128, dtype=np.uint8)
# # 0부터 32씩 8칸을 2행 4열로 접어 밝기 계단을 만든다
# steps = np.arange(0, 256, 32).reshape(2, 4).astype(np.uint8)
# # 씨앗을 고정해야 실행할 때마다 같은 바닥이 나온다
# np.random.seed(42)
# # 80 이상 121 미만 정수를 60×80으로 뽑고 uint8로 맞춘다
# cctv = np.random.randint(80, 121, size=(60, 80)).astype(np.uint8)
#
# # 이름과 배열을 묶어 출력과 저장을 같은 순서로 돈다
# canvases = [("검정", black), ("회색", gray), ("계단", steps), ("CCTV", cctv)]
#
# for name, arr in canvases:
#     # 이름, 모양, 자료형, 최소, 최대를 한 줄로 본다
#     print(f"{name} {arr.shape} {arr.dtype} {arr.min()} {arr.max()}")
#
# # 계단은 숫자 표로 한 번 더 확인한다
# print(steps)
#
# for name, arr in canvases:
#     # 0은 검정, 255는 흰색으로 고정해 그림으로 본다
#     plt.imshow(arr, cmap="gray", vmin=0, vmax=255)
#     plt.show()
#     # 같은 기준으로 PNG 파일에 남긴다
#     plt.imsave(f"canvas_{name}.png", arr, cmap="gray", vmin=0, vmax=255)

# import numpy as np
#
# # 주어진 데이터 : 0번 칸 = 0시, 23번 칸 = 23시
# hourly = np.array([0, 0, 0, 0, 0, 1, 2, 6, 9, 5, 3, 2,
#                    1, 4, 5, 3, 2, 1, 1, 0, 0, 0, 0, 0])
#
# # 하루 전체를 더하고, 칸 수로 나눈 평균을 구한다
# total = hourly.sum()
# # 가장 큰 값이 있는 칸 번호가 피크 시각이다
# peak_hour = hourly.argmax()
# # 합계, 평균은 소수 둘째 자리, 피크 시각과 그 건수를 한 줄로 본다
# print(f"합계 {total}건, 평균 {hourly.mean():.2f}건, 피크 {peak_hour}시 {hourly[peak_hour]}건")
#
# # 8시부터 17시까지는 끝 시각을 포함하므로 18시 앞에서 자른다
# work = hourly[8:18]
# # 업무시간 합이 하루에서 차지하는 비율을 정수 퍼센트로 만든다
# work_ratio = work.sum() / total * 100
# print(f"업무시간: {work} 합 {work.sum()}건 ({work_ratio:.0f}%)")
#
# # 오전 8~11시는 12시 점심 전이므로 12시 앞에서 자른다
# morning = hourly[8:12].sum()
# # 오후 13~17시는 13시부터 17시까지다
# afternoon = hourly[13:18].sum()
# # 더 많은 쪽을 부등호 방향으로 보여 준다
# if morning > afternoon:
#     print(f"오전 {morning}건 > 오후 {afternoon}건 → 오전이 더 많다")
# elif afternoon > morning:
#     print(f"오후 {afternoon}건 > 오전 {morning}건 → 오후가 더 많다")
# else:
#     print(f"오전 {morning}건 = 오후 {afternoon}건 → 같다")
#
# # 출근 직전 3시간은 5시, 6시, 7시다
# before_work = hourly[5:8]
# # 퇴근 후는 18시부터 배열 끝까지다
# after_work = hourly[18:].sum()
# print(f"출근 전: {before_work} / 퇴근 후 합: {after_work}")
#
# # 끝에서 네 칸이 마지막 4시간이다
# print(f"마지막 4시간: {hourly[-4:]}")
# # 한 칸씩 건너뛰면 0시, 2시처럼 짝수 시각만 남는다
# print(f"짝수 시각: {hourly[::2]}")
# # 순서를 뒤집으면 23시가 맨 앞이 되고, 그중에서 세 칸만 본다
# print(f"뒤집어 앞 3개: {hourly[::-1][:3]}")

# import numpy as np
#
# # 주어진 데이터 : 야간 칸에 센서 오류 기록이 섞여 있다
# def make_hourly():
#     return np.array([2, 1, 3, 0, 1, 1, 2, 6, 9, 5, 3, 2,
#                      1, 4, 5, 3, 2, 1, 1, 0, 0, 0, 0, 0])
#
# # 잘라 고치면 원본까지 바뀌는지 보려면 새 기록이 필요하다
# hourly = make_hourly()
# # 7시~9시는 7번 칸부터 10번 칸 앞까지다. 이 조각은 원본을 그대로 본다
# rush = hourly[7:10]
# # 조각의 첫 칸은 원본의 7시이므로 0으로 고치면 원본도 0이 된다
# rush[0] = 0
# print("view 실험 → 원본 7시:", hourly[7])
#
# # 오염된 원본은 버리고 기록을 다시 만든다
# hourly = make_hourly()
# # copy로 떼어 내면 조각을 고쳐도 원본 기록은 남는다
# rush = hourly[7:10].copy()
# # 사본의 7시만 0으로 지운다
# rush[0] = 0
# print("copy 실험 → 원본 7시:", hourly[7])
#
# # 보고용은 원본과 따로 둔 사본이어야 야간을 지워도 원본이 남는다
# report = hourly.copy()
# # 0시~5시는 6번 칸 앞까지다. 보고용 야간만 0으로 지운다
# report[0:6] = 0
#
# # 원본 야간과 하루 합이 그대로인지 확인한다
# print("원본 0~5시:", hourly[0:6], "합계", sum(hourly))
# # 보고용은 야간이 비고, 합은 지운 만큼만 줄어든다
# print("보고 0~5시:", report[0:6], "합계", sum(report))

# import numpy as np
#
# # 주어진 데이터
# zones = ["A구역", "B구역", "C구역", "D구역"]
# days = ["월", "화", "수", "목", "금"]
# week = np.array([[3, 1, 4, 2, 0],
#                  [2, 2, 1, 5, 3],
#                  [0, 1, 0, 1, 2],
#                  [1, 0, 2, 4, 1]])
#
# # 행은 구역, 열은 요일이므로 이름 목록에서 칸 번호를 찾는다
# b_row = zones.index("B구역")
# thu_col = days.index("목")
# # 표가 몇 구역 몇 요일인지, B구역 목요일 칸 값을 본다
# print("표 크기:", week.shape)
# print("B구역 목요일:", week[b_row, thu_col])
#
# # C구역은 한 행 전체다
# c_row = zones.index("C구역")
# c_week = week[c_row]
# print("C구역 한 주:", c_week, "합", c_week.sum())
# # 금요일은 모든 구역이 들어 있는 한 열이다
# fri_col = days.index("금")
# print("금요일 전 구역:", week[:, fri_col])
#
# # A·B는 C구역 앞까지, 월~수는 목요일 앞까지다
# ab_end = zones.index("C구역")
# wed_end = days.index("목")
# part = week[0:ab_end, 0:wed_end]
# # 부분 표를 먼저 찍고, 이어서 그 크기를 붙인다
# print("A·B 월~수:")
# print(part, part.shape)
#
# # 목요일 열에서 가장 큰 값의 행 번호가 최다 구역이다
# thu = week[:, thu_col]
# top = thu.argmax()
# print("목요일 최다:", zones[top], thu[top], "건")
#
# # D구역 화요일 오기록을 2로 고친 뒤 그 행을 다시 본다
# d_row = zones.index("D구역")
# tue_col = days.index("화")
# week[d_row, tue_col] = 2
# print("수정 후 D구역:", week[d_row])

# import numpy as np
#
# # 주어진 데이터
# hourly = np.array([0, 0, 0, 0, 1, 1, 3, 7, 11, 6, 4, 3,     # 0~11시 위반 건수
#                    1, 5, 6, 4, 3, 2, 2, 1, 0, 0, 0, 0])    # 12~23시
#
# # 비율을 내려면 하루 전체가 기준이 된다
# total = hourly.sum()
# print(f"하루 위반: {total} 건")
#
# # 8시부터 17시까지는 18시 앞에서 끊긴다
# work = hourly[8:18]
# # 업무시간 합이 하루의 몇 %인지 정수로 붙인다
# print(f"업무시간(8~17시): {work.sum()}건 ({work.sum() / total * 100:.0f}%)")
#
# # 가장 큰 칸 번호가 피크 시각이다
# peak = hourly.argmax()
# print(f"피크: {peak} 시 {hourly[peak]} 건")
#
# # 피크 앞 1시간과 뒤 1시간까지 세 칸을 자른다
# window = hourly[peak - 1:peak + 2]
# # 자른 구간의 시작·끝 시각을 문장에 쓴다
# start = peak - 1
# end = peak + 1
# print(f"피크 앞뒤 3시간({start}~{end}시): {window} 합 {window.sum()}건")
#
# # 18시부터 끝까지는 끝을 적지 않는다
# after = hourly[18:]
# print(f"18시 이후: {after.sum()} 건")
#
# # 피크 3시간이 하루에서 차지하는 비율로 조치 문장을 만든다
# peak_ratio = window.sum() / total * 100
# print("[관리자 보고]")
# print(f"  위반의 {peak_ratio:.0f}%가 {start}~{end}시에 몰립니다. 출근 시간대 입구 PPE 점검을 강화해야 합니다.")

# import numpy as np
#
# # 주어진 데이터
# zones = ["A구역", "B구역", "C구역", "D구역"]
# days = ["월", "화", "수", "목", "금", "토", "일"]
# week = np.array([[3, 1, 4, 2, 0, 1, 0],     # A구역
#                  [2, 2, 1, 5, 3, 0, 0],     # B구역
#                  [0, 1, 0, 1, 2, 4, 3],     # C구역
#                  [1, 0, 2, 1, 1, 0, 1]])    # D구역
#
# # 표가 몇 구역 며칠인지, 한 주 위반이 모두 몇 건인지 본다
# print("표 크기:", week.shape, "주간 합계:", week.sum())
#
# # B구역은 한 행이다
# b_row = zones.index("B구역")
# print("B구역 주간:", week[b_row], "합", week[b_row].sum())
#
# # 수요일은 모든 구역이 들어 있는 한 열이다
# wed_col = days.index("수")
# print("수요일 전 구역:", week[:, wed_col])
#
# # 토요일 앞까지가 주중이고, 토요일부터가 주말이다
# sat_col = days.index("토")
# weekday = week[:, 0:sat_col]
# weekend = week[:, sat_col:]
# print("주중 표 크기:", weekday.shape, "주중 합:", weekday.sum(), "주말 합:", weekend.sum())
#
# # 구역마다 한 주를 더해 합계 배열을 만든다
# zone_totals = []
# for row in week:
#     zone_totals.append(row.sum())
# zone_totals = np.array(zone_totals)
# # 가장 큰 합의 칸 번호가 최다 구역이다
# top = zone_totals.argmax()
# print("구역별 합계:", zone_totals, "→ 최다", zones[top])
#
# # C구역만 주말 열과 주중 열로 나눠 건수를 비교한다
# c_row = zones.index("C구역")
# c_weekend = week[c_row, sat_col:].sum()
# c_weekday = week[c_row, 0:sat_col].sum()
# print(f"C구역 주말 {c_weekend}건 / 주중 {c_weekday}건")
#
# # 최다 구역과 C구역 주말 쏠림을 보고 문장으로 남긴다
# print("[관리자 보고]")
# print(f"  이번 주 위반이 가장 많은 구역은 {zones[top]}({zone_totals[top]}건)입니다.")
# print(f"  C구역은 주말에 {c_weekend}건이 몰려 주말 특근 관리가 필요합니다.")

# import numpy as np
# import matplotlib.pyplot as plt
#
# # 세로 40, 가로 40을 0으로 채우면 검정 표지가 된다
# sign = np.zeros((40, 40), dtype=np.uint8)
# # 위·아래 세 줄을 흰색으로 칠한다
# sign[:3, :] = 255
# sign[-3:, :] = 255
# # 왼쪽·오른쪽 세 줄도 흰색으로 칠해 테두리를 닫는다
# sign[:, :3] = 255
# sign[:, -3:] = 255
#
# # 칸마다 대각선 두 줄을 두께 2로 긋는다
# for i in range(40):
#     # 왼쪽 위에서 오른쪽 아래로 가는 선과 바로 옆 칸
#     sign[i, i] = 255
#     if i + 1 < 40:
#         sign[i, i + 1] = 255
#     # 오른쪽 위에서 왼쪽 아래로 가는 선과 바로 옆 칸
#     sign[i, 39 - i] = 255
#     if 38 - i >= 0:
#         sign[i, 38 - i] = 255
#
# # 좌우를 뒤집어도 흰 칸 수는 같아야 한다
# flipped = sign[:, ::-1]
# # 한 칸씩 건너뛰면 가로·세로가 절반이 된다
# small = sign[::2, ::2]
#
# # 255만 흰색이므로 합을 255로 나누면 흰 칸 수다
# print("원본", sign.shape, "흰 칸", sign.sum() // 255)
# print("좌우반전", flipped.shape, "흰 칸", flipped.sum() // 255)
# print("축소", small.shape, "흰 칸", small.sum() // 255)
#
# # 0은 검정, 255는 흰색으로 고정해 원본과 축소본을 저장한다
# plt.imsave("sign.png", sign, cmap="gray", vmin=0, vmax=255)
# plt.imsave("sign_small.png", small, cmap="gray", vmin=0, vmax=255)
# print("저장: sign.png, sign_small.png")

import os
import numpy as np
import matplotlib.pyplot as plt

def save_gray(path, img):
    """흑백 배열을 0=검정, 255=흰색 기준으로 PNG 저장"""
    plt.imsave(path, img, cmap="gray", vmin=0, vmax=255)

def judge_worker(roi, limit):
    # 가장 밝은 칸이 기준 이상이면 위험구역 안의 작업자로 본다
    if roi.max() >= limit:
        return "위험구역 안 작업자 감지"
    # 기준보다 어두우면 작업자 밝기가 없다고 본다
    return "위험구역 안 작업자 없음"

# 화면 설계표 (세로 60 × 가로 80, uint8)
#   바닥        : seed 42, 95 이상 106 미만 난수
#   작업 통로    : 25~34행 전체 = 160
#   위험구역     : 40~57행, 50~77열 = 60
#   작업자 1    : 27~32행, 10~13열 = 240   (통로)
#   작업자 2    : 44~49행, 60~63열 = 240   (위험구역 안)

# 같은 씨앗이면 바닥 무늬가 실행할 때마다 같다
np.random.seed(42)
# 95 이상 106 미만을 60×80으로 깔고 uint8로 맞춘다
frame = np.random.randint(95, 106, size=(60, 80)).astype(np.uint8)
# 25~34행 전체가 작업 통로다. 끝 행을 포함하므로 35 앞에서 자른다
frame[25:35, :] = 160
# 40~57행, 50~77열이 위험구역이다
frame[40:58, 50:78] = 60
# 통로 위의 작업자 1은 통로를 칠한 뒤에 덮어 밝게 남긴다
frame[27:33, 10:14] = 240
# 위험구역 안의 작업자 2도 구역을 칠한 뒤에 덮는다
frame[44:50, 60:64] = 240

# 위험구역만 잘라 복사해야 원본 화면은 그대로 남는다
roi = frame[40:58, 50:78].copy()
# 작업자 밝기 240에 맞춰 230을 넘으면 작업자로 판정한다
limit = 230
verdict = judge_worker(roi, limit)

# 가로·세로·자료형·칸 수를 한 줄로 본다
print(f"화면: 가로 {frame.shape[1]} × 세로 {frame.shape[0]}, {frame.dtype}, 칸 {frame.size}개")
print(f"위험구역: {roi.shape}, 가장 밝은 값 {roi.max()}, 기준 {limit}")
print(f"판정: {verdict}")

# 표시용은 원본과 따로 둔 사본이다
marked = frame.copy()
# 위험구역 네 변만 255로 테두리를 친다
marked[40, 50:78] = 255
marked[57, 50:78] = 255
marked[40:58, 50] = 255
marked[40:58, 77] = 255
# 테두리 한 칸이 원본에서는 60, 표시본에서는 255인지 확인한다
print(f"원본 테두리 자리: {frame[40, 50]} / 표시본: {marked[40, 50]}")

# day11 폴더가 없으면 만들고 세 장을 넣는다
out_dir = os.path.join("safety_note", "day11")
os.makedirs(out_dir, exist_ok=True)
saved = ["danger_roi.png", "frame.png", "frame_marked.png"]
save_gray(os.path.join(out_dir, "frame.png"), frame)
save_gray(os.path.join(out_dir, "frame_marked.png"), marked)
save_gray(os.path.join(out_dir, "danger_roi.png"), roi)
print("저장:", saved)
# 기준을 너무 낮추면 안전모나 조명 반사도 작업자로 읽힌다
print("[운영 메모] 기준 230은 작업자 밝기 240에 맞춘 값이다. 흰 안전모, 조명 반사도 230을 넘으면 작업자로 오인할 수 있다.")
