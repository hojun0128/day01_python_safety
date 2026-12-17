# import os
# import cv2
#
# # 없는 파일을 열 때 라이브러리 경고가 출력 예 앞에 붙지 않게 한다
# cv2.utils.logging.setLogLevel(cv2.utils.logging.LOG_LEVEL_SILENT)
#
# # 주어진 데이터 : 마지막은 없는 파일
# files = ["data/cctv_day.png", "data/cctv_night.png", "data/cctv_cam9.png"]
#
#
# def save_and_matches(img, path):
#     # 증거 폴더가 없으면 저장이 실패한다
#     os.makedirs(os.path.dirname(path), exist_ok=True)
#     # 읽은 픽셀을 그대로 PNG로 남긴다
#     cv2.imwrite(path, img)
#     # 다시 읽어서 저장 중에 값이 바뀌었는지 본다
#     loaded = cv2.imread(path)
#     # 칸이 전부 같으면 원본과 같은 증거다
#     return loaded is not None and bool((img == loaded).all())
#
#
# # 낮 사진을 조끼 색 확인에 쓰려고 남겨 둔다
# day = None
#
# for index, path in enumerate(files, start=1):
#     # 없는 파일이면 None이 돌아온다
#     img = cv2.imread(path)
#     if img is None:
#         # 실패한 파일은 증거로 저장하지 않는다
#         print(f"{index}. 읽기 실패: {path}")
#         continue
#     # shape는 세로, 가로 순이라 출력은 가로×세로로 바꾼다
#     height, width = img.shape[:2]
#     print(f"{index}. 읽기 성공: {path} {width}×{height}")
#     # 파일 이름만 증거 폴더로 옮긴다
#     saved = os.path.join("evidence", os.path.basename(path))
#     same = save_and_matches(img, saved)
#     print(f"   저장 후 원본과 같은가: {same}")
#     # 조끼 색은 낮 사진에서 확인한다
#     if path.endswith("cctv_day.png"):
#         day = img
#
# # 조끼에서 색이 그대로인 칸이다. 순서는 파랑, 초록, 빨강
# bgr = day[126, 63]
# print(f"조끼 파랑 {bgr[0]} 초록 {bgr[1]} 빨강 {bgr[2]}")
# # 앞뒤를 뒤집으면 사람이 보는 빨강, 초록, 파랑 순서가 된다
# print(f"BGR: {bgr} → RGB: {bgr[::-1]}")

# import cv2
#
# # 주어진 데이터
# img = cv2.imread("data/cctv_day.png")
# points = {"안전모": (70, 112), "조끼": (70, 140), "창문": (250, 30)}   # (x, y)
# boxes = [(60, 106, 22, 94), (190, 148, 18, 69), (290, 190, 60, 70)]   # (x, y, w, h)
#
# # 배열은 세로, 가로 순서라 화면 끝을 자를 때 쓴다
# height, width = img.shape[:2]
#
# for name, (point_x, point_y) in points.items():
#     # 사진은 [행, 열]이라 y가 행이고 x가 열이다
#     pixel = img[point_y, point_x]
#     print(f"{name} (x={point_x}, y={point_y}) → {pixel}")
#
# for index, (box_x, box_y, box_w, box_h) in enumerate(boxes, start=1):
#     # (x, y, 너비, 높이)의 오른쪽 아래 끝은 시작에 크기를 더한 칸이다
#     box_x2 = box_x + box_w
#     box_y2 = box_y + box_h
#     # 시작이 화면 밖이면 0으로, 끝이 화면을 넘으면 가로·세로 끝으로 당긴다
#     left = max(box_x, 0)
#     top = max(box_y, 0)
#     right = min(box_x2, width)
#     bottom = min(box_y2, height)
#     # 잘린 구간만 잘라야 화면 안의 구역이 된다
#     crop = img[top:bottom, left:right]
#     # 원래 끝과 잘린 끝이 다르면 화면 밖으로 나갔다는 뜻이다
#     clipped = (left != box_x) or (top != box_y) or (right != box_x2) or (bottom != box_y2)
#     note = " ← 화면 밖 잘림" if clipped else ""
#     print(f"박스 {index}: ({box_x}, {box_y}, {box_x2}, {box_y2}) → {crop.shape}{note}")

# import cv2
#
# # 주어진 데이터
# img = cv2.imread("data/cctv_day.png")
# x, y = 70, 112                       # 원본의 안전모 좌표
#
# # 배열은 세로, 가로 순서라 반전 좌표를 계산할 때 쓴다
# height, width = img.shape[:2]
# # 원본 안전모 색을 나중에 같은지 비교하려고 먼저 읽는다
# origin = img[y, x]
# print(f"원본: ({x}, {y}) {origin}")
#
# # 가로 320을 640으로 키우는 배율이고, 세로는 같은 배율로 맞춘다
# scale = 640 / width
# big_w = 640
# big_h = int(height * scale)
# # 화면을 키우면 좌표도 같은 배율로 멀어진다
# big_x = int(x * scale)
# big_y = int(y * scale)
# # 늘린 화면의 그 칸은 보간 때문에 원본 색과 조금 달라질 수 있다
# big = cv2.resize(img, (big_w, big_h))
# print(f"640 화면: ({big_x}, {big_y}) {big[big_y, big_x]}")
#
# # 좌우 반전은 가로만 뒤집히므로 세로는 그대로다
# flip = cv2.flip(img, 1)
# flip_x = width - 1 - x
# flip_y = y
# # 뒤집기만 하면 색이 섞이지 않아 원본 픽셀과 같아야 한다
# same_flip = bool((origin == flip[flip_y, flip_x]).all())
# print(f"좌우 반전: ({flip_x}, {flip_y}) {same_flip}")
#
# # 180도는 가로와 세로가 함께 반대 끝이 된다
# rotated = cv2.rotate(img, cv2.ROTATE_180)
# rot_x = width - 1 - x
# rot_y = height - 1 - y
# same_rot = bool((origin == rotated[rot_y, rot_x]).all())
# print(f"180도 회전: ({rot_x}, {rot_y}) {same_rot}")
#
# # 키운 좌표를 배율로 나누면 원본 칸으로 돌아온다
# back_x = int(big_x / scale)
# back_y = int(big_y / scale)
# print(f"640 → 원본: {back_x == x and back_y == y}")
#
# # 반전 좌표에 같은 식을 다시 적용하면 원래 x가 된다
# undo_flip_x = width - 1 - flip_x
# undo_flip_y = flip_y
# print(f"반전 → 원본: {undo_flip_x == x and undo_flip_y == y}")
#
# # 180도 좌표도 같은 식으로 한 번 더 돌리면 원점이 된다
# undo_rot_x = width - 1 - rot_x
# undo_rot_y = height - 1 - rot_y
# print(f"180도 → 원본: {undo_rot_x == x and undo_rot_y == y}")

# import cv2
#
# # 주어진 데이터
# day = cv2.imread("data/cctv_day.png")
# photos = {"day": "data/cctv_day.png", "night": "data/cctv_night.png"}
# SCALE = 2
#
# # 마우스로 고르기 쉽게 주간 화면을 2배로 키운다
# view = cv2.resize(day, None, fx=SCALE, fy=SCALE)
# # 구역을 드래그한 뒤 Enter를 누르면 키운 화면 기준 박스가 나온다
# picked = cv2.selectROI("day", view)
# # 선택이 끝나면 창을 닫고 통계만 출력한다
# cv2.destroyAllWindows()
#
# # 박스는 시작 좌표와 너비, 높이로 돌아온다
# box_x, box_y, box_w, box_h = picked
# # 키운 화면의 칸을 2로 나누면 원본 사진의 좌표가 된다
# x1 = int(box_x / SCALE)
# y1 = int(box_y / SCALE)
# x2 = int((box_x + box_w) / SCALE)
# y2 = int((box_y + box_h) / SCALE)
# print(f"원본 좌표: [{x1}, {y1}, {x2}, {y2}]")
#
# for name, path in photos.items():
#     # 주간과 야간에서 같은 구역만 잘라 비교한다
#     image = cv2.imread(path)
#     zone = image[y1:y2, x1:x2]
#     # 밝기 평균은 색이 아니라 흑백 값으로 계산한다
#     gray = cv2.cvtColor(zone, cv2.COLOR_BGR2GRAY)
#     # 200 이상인 칸을 안전모처럼 밝은 픽셀로 센다
#     bright = int((gray >= 200).sum())
#     print(f"{name}: 평균 {gray.mean():.1f} 표준편차 {gray.std():.1f} 밝은 픽셀 {bright}")

# import json
# import cv2
#
# # 주어진 데이터
# img = cv2.imread("data/cctv_day.png")
# zones = {"위험구역": [180, 130, 310, 225], "통로": [0, 103, 170, 205]}
# sizes = [(320, 240), (640, 480), (480, 360)]      # (가로, 세로)
#
#
# def scale_box(box, base_size, image):
#     # 기준 가로·세로와 지금 화면의 가로·세로로 배율을 따로 구한다
#     base_w, base_h = base_size
#     height, width = image.shape[:2]
#     scale_x = width / base_w
#     scale_y = height / base_h
#     x1, y1, x2, y2 = box
#     # 1.5배처럼 나누어 떨어지지 않아도 반올림하면 정수 좌표가 된다
#     return [round(x1 * scale_x), round(y1 * scale_y), round(x2 * scale_x), round(y2 * scale_y)]
#
#
# # 카메라 이름, 기준 해상도, 구역 좌표를 한 딕셔너리로 묶는다
# config = {"camera": "day", "base_size": [img.shape[1], img.shape[0]], "zones": zones}
# # 한글 구역 이름이 보이도록 JSON 파일로 저장한다
# with open("zone_config.json", "w", encoding="utf-8") as file:
#     json.dump(config, file, ensure_ascii=False)
# # 다시 읽어 저장 전 딕셔너리와 같은지 확인한다
# with open("zone_config.json", encoding="utf-8") as file:
#     loaded = json.load(file)
# print(f"설정 파일 확인: {loaded == config}")
#
# # 기준 화면의 평균을 다른 크기와 비교하려고 모아 둔다
# base_means = {}
# for width, height in sizes:
#     # 같은 사진을 그 화면 크기로 맞춘다
#     view = cv2.resize(img, (width, height))
#     print((width, height))
#     for name, box in zones.items():
#         # 기준 좌표를 지금 화면의 좌표로 바꾼다
#         scaled = scale_box(box, loaded["base_size"], view)
#         x1, y1, x2, y2 = scaled
#         # 그 칸의 색 전체를 평균 내면 구역 밝기가 된다
#         mean = view[y1:y2, x1:x2].mean()
#         # 기준 해상도일 때의 평균이 비교 원본이다
#         if [width, height] == loaded["base_size"]:
#             base_means[name] = mean
#         # 원본과 2 이상 벌어지면 다시 확인해야 한다
#         status = "확인 필요" if abs(mean - base_means[name]) >= 2 else "일치"
#         print(f"  {name} {scaled} 평균 {mean:.1f} {status}")

# import cv2
#
# # 주어진 데이터 : 지점 이름 → (x, y)
# gray = cv2.imread("data/cctv_day.png", cv2.IMREAD_GRAYSCALE)
# points = {"안전모": (70, 112), "설비": (260, 180), "창문": (250, 30),
#           "출입문": (112, 280), "비상등": (320, 500)}
#
#
# def inside(x, y, w, h):
#     # 0 이상이고 가로·세로보다 작아야 화면 안의 칸이다
#     return x >= 0 and y >= 0 and x < w and y < h
#
#
# # 배열은 세로, 가로 순서라 화면 크기는 뒤를 가로로 쓴다
# height, width = gray.shape
# # 화면 안인 곳의 개수와, 좌표를 고쳐야 하는 이름을 모은다
# normal_count = 0
# fix_names = []
#
# for name, (x, y) in points.items():
#     # 화면 안이면 그 칸의 밝기로 상태를 정한다
#     if inside(x, y, width, height):
#         # 사진은 [행, 열]이라 y가 행이고 x가 열이다
#         value = int(gray[y, x])
#         # 200 이상은 밝음, 80 미만은 어두움, 그 사이는 보통이다
#         if value >= 200:
#             level = "밝음"
#         elif value < 80:
#             level = "어두움"
#         else:
#             level = "보통"
#         print(f"{name} ({x}, {y}) 밝기 {value} {level}")
#         # 화면 안 지점은 좌표가 정상이라 개수만 센다
#         normal_count += 1
#     else:
#         # 밖이면 가로와 세로를 바꿔 한 번 더 넣는다
#         swapped_x, swapped_y = y, x
#         # 바꾼 좌표가 화면 안이면 축만 뒤바뀐 기록으로 본다
#         if inside(swapped_x, swapped_y, width, height):
#             print(f"{name} ({x}, {y}) 가로·세로 뒤바뀜 의심 → ({swapped_x}, {swapped_y})")
#         else:
#             print(f"{name} ({x}, {y}) 화면 밖")
#         # 화면 밖이거나 축이 바뀐 곳은 수정 목록에 넣는다
#         fix_names.append(name)
#
# # 정상 개수와 고칠 지점 이름을 한 줄로 적는다
# print(f"정상 {normal_count}곳 / 수정 필요: {', '.join(fix_names)}")
#
# # 글 출력과 함께 흑백 사진을 창으로 연다
# cv2.imshow("cctv_day", gray)
# # 키를 누를 때까지 기다려야 창이 바로 닫히지 않는다
# cv2.waitKey(0)
# # 확인이 끝나면 사진 창을 닫는다
# cv2.destroyAllWindows()

# import cv2
#
# # 주어진 데이터 : 카메라 → (사진, 설치 상태, 그 화면에서 찾은 작업자 박스)
# base = cv2.imread("data/cctv_day.png")               # 바르게 설치된 기준 화면
# worker = base[106:200, 60:82]                         # 기준 화면의 작업자
# cameras = {"CAM01": ("data/cctv_day.png", "normal", (60, 106, 82, 200)),
#            "CAM02": ("data/cam_mirror.png", "mirror", (238, 106, 260, 200)),
#            "CAM05": ("data/cam_upside.png", "upside", (238, 40, 260, 134))}
#
#
# def fix_view(img, mode):
#     # 좌우가 뒤집힌 카메라는 가로만 되돌린다
#     if mode == "mirror":
#         return cv2.flip(img, 1)
#     # 180도로 설치된 카메라는 다시 180도 돌려 바로 세운다
#     elif mode == "upside":
#         return cv2.rotate(img, cv2.ROTATE_180)
#     # 바르게 설치된 화면은 그대로 둔다
#     return img
#
#
# def fix_box(box, mode, w, h):
#     # 박스는 왼쪽, 위, 오른쪽, 아래 순서다
#     x1, y1, x2, y2 = box
#     # 좌우 반전은 가로만 화면 끝에서 빼 되돌린다
#     if mode == "mirror":
#         return (w - x2, y1, w - x1, y2)
#     # 180도는 가로와 세로를 모두 반대 끝으로 보낸다
#     elif mode == "upside":
#         return (w - x2, h - y2, w - x1, h - y1)
#     # 정상 설치는 좌표도 그대로다
#     return (x1, y1, x2, y2)
#
#
# def judge_match(fixed, box):
#     # 보정한 화면이 기준 사진과 칸마다 같은지 본다
#     same_view = bool((fixed == base).all())
#     x1, y1, x2, y2 = box
#     # 고친 좌표로 자른 사람이 기준 작업자와 같은지 본다
#     same_worker = bool((fixed[y1:y2, x1:x2] == worker).all())
#     # 화면 일치와 작업자 일치를 함께 돌려준다
#     return same_view, same_worker
#
#
# # 배열은 세로, 가로 순서라 좌표 계산용 크기를 꺼낸다
# height, width = base.shape[:2]
# for name, (path, mode, box) in cameras.items():
#     # 그 카메라 사진을 읽어 설치 상태에 맞게 화면을 되돌린다
#     fixed = fix_view(cv2.imread(path), mode)
#     # 같은 방식으로 작업자 박스 좌표도 되돌린다
#     fixed_box = fix_box(box, mode, width, height)
#     print(f"{name} {mode}: {box} → {fixed_box}")
#     # 화면과 작업자가 각각 기준과 같은지 두 값을 받는다
#     same_view, same_worker = judge_match(fixed, fixed_box)
#     print(f"  화면 일치 {same_view} / 작업자 일치 {same_worker}")
#
# # CAM05는 화면만 바로 세우고 좌표는 뒤집힌 그대로 자른다
# upside = fix_view(cv2.imread(cameras["CAM05"][0]), "upside")
# raw_x1, raw_y1, raw_x2, raw_y2 = cameras["CAM05"][2]
# wrong = upside[raw_y1:raw_y2, raw_x1:raw_x2]
# # 잘못된 칸의 평균과 기준 작업자 평균을 소수 첫째 자리로 비교한다
# print(f"좌표를 안 고치면 평균 {wrong.mean():.1f} (작업자 {worker.mean():.1f})")

# import numpy as np
# import cv2
#
# # 주어진 데이터
# img = cv2.imread("data/cctv_day.png")
# zones = {"위험구역": (180, 130, 310, 225), "통로": (0, 103, 170, 205), "창문": (230, 10, 300, 50)}
# H = 160                              # 맞출 높이
#
# # 높이를 맞춘 조각과, 이어 붙일 때 구분선까지 넣은 목록이다
# pieces = []
# sheet_parts = []
# # 조각 사이 흰 줄은 높이 160, 폭 6이다
# gap = np.full((H, 6, 3), 255, dtype=np.uint8)
#
# for index, (name, (x1, y1, x2, y2)) in enumerate(zones.items()):
#     # 박스는 왼쪽, 위, 오른쪽, 아래라 행은 y, 열은 x로 자른다
#     crop = img[y1:y2, x1:x2]
#     # 지금 높이에 대한 160의 배율로 가로도 같이 키운다
#     old_h, old_w = crop.shape[:2]
#     new_w = round(old_w * H / old_h)
#     # OpenCV 크기는 가로, 세로 순서다
#     resized = cv2.resize(crop, (new_w, H))
#     print(f"{name} {crop.shape} → {resized.shape}")
#     pieces.append(resized)
#     # 첫 조각 앞에는 구분선을 넣지 않는다
#     if index > 0:
#         sheet_parts.append(gap)
#     sheet_parts.append(resized)
#
# # 조각과 흰 줄을 가로로 한 장에 붙인다
# sheet = np.hstack(sheet_parts)
# # 제출용 시트 사진을 같은 폴더에 저장한다
# cv2.imwrite("zone_sheet.png", sheet)
# print(f"시트: {sheet.shape}")
# # 시트 가로는 조각 가로의 합에 구분선 가로의 합을 더한 값이어야 한다
# piece_width = sum(piece.shape[1] for piece in pieces)
# gap_width = gap.shape[1] * (len(pieces) - 1)
# print(f"가로 길이 확인: {sheet.shape[1] == piece_width + gap_width}")

import os
import cv2

# 주어진 데이터 : 640×480 화면에서 나온 탐지 결과 (box = x, y, w, h)
img = cv2.imread("data/cctv_day.png")                # 원본 320×240
DETECT_W = 640
danger = (180, 130, 310, 225)                         # 원본 기준 위험구역
detections = [{"label": "사람", "score": 0.93, "box": (120, 212, 44, 188)},
              {"label": "사람", "score": 0.88, "box": (380, 296, 36, 136)},
              {"label": "설비", "score": 0.81, "box": (464, 286, 132, 118)},
              {"label": "사람", "score": 0.41, "box": (280, 120, 30, 80)},
              {"label": "사람", "score": 0.77, "box": (600, 360, 80, 160)}]


def restore_box(box, src_w, src_h, dst_w, dst_h):
    # (x, y, 너비, 높이)를 오른쪽 아래 끝 좌표로 바꾼다
    x, y, w, h = box
    x2 = x + w
    y2 = y + h
    # 640 화면 칸을 원본 가로·세로 비율로 나눈다
    x1 = round(x * dst_w / src_w)
    y1 = round(y * dst_h / src_h)
    x2 = round(x2 * dst_w / src_w)
    y2 = round(y2 * dst_h / src_h)
    # 원본 밖으로 나간 끝은 가장자리로 당긴다
    x1 = max(0, min(dst_w, x1))
    y1 = max(0, min(dst_h, y1))
    x2 = max(0, min(dst_w, x2))
    y2 = max(0, min(dst_h, y2))
    return (x1, y1, x2, y2)


def foot_of(box):
    # 발은 박스 아래쪽 가운데 칸이다
    x1, y1, x2, y2 = box
    return ((x1 + x2) // 2, y2)


def in_danger(point, zone):
    # 위험구역은 왼쪽, 위, 오른쪽, 아래를 모두 포함한다
    px, py = point
    zx1, zy1, zx2, zy2 = zone
    return zx1 <= px <= zx2 and zy1 <= py <= zy2


# 원본은 320×240이고 탐지 화면 가로는 640이라 세로는 480이다
height, width = img.shape[:2]
detect_h = height * DETECT_W // width
# 자른 작업자 사진을 넣을 폴더가 없으면 만든다
os.makedirs("evidence", exist_ok=True)
# 위험구역 안에 발이 있는 사람 수를 센다
intruders = 0

for index, item in enumerate(detections, start=1):
    # 신뢰도가 0.5보다 낮으면 사람으로 확정하지 않는다
    if item["score"] < 0.5:
        print(f"탐지 {index} 제외: 신뢰도 낮음 ({item['score']})")
        continue
    # 사람이 아닌 물체는 침범 판정에서 뺀다
    if item["label"] != "사람":
        print(f"탐지 {index} 제외: 사람 아님 ({item['label']})")
        continue
    # 640 박스 끝을 원본 좌표로 되돌리고 화면 안에 맞춘다
    box = restore_box(item["box"], DETECT_W, detect_h, width, height)
    # 발 위치가 위험구역 안이면 침범이다
    foot = foot_of(box)
    state = "침범" if in_danger(foot, danger) else "정상"
    if state == "침범":
        intruders += 1
    x1, y1, x2, y2 = box
    # 원본에서 그 사람만 잘라 증거로 남긴다
    crop = img[y1:y2, x1:x2]
    cv2.imwrite(os.path.join("evidence", f"detect_{index}.png"), crop)
    print(f"탐지 {index}: {box} 발 {foot} {state}")

# 침범 인원과 관리자가 확인할 조치를 한 줄로 적는다
print(f"[관리자 보고] 위험구역 안 작업자 {intruders}명. 설비 정지 상태와 출입 승인 여부를 확인하세요.")
