# ------------------------------------------------------------
# 1) 조건식과 bool 타입
# - 조건문(if, elif, while 등)에는 조건식이 들어가야 한다.
# - 조건식은 결과가 True 또는 False인 식이다.
# - 파이썬에서 True/False를 표현하는 자료형을 bool 타입이라고 부른다.
#   예) bool 값: True, False
#   type(True) → <class 'bool'>
# - 비교/논리 연산의 결과는 모두 bool(True/False)이다.

print(type(True), type(False))  # <class 'bool'> <class 'bool'>
print(10 > 5)                   # True
print(3 == 7)                   # False

# ------------------------------------------------------------
# 2) if / elif / else 와 비교 연산
# 비교 연산: >, >=, <, <=, ==(같다), !=(다르다)
# 파이썬은 체인 비교(70 <= score < 90)도 지원해서 가독성이 좋다.

def grade_from_score(score):
    """점수(0~100)를 받아 학점(A~D)을 문자열로 반환"""
		
		# [TODO] 코드 작성
    if score >= 90: 
        return "A"
    elif 80 <= score < 90:
        return "B"
    elif 70 <= score < 80:
        return "C"
    else: return "D"

score = 87
print(f"[if] 점수 {score}점 → 학점 {grade_from_score(score)}")

# Truthy / Falsy
# 조건식에는 bool 값만 필요한 것이 아니라, 값 자체를 평가해
# True로 간주되면 실행, False로 간주되면 건너뛴다.
# 지금까지 배운 것 중 Falsy:
# - 숫자 0 (정수 0, 실수 0.0)
# - 빈 문자열 ""
# - None (값이 없음)
# 즉, 값이 비어있거나 0이면 False, 뭔가 있으면 True
# 컬렉션의 경우에도 값이 비어있으면 false

def check_value(x):
    if x:
        print(f"{x!r} → Truthy (참으로 간주)")
    else:
        print(f"{x!r} → Falsy (거짓으로 간주)")

check_value(0)       # Falsy
check_value(0.0)     # Falsy
check_value("")      # Falsy
check_value("Hello") # Truthy
check_value(None)    # Falsy


# ------------------------------------------------------------
# 3) 논리 연산자
# - and : 양쪽이 모두 True일 때만 True
# - or  : 한쪽이라도 True면 True
# - not : True/False를 뒤집음

def is_young_student(age, is_student):
    """20대이고 동시에 학생인지 검사"""
    return (age >= 20 and age < 30) and is_student

age = 22
is_student = True
if is_young_student(age, is_student):
    print("[logic] 20대 학생 맞음")

# in / not in : 어떤 값이 시퀀스(문자열 등)에 포함되는지 확인
# - "Labs" in "HelloWorldLabs" → True
# - "Python" not in "HelloWorldLabs" → True

def contains_labs(name):
    """문자열에 'Labs'가 포함되어 있는지 검사"""
    return "Labs" in name

company = "HelloWorldLabs"
if contains_labs(company):
    print("[in] 회사명에 'Labs' 포함")


# ------------------------------------------------------------
# 4) for 반복
# - for 문은 순서가 있는 것(시퀀스)을 앞에서부터 하나씩 꺼내며 반복한다.
# - for 변수명은 관습적으로 i, j 같은 짧은 이름을 많이 쓰지만,
#   무슨 의미인지 드러나는 이름을 쓰면 가독성이 더 좋아진다.

# range(start, stop[, step]) : start부터 시작해 stop 직전까지 증가(감소)
def print_numbers(n):
    """1부터 n까지 번호를 출력"""
    # [TODO] 코드 작성
    for i in range(1, n+1):
        print(i)

def print_chars(text):
    """문자열의 각 글자를 한 글자씩 출력"""
    # [TODO] 코드 작성
    for i in range(0, len(text)):
        print(text[i])
    for ch in text:
        print(ch)

# 호출 예시
print_numbers(5)
print_chars("Hi!")

# ------------------------------------------------------------
# 5) while 반복
# - while 조건식이 True인 동안 반복을 계속한다.
# - 반드시 반복을 끝낼 변화가 있어야 무한 루프가 되지 않는다.
# - break    : 반복을 즉시 종료 (탈출)
# - continue : 이번 회차만 건너뛰고 다음 회차로 넘어감

def countdown(start):
    """start부터 0까지 카운트다운 (2는 출력 생략, 1에서 탈출)"""
    n = start
    # [TODO] 코드 작성
    while n >= 0:
        if n == 2:
            n -= 1
            continue
        print("[while] 카운트: ", n)
        if n == 1:
            break
        n -= 1

countdown(5)

# - while-else : while이 break 없이 "정상 종료"되면 else 블록 실행
#                (조건이 False가 되어 종료될 때)
def simple_timer(n):
    """
    n부터 1까지 감소 출력.
    break 없이 정상 종료되면 else 블록이 실행된다.
    """
    while n > 0:
        print("[while] n:", n)
        n -= 1
        # if n == 1:
        #     break
    else:
        print("[while-else] 정상 종료")

simple_timer(3)

# ------------------------------------------------------------
# 6) for-else: 찾기 패턴에 유용 (못 찾으면 else)
# - for에서 원하는 값을 찾으면 보통 break로 종료한다.
# - 만약 끝까지 순회했는데 한 번도 break가 없었다면(=못 찾았다면) else가 실행된다.

def find_target_in_range(start, end, target):
    """
    start~end 범위에서 target을 찾으면 즉시 종료,
    끝까지 못 찾으면 else 블록 실행.
    """
    for i in range(start, end + 1):
        if i == target:
            print("[for] 찾았다:", target)
            break
    else:
        # break가 한 번도 실행되지 않았을 때만 도달
        print("[for-else] 못 찾음")

find_target_in_range(1, 10, 7)   # 찾음
find_target_in_range(1, 5, 9)    # 못 찾음

# ------------------------------------------------------------
# 7) match-case (파이썬 3.10+) : 다중 분기 가독성 향상
# - 여러 경우(분기)를 깔끔하게 나열하는 최신 문법.
# - 기본 형태: 
#       match 값:
#           case 패턴1: ...
#           case 패턴2: ...
#           case _:     ...   # 어떤 패턴도 안 맞을 때(기본값)
# - 특징:
#   * 위에서부터 차례대로 "처음으로 매칭되는 case 하나만" 실행된다. (fall-through 없음)
#   * case "_" 는 '기본(default)' 역할
#   * 파이썬 3.10 이상에서만 지원 → 3.9 이하에서는 if/elif/else를 사용

def run_atm_once(balance, cmd, amount=0):
    """
    ATM 한 번 동작.
      balance: 현재 잔액(정수)
      cmd    : "입금" / "출금" / "조회" (그 외는 안내)
      amount : 입·출금 금액(정수, 기본 0) — "입금"/"출금"에서만 사용
    반환: 처리 후 잔액(정수)
    """

    # 공통 선검사(가드 절): 금액이 필요한 명령인데 양수가 아니면 즉시 종료
    if cmd in ("입금", "출금") and amount <= 0:
        print("[ATM] 금액이 올바르지 않습니다(양수 필요)")
        return balance

    # 명령 분기
    match cmd:
        case "입금":
            print(f"[ATM] 입금 {amount}원")
            return balance + amount

        case "출금":
            if amount <= balance:
                print(f"[ATM] 출금 {amount}원")
                return balance - amount
            else:
                print("[ATM] 잔액 부족")
                return balance

        case "조회":
            print(f"[ATM] 잔액 {balance}원")
            return balance

        case _:
            print("[ATM] 지원하지 않는 메뉴")
            return balance


bal = 20000
bal = run_atm_once(bal, "입금", 15000)   # 35000
bal = run_atm_once(bal, "조회")          # 35000 출력
bal = run_atm_once(bal, "출금", 7000)    # 28000
bal = run_atm_once(bal, "출금", 0)       # 금액 선검사에 걸림(양수 필요)
bal = run_atm_once(bal, "출금", 50000)   # 잔액 부족
bal = run_atm_once(bal, "조회")          # 최종 잔액 출력
bal = run_atm_once(bal, "테스트")


# ------------------------------------------------------------
# 8) 실습: 가위바위보 한 판 
# [random 모듈]
# - import random        : 모듈 가져오기
# - random.randint(a,b)  : a 이상 b 이하 정수 하나를 무작위로 반환 (양끝 포함)
import random

def valid_choice(user):
    """입력이 '가위/바위/보'인지 확인"""
    # [TODO] 코드 작성
    # if user != "가위"|"바위"|"보":
    #     print("잘못된 입력입니다.")
    return (user=="가윅" or user=="바위" or user=="보")

def num_to_rps(n):
    """정수 0/1/2 를 '가위/바위/보'로 매핑"""
    # [TODO] 코드 작성
    if n == 0 :
        return "가위"
    elif n == 1 : 
        return "바위"
    elif n == 2 :
        return "보"
     
def decide_winner(player, cpu):
    """가위바위보 판정: player 기준 '승/무/패' 반환"""
    # [TODO] 코드 작성
    # match player:
    #     case "가위":
    #         if cpu == "가위":
    #             print(f"당신: {player}, 컴퓨터: {cpu} -> 무")
    #         elif cpu == "바위":
    #             print(f"당신: {player}, 컴퓨터: {cpu} -> 패")
    #         else : 
    #             print(f"당신: {player}, 컴퓨터: {cpu} -> 승")
    #     case "바위":
    #         if cpu == "가위":
    #             print(f"당신: {player}, 컴퓨터: {cpu} -> 승")
    #         elif cpu == "바위":
    #             print(f"당신: {player}, 컴퓨터: {cpu} -> 무")
    #         else : 
    #             print(f"당신: {player}, 컴퓨터: {cpu} -> 패")
    #     case "보":
    #         if cpu == "가위":
    #             print(f"당신: {player}, 컴퓨터: {cpu} -> 패")
    #         elif cpu == "바위":
    #             print(f"당신: {player}, 컴퓨터: {cpu} -> 승")
    #         else : 
    #             print(f"당신: {player}, 컴퓨터: {cpu} -> 무")
    if player == cpu :
        return "무"
    if (player == "가위" and cpu == "보") or \
        (player == "바위" and cpu == "가위") or \
        (player == "보" and cpu == "바위"):
        return "승"
    return "패"
                
def rps_round(user):
    """
    가위바위보 한 판 실행 (컴퓨터는 무작위 선택).
    반환 문자열 예: '당신:가위, 컴퓨터:보 → 승'
    """
    if not valid_choice(user):
        return "가위/바위/보 중에서 선택"
    cpu = num_to_rps(random.randint(0, 2))   # 0,1,2 중 하나 → 가위/바위/보
    result = decide_winner(user, cpu)
    return f"당신:{user}, 컴퓨터:{cpu} → {result}"

print(rps_round("가위"))
print(rps_round("바위"))
print(rps_round("보"))
print(rps_round("안녕"))

# 입력 버전: q로 종료
# [input 함수]
# - input("메시지")는 콘솔에서 사용자의 한 줄 입력을 '문자열'로 반환한다.
# - 사용자가 Enter를 누를 때까지 대기(블로킹)한다.
# - 숫자 계산이 필요하면 int(...), float(...) 등으로 형 변환이 필요하다.

def play_rps():
    print("\n=== 가위바위보 (q로 종료) ===")
    while True:
        user = input("당신의 선택(가위/바위/보): ")
        if user in ("q", "Q"):
            print("게임 종료")
            break
        print(rps_round(user))

# 입력 버전 실행
# play_rps()