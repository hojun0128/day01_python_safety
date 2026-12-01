# score_processing.py
score = int(input("위험 점수 (0-100): "))

# 백분율 / 등급 / 텍스트 변환
percent = float(score)
grade = score // 20
risk_text = "점수: " + str(score)

print("백분율 형태:", percent)
print("등급:", grade)
print(risk_text)

# 두 작업자 점수의 평균과 최댓값
s1 = int(input("작업자 1 점수: "))
s2 = int(input("작업자 2 점수: "))
print(f"평균: {(s1 + s2) / 2}, 최대: {max(s1, s2)}")