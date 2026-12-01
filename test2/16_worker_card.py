# 작업자 정보 카드
worker_id = input("작업자 ID: ")
worker_name = input("이름: ")
worker_age = int(input("나이: "))
safety_score = int(input("안전 점수: "))

print("=" * 40)
print(f"   ID    : {worker_id}")
print(f"   이름  : {worker_name}")
print(f"   나이  : {worker_age}세")
print(f"   점수  : {safety_score}점 ({safety_score // 20}등급)")
print("=" * 40)
