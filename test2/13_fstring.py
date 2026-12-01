# f-string으로 문자열 안에 변수 넣기
name = "김안전"
score = 75

# 문자열 연결 방식
msg1 = "이름: " + name + ", 점수: " + str(score)
print(msg1)

# f-string 방식 (권장)
msg2 = f"이름: {name}, 점수: {score}"
print(msg2)

# 소수점 자릿수 지정
average = 72.456
print(f"평균: {average:.2f}")
