age_text = input("나이: ")
print(age_text, type(age_text))

# 문자열을 정수로 변환한 뒤 계산
age = int(age_text)
print("5년 후 나이:", age + 5)

# 점수 2개를 입력받아 평균을 계산
s1 = int(input("1차 점수: "))
s2 = int(input("2차 점수: "))
print(f"평균: {(s1 + s2) / 2}")
