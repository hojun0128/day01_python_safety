# 목표: 입력을 비었는지 → 형식 → 범위 순서로 검사한다

# (1) 이름 검증
# name = input("이름: ").strip()

# if not name:
#     print("⚠️ 비어 있음")
# elif len(name) > 10:
#     print(f"⚠️ 너무 김 ({len(name)}자)")
# elif len(name) < 2:
#     print("⚠️ 너무 짧음")
# else:
#     print(f"✓ '{name}' 등록 가능")


# # (2) 카메라 ID 검증 : CAM 으로 시작하는가
# cam = input("카메라 ID: ").strip().upper()

# if cam[:3] == "CAM":
#     print(f"✓ {cam} 확인")
# else:
#     print("⚠️ CAM으로 시작해야 함")


# # (3) 점수 범위 검증
# score = int(input("점수 (0-100): "))

# if 0 <= score <= 100:
#     print("✓ 정상 범위")
# else:
#     print("⚠️ 범위 밖 입력")


# acess_judge.py
# name = input("이름: ").strip()
# has_id = input("출입증? ") == "y"
# hour = int(input("시간: ").split(":")[0])

# allowed = ["김안전", "이작업", "박관리"]
# denial = ""

# if name not in allowed: denial = "미등록"
#    denial = "미등록"
# elif not has_id: denial = "출입증 없음"
#    denial = "출입증 없음"
# elif not (6 <= hour <= 22): denial = "야간"
#     denial = "야간"

# print("X" + denial if denial else f"✓ {name} 진입 허용")

# access_judge.py

# name = input("이름: ").strip()
# has_id = input("출입증? ").strip().lower() == "y"
# hour = int(input("시간: ").split(":")[0])

# allowed = ["김안전", "이작업", "박관리"]
# denial = ""

# if name not in allowed:
#     denial = "미등록"
# elif not has_id:
#     denial = "출입증 없음"
# elif not (6 <= hour <= 22):
#     denial = "야간"

# print("X" + denial if denial else f"✓ {name} 진입 허용")

# alert_generator.py

# score = int(input("위험 점수: "))

# if score >= 90:
#     grade, icon = "매우위험", "🚨"
# elif score >= 70:
#     grade, icon = "위험", "🔴"
# elif score >= 50:
#     grade, icon = "주의", "🟡"
# else:
#     grade, icon = "정상", "⚪"
# # 
# print(f"{icon} {grade} ({score}점)")

# grade = input("등급 (A/B/C/D/F): ").upper()

# match grade:
#     case "A" | "B":
#         print("우수")
#     case "C":
#         print("보통")
#     case "D" | "F":
#         print("개선 필요")
#     case _:
#         print("미정")
# work_decision.py

# 작업 허가 판단 프로그램

# hour = int(input("현재 시각 (0~23): "))
# helmet = input("헬멧 착용 여부 (y/n): ").lower() == "y"
# risk = int(input("위험 점수 (0~100): "))

# # 작업 시간에 따른 위험 가중치
# factor = 1.0 if 9 <= hour < 18 else 1.5

# # 최종 위험 점수 계산
# adjusted = risk * factor

# print(f"\n최종 위험 점수: {adjusted:.1f}")

# if not helmet:
#     print("작업 불허: 안전장비 미착용")

# elif adjusted >= 80:
#     print("작업 불허: 위험 점수 초과")

# elif adjusted >= 50:
#     print("조건부 허가: 관리자 확인 필요")

# else:
#     print("작업 허가: 정상적으로 진행 가능")

# # User information
# name = "김안전"
# hour = 10
# has_id_card = True
# helmet = True
# vest = True
# risk_score = 75

# # Access control
# allowed = ["김안전", "이작업", "박관리"]

# denial = None

# if name not in allowed:
#     denial = "미등록 사용자"
# elif not (6 <= hour < 22):
#     denial = "야간 출입 금지"
# elif not has_id_card:
#     denial = "출입증 미소지"
# elif not (helmet and vest):
#     denial = "PPE"
# elif risk_score >= 80:
#     denial = "고위험"

# # Final result
# if denial:
#     print(f"출입 거부: {denial}")
# else:
#     print("출입 승인")

#safety_note/day03/helmet_judge.py

name = input("작업자 이름: ").strip()
helmet = input("안전모 착용 ? (y/n): ").strip().lower() == "y"
zone = input("작업 구역: ").strip()

high_zones = ["고소작업장", "크레인 하부"]

if not name:
    print("이름 없음")
elif helmet:
    print(f"{name} 착용 - 진입 허용")
elif zone in high_zones:
    print(f"{name} 고위험 구역 미착용")
else:
    print(f"{name} 미착용 - 착용 후 허용")