# ------------------------------------------------------------
# 1) 리스트(list)
# 파이썬에서 가장 많이 쓰이는 "여러 값"을 담는 자료 구조이다.
# - 순서가 있다 (인덱스로 접근 가능)
# - 가변(mutable)하다: 원소를 추가/삭제/변경할 수 있다.
# - 대괄호 [ ] 로 표현한다.
foods = ["비빔밥", "김치찌개", "불고기"]    # 리스트 생성
print(foods[0], foods[-1])                # 인덱싱: 앞(0), 뒤(-1)
print(foods[0:2])                         # 슬라이싱: 구간 잘라내기

# 리스트 주요 메서드
# append(x): 끝에 요소 추가
# extend(iterable): 여러 개를 한 번에 뒤에 이어 붙임
# insert(i, x): 지정한 위치 i에 요소 삽입
# pop(): 마지막 요소 제거 후 반환 (pop(i): i번째 요소 제거 후 반환)
# remove(x): 값 x와 일치하는 첫 요소 제거
# clear(): 모든 요소 삭제
# sort(): 제자리 정렬 (리스트 자체가 바뀜)
# reverse(): 순서를 뒤집음

# [TODO] 코드 작성
foods.append("냉면")
foods.extend(["떡볶이", "튀김"])
foods.insert(1, "된장찌개")

print(foods)

# 정렬
# sort(): 원본을 정렬해버림
# sorted(): 원본은 그대로 두고, 정렬된 새 리스트를 반환
scores = [92, 70, 88, 100, 92]
scores.sort()                                        # 오름차순 정렬
print("sort:", scores)
print("sorted desc:", sorted(scores, reverse=True))  # 내림차순 새 리스트

# 복사
# 리스트는 참조(reference)로 다루어지므로 그냥 대입하면 같은 객체를 가리킨다.
# 독립적인 복사를 하려면 [:] 또는 list() 등을 사용해야 한다.
a = [1, 2, 3]
b = a                   # 같은 리스트를 공유
c = a[:]                # 얕은 복사(새 리스트)
a.append(4)
print("공유/복사 차이:", a, b, c)  # b는 같이 변하고, c는 변하지 않음

# ------------------------------------------------------------
# 2) 튜플(tuple)
# 튜플은 리스트와 비슷하지만 "불변(immutable)"이다.
# - 순서가 있다 (인덱스로 접근 가능)
# - 불변하다: 요소 추가/삭제/변경 불가
# - 소괄호 ( ) 로 표현한다.
# - 안전하게 묶어서 전달/반환할 때 자주 사용한다.

pos = (37.5665, 126.9780)                 # 서울 위도, 경도
print("위치:", pos[0], pos[1])
# pos[0] = 0  # 불변이므로 수정 시 에러 발생

# 패킹(Packing) & 언패킹(Unpacking)
# 패킹: 여러 값을 하나의 튜플이나 리스트로 묶는 것
# 언패킹: 묶인 값을 여러 변수로 풀어내는 것
lat, lng = pos
print("언패킹:", lat, lng)

# 확장 언패킹(*): 일부 요소를 한 변수에 묶어서 받기
nums = [10, 20, 30, 40, 50]
first, *middle, last = nums
print("확장 언패킹:", first, middle, last)

# ------------------------------------------------------------
# 3) 딕셔너리(dict)
# 딕셔너리는 "키(key) - 값(value)" 쌍으로 데이터를 저장하는 자료 구조이다.
# - 키로 값을 즉시 찾아낼 수 있다 (검색 속도가 빠름).
# - 키는 변경 불가능한(immutable) 자료형만 가능: str, int, tuple 등이 주로 쓰임.
# - 값은 어떤 자료형이든 상관 없음.
# - 중괄호 { } 안에 "키:값" 형태로 정의한다.

person = {"name": "홍길동", "age": 29, "city": "서울"}
print(person["name"], person.get("age"))       # 인덱싱처럼 접근
# print(person["job"])                         # KeyError
print(person.get("job", "직업 미정"))           # get: 키 없으면 None 또는 기본값 반환

# 값 갱신과 새로운 키-값 추가
person["age"] = 30
person["job"] = "데이터분석가"
print("updated:", person)

# 딕셔너리 순회
# keys(): 키만 꺼내기
# values(): 값만 꺼내기
# items(): (키, 값) 쌍으로 꺼내기

# [TODO] 코드 작성
for key in person.keys():
    print("key:", key)

for v in person.values():
    print("value: ", v)

for k, v in person.items():
    print (f"key: {k} item: {v}")
    

# 딕셔너리 병합 (파이썬 3.9+ 문법)
# | : 새 딕셔너리를 만들어 병합
# |= : 제자리에서 병합
base = {"name": "홍길동", "age": 30}
extra = {"city": "서울", "job": "데이터분석가"}
merged = base | extra
print("merged:", merged)
base |= {"age": 31}   # 같은 키는 갱신
print("in-place:", base)

# ------------------------------------------------------------
# 4) 집합(set)
# 집합은 "유일한 원소"의 모음이다.
# - 중복된 값은 자동으로 하나만 남는다.
# - 순서가 없다 (인덱싱 불가).
# - 주로 원소의 포함 여부 확인, 합집합/교집합/차집합 같은 수학적 연산에 쓰인다.
# - 중괄호 { }로 정의한다. (빈 집합은 set()으로 생성해야 함)

aud_a = {"김철수", "유관순", "박서준", "김철수"}  # '김철수'는 중복 → 자동 제거
aud_b = {"유관순", "최지우", "홍길동"}
print("A:", aud_a, "B:", aud_b)

# 집합 연산
print("합집합:", aud_a | aud_b)      # A ∪ B
print("교집합:", aud_a & aud_b)      # A ∩ B
print("차집합 A-B:", aud_a - aud_b)  # A - B
print("대칭차:", aud_a ^ aud_b)      # (A ∪ B) - (A ∩ B)

# 집합 메서드
# add(x): 원소 추가
# remove(x): 원소 제거 (없으면 에러)
# discard(x): 원소 제거 (없어도 에러 없음 → 안전)
# clear(): 모든 원소 삭제
s = {"강남", "홍대"}

# [TODO] 코드 작성
s.add("잠실")
s.remove("강남")
# s.remove("망원") # 존재하지 않는 값을 제거하려면 오류 발생
s.discard("망원") # 실제로 존재하지 않지만 에러 발생 안함 


# 5) 타입 변환 함수(생성자) 
# 빈 객체 생성 또는 다른 자료형을 원하는 타입으로 변환하기 위함이다.
# 주요 함수: list(), tuple(), set(), dict(), str(), int(), float(), bool(), range()
# 시퀀스 ↔ 시퀀스
print(list((1, 2, 3)))          # tuple -> list: [1, 2, 3]
print(tuple([1, 2, 3]))         # list -> tuple: (1, 2, 3)

# 중복 제거(집합 변환)
print(set([1, 1, 2, 3, 3]))     # {1, 2, 3}
print(sorted(set("banana")))    # ['a', 'b', 'n]  (문자 중복 제거 후 정렬)

# dict 만들기
pairs = [("name", "kim"), ("age", 30)]
print(dict(pairs))              # {'name': 'kim', 'age': 30}
print(dict([["x", 10], ["y", 20]]))  # 리스트 안에 [키,값] 쌍도 가능하다.


# ------------------------------------------------------------
# 6) 컴프리헨션(Comprehension)
# "반복문 + 조건문 + 새로운 리스트/딕셔너리/집합 생성"을
# 한 줄로 간결하게 표현하는 문법.
#
# 장점:
# - 코드가 짧고 읽기 쉽다.
# - 새로운 시퀀스를 만들 때 반복문을 여러 줄 쓰지 않아도 된다.
#
# 기본 형태:
# [표현식 for 변수 in 반복대상 if 조건]
#
# 종류:
# - 리스트 컴프리헨션: [식 ...]
# - 딕셔너리 컴프리헨션: {키식: 값식 ...}
# - 집합 컴프리헨션: {식 ...}

nums = [1, 2, 3, 4, 5, 6]

# 리스트 컴프리헨션 
# nums에서 짝수만 뽑아내고, 그 제곱값을 리스트로 만들기
# 일반 for문 ver
# even_squares = []
# for n in nums:
#     if n % 2 == 0:
#         even_squares.append(n*n)
#
# 컴프리헨션 ver
even_squares = [n*n for n in nums if n % 2 == 0]
print("짝수 제곱:", even_squares)

# 문자열 다듬기 + 조건 걸기
names = ["  kim  ", "LEE", "park  ", "Lee  "]

# strip(): 양쪽 공백 제거
# lower(): 소문자로 변환
# [TODO] 코드 작성
# print("정규화:", normalized)
normalized = [n.strip().lower() for n in names]
print("정규화:", normalized)

# 위에서 정규화된 이름 중 길이가 3 이상인 것만 대문자로
# [TODO] 코드 작성
# print("대문자 3자 이상:", upper_3plus)
upper_3plus = [n.upper() for n in normalized if len(n) >= 4]

# 딕셔너리 컴프리헨션
# 이름의 길이를 딕셔너리로 만들기 → {이름: 길이}
name_len = {n: len(n) for n in ["김민수", "이서연", "박서준"]}
print("이름→길이:", name_len)

# 집합(set) 컴프리헨션
# 이메일 주소 리스트에서 도메인 부분만 추출해 "중복 없는 집합" 만들기
emails = ["minsu@hello.com", "seo@hello.com", "minsu@hello.com", "park@lab.kr"]
domains = {e.split("@")[1] for e in emails}
print("domains:", domains)

# 중첩 컴프리헨션 (2중 for문 한 줄로 쓰기)
# 행렬(2차원 리스트)을 1차원 리스트로 평탄화(flatten)하기
# 일반 for문 ver
# flatten = []
# for row in matrix:
#     for x in row:
#         flatten.append(x)
#
# 컴프리헨션 ver
matrix = [[1, 2], [3, 4], [5, 6]]
flatten = [x for row in matrix for x in row]
print("flatten:", flatten)
# (주의) 너무 복잡하게 쓰면 가독성이 떨어진다.


# ------------------------------------------------------------
# 7) 실습: 영화 관람객 명단 - 중복 제거 & 관람 횟수 세기
# - 관람객 리스트가 주어지면(중복 포함), 중복 없이 명단 만들기
# - 각 사람이 몇 번 관람했는지 딕셔너리로 세기
# - 많이 본 순으로 정렬해 Top-N 출력

def normalize_names(raw):
    # 공백 제거 + 소문자 통일. 
    # [TODO] 코드 작성
    return [name.strip().lower() for name in raw]

def unique_sorted(names):
    # 중복 제거 후 정렬. set으로 중복 제거, sorted로 정렬.
    # [TODO] 코드 작성
    return sorted(set(names))

def count_views(names):
    # 제어문을 이용한 순수 카운팅 로직
    # 딕셔너리 반환 예 { "김민수" : n, "이서연" : m, ... }
    # [TODO] 코드 작성
    counts = {}
    for n in names:
        if n in counts:
            counts[n] += 1
        else:
            counts[n] = 1

    return counts

def rank_top_n(counts, n):
    # 값 기준 내림차순, 동률 시 이름 오름차순으로 정렬
    # sorted 함수에 key=lambda kv: (-kv[1], kv[0]) 와 같이 전달 가능
    # lambda란? 간단한 함수를 이름 없이 한 줄로 표현 (함수의 축약형)
    # [TODO] 코드 작성
    ranking = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return ranking[:n] 

# 입력
viewers = [
    "김민수", "이서연", "김민수", "박서준", "이서연",
    "김민수", "홍길동", "  LEE  ", "lee", "박서준",
    "김민수", "이서연", "한가인", "전지현", "김민수",
    "이병헌", "송강호", "전지현", "한가인", "이병헌",
    "lee", "김민수", "김민수", "박서준", "최지우",
    "전지현", "송강호", "이서연", "  kim  ", "KIM"
]

# 정규화
norm = normalize_names(viewers)
print("정규화:", norm)

# 중복 제거된 명단
uniq = unique_sorted(norm)
print("관람객(중복 제거):", uniq)

# 관람 횟수 집계
counts = count_views(norm)
print("관람 횟수:", counts)

# 랭킹 및 Top-2
top2 = rank_top_n(counts, 2)
print("Top2:", top2)