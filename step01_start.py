# ------------------------------------------------------------
# 1) print 함수
# print()는 괄호 안 값을 표준출력(콘솔)에 내보내는 함수
# 문자열 리터럴은 '' 또는 ""로 감싸고, 줄 끝엔 기본적으로 줄바꿈(\n)을 붙여서 출력
print("Hello, HelloWorldLabs!")
print('안녕하세요 Sheep 입니다')    # 작은따옴표도 가능
print("""여러 줄
문자열도
출력 가능""")  # 큰따옴표 3개는 여러 줄 문자열

# 이스케이프 시퀀스: \n(개행), \t(탭), \\(\), \"(" 출력), \'(' 출력)
print("한 줄\n두 줄")
print("이름:\t홍길동")

# sep, end 옵션
# sep: 여러 값을 출력할 때 사이에 들어가는 구분자(기본은 공백 하나)
# end: 줄 끝에 무엇을 붙일지(기본은 "\n")
print("010", "1234", "5678", sep="-")  # 010-1234-5678
print("Welcome To", end=" ")
print("HelloWorldLabs")                 # 같은 줄에 이어짐

# ------------------------------------------------------------
# 2) 변수와 자료형
# 변수는 값을 저장하는 이름표. = 는 대입 연산자(오른쪽 값을 왼쪽 이름에 넣음).
# 파이썬은 동적 타이핑이라 타입을 미리 적지 않음. 값에 의해 타입이 결정됨.
company = "HelloWorldLabs"   # str(문자열)
teacher = "Sheep"            # str
year = 2025                  # int(정수)
pi = 3.14                    # float(실수)
print(company, teacher, year, pi)

# type()는 현재 변수 타입을 알려줌
print(type(company), type(year), type(pi))  # <class 'str'> <class 'int'> <class 'float'>

# 같은 변수에 다시 대입하면 덮어쓰기
year = 2030
print("업데이트된 year:", year)

# ------------------------------------------------------------
# 3) 숫자 연산과 내장 함수
# +, -, *, /, //, %, ** 지원. / 는 항상 float 결과
a, b = 10, 3
print("덧셈:", a + b)
print("뺄셈:", a - b)
print("곱셈:", a * b)
print("나눗셈:", a / b)           # 3.333...
print("몫:", a // b, "나머지:", a % b, "제곱:", a ** b)

# abs(x): 절댓값, round(x, ndigits): 반올림, pow(a, b): a**b와 동일
print("절댓값:", abs(-7))
print("반올림(둘째자리):", round(3.14159, 2))
print("거듭제곱:", pow(2, 10))

# ------------------------------------------------------------
# 4) 문자열 다루기
msg = "안녕하세요 HelloWorldLabs"
# 인덱싱, 슬라이싱
# 문자열은 시퀀스이므로 [index]로 글자 접근 (0부터 시작)
print(msg[0])        # 첫 글자
print(msg[-1])       # 마지막 글자
print(msg[0:5])      # 앞 5글자
print(msg[6:])       # 6부터 끝까지
print(msg[:5])       # 처음부터 4까지

# 결합과 반복
first, last = "홍", "길동"
full_name = first + last
print("이름:", full_name)
print("Sheep! " * 3)

# f-string: 값 끼워넣기
age = 25
print(f"{full_name}님의 나이는 {age}살입니다.")
# 표현식도 가능
x, y = 2, 3
print(f"x + y = {x + y}")  
print(f"{x + y = }")  

# ------------------------------------------------------------
# 5) 형변환(str ↔ int ↔ float)
s = "42"
n = int(s)           # "42" -> 42
print(n, type(n))

m = str(1234)        # 1234 -> "1234"
print(m, type(m))

print(int(3.9))      # 3.9 -> 3 (버림)
print(float(7))      # 7 -> 7.0

# ------------------------------------------------------------
# 에러 발생 확인
# 문법 오류 SyntaxError
# print('hello'
# 파이썬은 대소문자 구분. 정의되지 않은 이름 사용 시 NameError 발생.
# name = "홍길동"
# print(Name)  

# ------------------------------------------------------------
# 실습) 주민등록번호에서 생년월일·성별코드 추출
rrn = "000101-3XXXXXX"

# 출력 > 생년월일: 000101 성별코드: 3 
# [TODO] 코드 작성
birth = rrn[:6]
gender_code = rrn[7]

print(f"생년월일: {birth} 성별코드: {gender_code}")

# 출력 > 출생 연:00, 월:01, 일:01, 성별코드:3
# [TODO] 코드 작성
year = rrn[:2]
month = rrn[2:4]
day = rrn[4:6]
print(f"출생 연: {year}, 월: {month}, 일: {day}, 성별코드: {gender_code}")

# 출력 > 주민등록번호 000101-3XXXXXX 은 00년 01월 01일 출생, 성별코드 3 입니다.
# [TODO] 코드 작성
print(f"주민등록번호 {rrn} 은 {year}년 {month}월 {day}일 출생, 성별코드 {gender_code} 입니다.")
