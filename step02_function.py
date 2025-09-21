# ------------------------------------------------------------
# 1) 함수 정의와 호출, 리턴값
# 함수 정의 :
#   def 함수이름(매개변수1, 매개변수2, ...):
#       """도움말(Docstring)"""
#       처리 로직...
#       return 결과값
# 함수 호출 :
#   함수이름(인자1, 인자2, ...)

# 정의
def greet(name):
    # 문서화용 설명, 함수 정의 바로 다음 줄에 위치하면, 함수의 설명 문자열로 인식
    # 1. 함수가 하는 일 한 줄 요약
    # 2. 매개변수, 반환값, 예시 등 상세 설명
    """
    인사말 생성.
    name: 이름(예: '홍길동')
    return: "홍길동님, HelloWorldLabs에 오신 걸 환영!"
    """
    # 함수 본문은 반드시 들여쓰기(Indentation) 해야 한다.
    # 보통 스페이스 4칸 권장, Tab도 가능.
    # 동일한 깊이의 들여쓰기를 유지해야 같은 블록으로 인식된다.
    return f"{name}님, HelloWorldLabs에 오신 걸 환영!"

# 호출 
print(greet("홍길동"))
print(greet("Sheep"))

# 타입 힌트 버전: 선택적으로 사용할 수 있음
# name은 문자열(str)이고, 결과도 문자열(str)을 반환한다는 의미
# 하지만 다른 타입이 들어가도 오류가 발생하지는 않는다.
def greet_hint(name: str) -> str:
    """이름을 받아 인사말을 반환 (타입 힌트 버전)"""
    return f"{name}님, HelloWorldLabs에 오신 걸 환영!"

print(greet_hint("홍길동"))
print(greet_hint(10))

# ------------------------------------------------------------
# 3) 최신 문법: 위치 전용(/) · 키워드 전용(*) 매개변수
# - '/' 앞의 매개변수: 반드시 "위치 인자"로만 전달해야 함 (파이썬 3.8+)
# - '*' 뒤의 매개변수: 반드시 "키워드 인자"로만 전달해야 함 (파이썬 3.0+)
# 장점: 함수 사용 방법을 명확히 강제 → API 안정성에 도움

def apply_discount(price, /, *, rate=0.1):
    """
    할인 적용. 
    - price: 원래 가격 (위치 전용)
    - rate: 할인율 (키워드 전용, 기본 0.1 → 10%)
    return: 할인 반영 후 정수 금액(소수점 이하는 버림)
    """
    discounted = int(price * (1 - rate))
    return discounted

# price는 위치 인자, rate는 키워드 인자
print("정가 20000원, 10% 할인 →", apply_discount(20000, rate=0.1), "원")
# 호출 시 오류 발생
# print(apply_discount(price=20000, rate=0.1))
# print(apply_discount(20000, 0.1))

# ------------------------------------------------------------
# 4) 가변 인자 *args / **kwargs 
# - *args : 개수가 정해지지 않은 위치 인자들을 한 번에 받는다.
#           내부적으로는 나중에 배울 '묶음(tuple)' 형태로 전달된다.
# - **kwargs : "이름=값" 형태의 추가 인자들을 한 번에 받는다.
#              내부적으로는 나중에 배울 '사전(dict)' 형태로 전달된다.

def total(*prices):
    """
    여러 가격을 받아 합계를 반환. 인자가 0개면 0.
    - *prices : 0개 이상 가격을 전달할 수 있다.
    - 내장함수 sum()으로 합계를 구한다.
    """
    return sum(prices)

print("합계:", total(4500, 5500, 4200))
print("합계:", total())

def labeled_total(title, /, *prices, currency="원", **meta):
    """
    제목 + 합계 문자열 생성.
    - title : 위치 전용, 반드시 위치 인자로만 전달
    - *prices : 여러 가격을 받는다 (0개 이상)
    - currency : 키워드 전용, 기본값 "원"
    - **meta : 추가 정보들을 이름=값 형태로 받는다 (예: shop="강남점")
    return: 예) "[점심주문] 합계 18500원 | 추가정보: {'shop': '강남점'}"
    """
    s = sum(prices)
    return f"[{title}] 합계 {s}{currency} | 추가정보: {meta}"

# title은 위치 인자, currency는 키워드 인자
print(labeled_total("점심주문", 7000, 6500, 5000, currency="원", shop="강남점"))
print(labeled_total("저녁주문", 12000, 8000, currency="원", shop="강남점", staff="홍길동", note="포장"))
# 가격 인자 0개도 가능
print(labeled_total("빈주문", currency="원"))
# meta는 전달하지 않으면 {} 로 표시된다.

# ------------------------------------------------------------
# 5) 실습: 카페 주문 금액 계산 함수 
# - 가격은 상수로 정의하고, 품목 수량을 "위치 인자"로 받는다.
# - 할인/배달료는 "키워드 인자"로만 받는다.

AMERICANO = 4500
LATTE = 5500

def calc_order(a_qty=0, l_qty=0,/,*,coupon_rate=0.0, delivery_fee=0):
    """
    커피 주문 총 결제 금액을 계산한다.

    Args:
        americano_qty (int, optional): 아메리카노 수량. 기본값 0.
        latte_qty (int, optional): 라떼 수량. 기본값 0.
        coupon_rate (float, optional): 할인율(0.0 ~ 1.0). 기본값 0.0.
        delivery_fee (int, optional): 배달료. 기본값 0.

    Returns:
        int: 할인과 배달료를 반영한 최종 결제 금액.
    """
    # [TODO] 코드 작성
    total_price = a_qty * AMERICANO + l_qty * LATTE
    discount = int(total_price * coupon_rate)
    final_price = total_price-discount+delivery_fee
    return final_price

# 호출 예시
print("주문1:", calc_order(2, 1, coupon_rate=0.1))       # 아메2 + 라떼1, 10% 할인
print("주문2:", calc_order(0, 2, coupon_rate=0.1))       # 라떼2, 10% 할인
print("주문3:", calc_order(1, 1, delivery_fee=3000))     # 아메1 + 라떼1, 배달료 3000

# 간단 자기검사(assert)
# 라떼 1잔: 5500원 나오는지 확인
# [TODO] 코드 작성
assert calc_order(0,1) == 5500

# 라떼 2잔에 10% 할인: int(11000 * 0.9) = 9900 나오는지 확인
# [TODO] 코드 작성
assert calc_order(0,2, coupon_rate=0.1) == 9900