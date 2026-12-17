# import numpy as np
# import cv2
#
# # 주어진 데이터
# img = cv2.imread("data/cctv_day.png")
# vest_box = (60, 120, 80, 170)        # 작업자 1 조끼 (x1, y1, x2, y2)
# floor_box = (20, 215, 150, 235)      # 바닥
#
# # 조끼 색을 대표하는 칸이다. 앞에서 확인한 조끼 위치다
# sample_x, sample_y = 70, 140
# # 비슷한 색은 색상·채도·명도로 비교해야 한다
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# # 사진은 [행, 열]이라 y가 행이고 x가 열이다
# hue, sat, val = [int(channel) for channel in hsv[sample_y, sample_x]]
# print(f"조끼 H {hue} S {sat} V {val}")
#
# # 조끼 주황은 색상 5~20, 채도·명도 120 이상으로 잡는다
# lower = np.array([5, 120, 120])
# upper = np.array([20, 255, 255])
# # 범위 안인 칸만 255로 남긴다
# mask = cv2.inRange(hsv, lower, upper)
#
# # 마스크가 잡은 칸 수와 화면 전체에서의 비율이다
# total = cv2.countNonZero(mask)
# ratio = total / mask.size * 100
# print(f"전체 {total}픽셀 ({ratio:.2f}%)")
#
#
# def covered_ratio(box):
#     # 박스는 왼쪽, 위, 오른쪽, 아래라 행은 y, 열은 x로 자른다
#     x1, y1, x2, y2 = box
#     part = mask[y1:y2, x1:x2]
#     # 그 구역에서 마스크가 잡은 칸의 비율이다
#     return cv2.countNonZero(part) / part.size * 100
#
#
# print(f"조끼 영역 {covered_ratio(vest_box):.0f}%")
# print(f"바닥 영역 {covered_ratio(floor_box):.0f}%")
# # 마스크가 통과한 색만 원본에 남긴다
# vest_only = cv2.bitwise_and(img, img, mask=mask)
# # 조끼 색만 남은 그림을 같은 폴더에 저장한다
# cv2.imwrite("vest_only.png", vest_only)

# import numpy as np
# import cv2
#
# # 주어진 데이터
# photos = {"day": cv2.imread("data/cctv_day.png"), "night": cv2.imread("data/cctv_night.png")}
# vests = [(60, 120, 80, 170), (190, 160, 206, 195)]     # 조끼 두 벌 (x1, y1, x2, y2)
# v_list = [120, 80, 40, 20]                             # 시험할 V 하한
# TOTAL = 1560                                           # 조끼 두 벌의 칸 수
#
# # 조끼 색을 읽는 칸은 낮과 밤이 같다
# sample_x, sample_y = 70, 140
# for name, image in photos.items():
#     # 비슷한 색 비교를 위해 색상·채도·명도로 바꾼다
#     hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
#     # 사진은 [행, 열]이라 y가 행이고 x가 열이다
#     print(f"{name} 조끼 HSV {hsv[sample_y, sample_x]}")
#
# # 낮과 밤 모두 조끼의 95% 이상을 잡은 V 하한만 모은다
# passed = []
# for limit in v_list:
#     # 이 하한이 두 사진에서 모두 통과했는지 표시한다
#     both_ok = True
#     for name, image in photos.items():
#         # 사진마다 색 공간이 달라 각각 HSV로 만든다
#         hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
#         # 색상 5~20, 채도 120 이상, 명도는 시험 중인 하한부터다
#         lower = np.array([5, 120, limit])
#         upper = np.array([20, 255, 255])
#         mask = cv2.inRange(hsv, lower, upper)
#         # 조끼 박스 안에서 잡힌 칸만 더한다
#         inside = 0
#         for x1, y1, x2, y2 in vests:
#             inside += cv2.countNonZero(mask[y1:y2, x1:x2])
#         # 조끼 밖에서 잡힌 칸은 전체에서 조끼 안을 뺀 수다
#         outside = cv2.countNonZero(mask) - inside
#         print(f"V {limit:3d} {name:<5} 조끼 {inside:4d} / {TOTAL} 조끼 밖 {outside}")
#         # 한 사진이라도 95%에 못 미치면 그 하한은 탈락이다
#         if inside < TOTAL * 0.95:
#             both_ok = False
#     if both_ok:
#         passed.append(limit)
#
# print(f"통과한 V 하한: {passed}")
# # 통과한 값 중 가장 큰 하한이 어두운 픽셀을 가장 많이 거른다
# chosen = max(passed)
# print(f"선택: {chosen} - 낮과 밤의 조끼를 찾으면서 어두운 픽셀은 가장 많이 거른다")

# import numpy as np
# import cv2
#
# # 주어진 데이터
# img = cv2.imread("data/cctv_day.png")
# zones = {"위험구역": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]],
#          "통로": [[0, 103], [170, 103], [170, 205], [0, 205]]}
#
#
# def zone_mask(image, points):
#     # 사진과 같은 크기의 빈 마스크라야 꼭짓점이 같은 칸을 가리킨다
#     mask = np.zeros(image.shape[:2], dtype=np.uint8)
#     # 꼭짓점은 정수 좌표여야 다각형을 채울 수 있다
#     polygon = np.array(points, dtype=np.int32)
#     # 255로 채워야 나중에 조끼 마스크와 겹칠 수 있다
#     cv2.fillPoly(mask, [polygon], 255)
#     return mask
#
#
# # 조끼 주황은 색상 5~20, 채도·명도 120 이상이다
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# lower = np.array([5, 120, 120])
# upper = np.array([20, 255, 255])
# vest = cv2.inRange(hsv, lower, upper)
#
# # 두 구역을 합쳐 밖과 저장용 그림을 만든다
# union = np.zeros(img.shape[:2], dtype=np.uint8)
# for name, points in zones.items():
#     # 꼭짓점으로 그 구역만 칠한 마스크다
#     area = zone_mask(img, points)
#     # 구역이면서 조끼 색인 칸만 남긴다
#     both = cv2.bitwise_and(area, vest)
#     count = cv2.countNonZero(both)
#     # 넓이는 칠해진 칸 수고, 비율은 그중 조끼 색이다
#     space = cv2.countNonZero(area)
#     ratio = count / space * 100
#     print(f"{name} 넓이 {space} 조끼 색 {count} ({ratio:.1f}%)")
#     # 다음 구역과 겹치지 않게 합집합으로 누적한다
#     union = cv2.bitwise_or(union, area)
#
# # 조끼 색인데 어느 구역에도 안 들어간 칸이다
# outside = cv2.countNonZero(vest) - cv2.countNonZero(cv2.bitwise_and(vest, union))
# print(f"구역 밖 조끼 색: {outside}")
# # 두 구역 밖은 검게 지워 구역만 남긴다
# zones_only = cv2.bitwise_and(img, img, mask=union)
# cv2.imwrite("zones_only.png", zones_only)

import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]
RED = (0, 0, 255)                    # B, G, R


def draw_zone(image, zone_points, label, color):
    # 호출한 원본은 그대로 두고 사본에만 그린다
    view = image.copy()
    # 색을 칠한 뒤 원본과 섞으려면 사본이 하나 더 필요하다
    overlay = view.copy()
    # 꼭짓점은 정수여야 다각형이 채워진다
    polygon = np.array(zone_points, dtype=np.int32)
    cv2.fillPoly(overlay, [polygon], color)
    # 색 30%와 원본 70%를 섞으면 구역 안만 반투명해진다
    view = cv2.addWeighted(overlay, 0.3, view, 0.7, 0)
    # 경계는 섞지 않고 두께 2로 분명히 그린다
    cv2.polylines(view, [polygon], True, color, 2)
    # 글자 크기를 알아야 이름 배경을 맞출 수 있다
    font = cv2.FONT_HERSHEY_SIMPLEX
    (text_w, text_h), baseline = cv2.getTextSize(label, font, 0.5, 1)
    # 이름은 구역의 왼쪽 위, 구역 바로 위에 둔다
    left, top = zone_points[0]
    cv2.rectangle(view, (left, top - text_h - baseline - 4), (left + text_w + 4, top), color, -1)
    cv2.putText(view, label, (left + 2, top - baseline - 2), font, 0.5, (255, 255, 255), 1)
    return view


# 그리기 전 원본을 기억해야 픽셀이 바뀌었는지 비교할 수 있다
kept = img.copy()
# 관제 화면은 사본이라 원본 파일 내용은 유지된다
view = draw_zone(img, points, "위험구역", RED)
print(f"원본 유지: {bool((img == kept).all())}")
# 구역 안 칸이 빨강 쪽으로 섞였는지 본다
inside_x, inside_y = 225, 180
print(f"구역 안 ({inside_x}, {inside_y}): {kept[inside_y, inside_x]} → {view[inside_y, inside_x]}")
# 구역 밖 칸은 그대로여야 한다
outside_x, outside_y = 100, 50
print(f"구역 밖 ({outside_x}, {outside_y}): {kept[outside_y, outside_x]} → {view[outside_y, outside_x]}")
# 경계와 이름이 들어간 관제 화면을 저장한다
cv2.imwrite("zone_view.png", view)
