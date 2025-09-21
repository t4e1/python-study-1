# ------------------------------------------------------------
# 1) sys 모듈로 환경 살펴보기: 파이썬이 모듈을 어디서 찾는지 등 런타임 정보 제공
# - import가 동작하는 원리: 파이썬 인터프리터는 sys.path에 들어있는 경로들을 앞에서부터
#   순서대로 뒤지며 모듈/패키지를 찾는다. 
#   현재 작업 디렉터리 → 표준 라이브러리 경로 → site-packages(외부) 순으로 찾는 경우가 많다.
#   주의: 파일명을 표준 모듈과 동일하게 짓지 말 것. 예: 파일 이름을 math.py로 지으면
#   표준 라이브러리 math 모듈이 가려져 import 충돌이 발생한다.
import sys
print("[sys] 파이썬 버전:", sys.version.split()[0])  # '3.X.X' 형태의 첫 토큰만 출력
# sys.path는 파이썬이 import 시 모듈을 탐색하는 경로 목록이다(리스트)
# 맨 앞에는 현재 작업 디렉터리가 오는 경우가 많다.
# print(sys.path)  # 출력량이 많아 주석
# 필요하다면 런타임에 경로를 추가할 수도 있지만(예: sys.path.append("...")),
# 프로젝트에서는 가급적 올바른 패키지 구조/설치(pip install -e . 등)로 해결하는 것이 좋다.


# ------------------------------------------------------------
# 2) math 모듈 맛보기: 수학 상수와 함수
import math

# 상수: pi(원주율 π), tau(2π), e(자연상수)
print("[math] pi:", math.pi, "tau:", math.tau, "e:", math.e)

# 자주 쓰는 함수 
# - ceil(x): 올림. 소수점이 있으면 무조건 다음 정수로
# - floor(x): 내림. 소수점 이하를 버림
# - sqrt(x): 제곱근. 음수는 ValueError
# - pow(a, b): a의 b제곱을 float로 반환 (주의: math.pow는 항상 float)
#   - a ** b 연산자는 타입을 보존하려 하며(정수**정수→정수), 내장함수 pow(a,b,mod)처럼
#     모듈러 거듭제곱을 지원하는 별도 기능이 있다(내장 pow의 3번째 인자)
# - hypot(x, y): √(x^2 + y^2). 피타고라스 정리. 큰 수에서도 비교적 안전한(오버플로 방지에 유리한)
#   방식으로 계산되도록 구현되어 있다.
# - comb(n, k): 조합 nCk. n, k는 비음수가 필요하며 유효하지 않으면 ValueError
# - factorial(n): n! (n은 0 이상의 정수). 값이 매우 빠르게 커지므로 큰 n은 계산 비용이 크다.
print("[math] ceil(5.1):", math.ceil(5.1))          # 6
print("[math] floor(5.9):", math.floor(5.9))        # 5
print("[math] sqrt(2):", round(math.sqrt(2), 6))    # 소수 6자리 반올림 출력
print("[math] pow(2, 10):", math.pow(2, 10))        # 1024.0 (float 반환)
print("[math] hypot(3,4):", math.hypot(3, 4))       # 5.0, 직각삼각형의 빗변 길이
print("[math] comb(6,3):", math.comb(6, 3))         # 20
print("[math] factorial(5):", math.factorial(5))    # 120

# 반지름 r=5인 원의 넓이(πr^2)와 둘레(2πr)를 소수 2자리로 출력
# - f문자열 포맷팅에서 :.2f는 소수점 이하 2자리까지 반올림하여 문자열로 만든다.
# - area, circ는 float이며, 표시만 2자리로 제한한다(값 자체가 바뀌는 건 아님).
r = 5
area = math.pi * (r ** 2)
circ = 2 * math.pi * r
print(f"넓이:{area:.2f}, 둘레:{circ:.2f}")

# 빗변 길이 hypot(12, 5)을 계산해 정수로 출력(반올림)
# - round(x)는 기본적으로 반올림한 값을 반환한다. 인자를 하나만 주면 정수(int)로 반환된다.
print(round(math.hypot(12, 5)))

# 주의: .5 처리 방식은 '은행가 반올림(짝수 쪽으로)'이며, 부동소수점 이슈로 경계값은 조심
# 정밀 계산에서는 decimal 모듈을 써서 반올림 방식을 직접 지정하는 게 안전

# 은행가 반올림이란? .5로 정확히 끝나는 수를 반올림할 때, 
# 항상 올리는 대신 가까운 짝수(even) 쪽으로 반올림하는 방식
# 대량의 수를 더할 때 올림/내림이 치우치지 않고 평균적으로 균형을 맞출 수 있다.
# 예: round(2.5) → 2 (짝수 방향) / round(3.5) → 4 (짝수 방향)

# 부동 소수점 이슈? 컴퓨터는 실수를 2진법으로 근사 표현하기 때문에 2.5, 3.5 같은 값이 실제로는
# 2.4999999999999996 또는 3.5000000000000004 같은 식으로 저장
# 경계값(특히 .5)에서 round() 결과가 우리가 기대한 것과 다르게 나올 수 있다.
# 예: round(2.675, 2) → 2.67 (사람은 2.68 기대)
# 이유는 2.675가 내부적으로 2.674999999... 로 저장되기 때문


# ------------------------------------------------------------
# 3) random vs secrets: 난수와 보안
# - random 모듈은 "의사난수" 생성기이다.
# - 통계 시뮬레이션, 게임, 무작위 추출 등에 유용하다.
# - 하지만 완전히 예측 불가능한 것은 아니다. 시드(seed) 값이 같으면 결과가 재현된다.
# - 따라서 보안(암호, 토큰, 인증키)에는 random을 쓰면 안 된다.
# - 보안에 필요한 경우는 secrets 모듈을 사용한다.
# - 암호학적으로 안전한 난수를 제공한다.
# - 토큰, 비밀번호, 세션 키 등을 생성할 때 사용한다.

import random
from secrets import token_urlsafe

# seed(시드): 난수 생성기의 초기값
# 같은 시드로 시작하면 항상 같은 난수가 나온다. (재현 가능 → 테스트용에 유리)
random.seed(42)

# 0~1 사이의 난수(float)
print("[random] 0~1:", random.random())

# randint(a, b): a 이상 b 이하의 정수 난수
print("[random] 정수 1~10:", random.randint(1, 10))

# choice(seq): 시퀀스에서 무작위 원소 1개 선택
print("[random] choice:", random.choice(["아메리카노", "라떼", "스콘"]))

# sample(population, k): 모집단에서 k개를 "중복 없이" 뽑기
print("[random] sample 6개:", random.sample(range(1, 46), 6))  # 로또 번호 추첨 예시

# secrets 모듈: 보안에 안전한 난수 생성
# token_urlsafe(n): URL에서 안전하게 쓸 수 있는 문자열 토큰을 n바이트 크기로 생성
print("[secrets] URL-safe 토큰 16바이트:", token_urlsafe(16))

# 메뉴 리스트에서 오늘의 추천 3개를 중복 없이 뽑아 출력
menu = ["비빔밥", "김치찌개", "불고기", "냉면", "칼국수", "떡볶이"]
picks = random.sample(menu, 3)
print("[추천]", picks)

# 보안 토큰을 24바이트로 생성해 출력
from secrets import token_urlsafe as toksafe
print("[토큰]", toksafe(24))

# ------------------------------------------------------------
# 4) datetime/zoneinfo: 시간 다루기 (타임존 안전)
# - datetime은 날짜와 시간을 다루는 표준 라이브러리 모듈이다.
# - naive datetime: 타임존 정보가 없는 시간 객체
#   ("2025-10-03 14:30"만 기록된 상태 → 어느 지역 시간인지 불분명)
# - aware datetime: 타임존 정보를 포함한 시간 객체
#   ("2025-10-03 14:30 Asia/Seoul"처럼 지역이 명확히 기록됨)
# - 타임존은 표준 라이브러리 zoneinfo 모듈(3.9+)로 처리할 수 있다.
#   한국 시간대는 "Asia/Seoul" 문자열로 지정한다.

# [Windows 사용자 주의]
# - Windows에는 타임존 데이터베이스가 기본 포함되어 있지 않다.
# - 따라서 ZoneInfo("Asia/Seoul") 실행 시 오류가 날 수 있다.
# - 해결 방법: 터미널에서 다음 명령 실행 (자세한 pip 사용법은 추후 내용 참고)
#     python -m pip install tzdata
# - tzdata가 설치되면 Windows에서도 zoneinfo가 정상 동작한다.

from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# 한국 시간대(Asia/Seoul) 객체 생성
kst = ZoneInfo("Asia/Seoul")

# 현재 한국 시간 (aware datetime)
now_kst = datetime.now(kst)
print("[datetime] 지금 KST:", now_kst.strftime("%Y-%m-%d %H:%M:%S %Z"))
# strftime: datetime → 문자열 변환
# %Y=연도, %m=월, %d=일, %H=시, %M=분, %S=초, %Z=타임존 이름

# UTC(세계 표준시) ↔ KST 변환
# astimezone()으로 다른 타임존으로 변환 가능
now_utc = now_kst.astimezone(timezone.utc)
print("[datetime] UTC iso:", now_utc.isoformat())
# isoformat(): 국제 표준 문자열(YYYY-MM-DDTHH:MM:SS+00:00)

# 문자열 → datetime
# strptime: 문자열을 datetime 객체로 파싱
dt = datetime.strptime("2025-10-03 14:30", "%Y-%m-%d %H:%M")  # naive
# replace(tzinfo=...): 타임존 정보를 덧붙여 aware datetime으로 바꾼다
dt_kst = dt.replace(tzinfo=kst)
print("[datetime] 입력(KST):", dt_kst.isoformat())

# timedelta: 시간 간격(덧셈/뺄셈 가능)
print("[datetime] +90분:", (dt_kst + timedelta(minutes=90)).strftime("%H:%M"))

# "2025-12-31 23:50" KST를 UTC로 바꿔 isoformat 출력
base = datetime.strptime("2025-12-31 23:50", "%Y-%m-%d %H:%M")
base_kst = base.replace(tzinfo=kst)
base_utc = base_kst.astimezone(timezone.utc)
print("UTC:", base_utc.isoformat())

# 현재 KST 날짜를 "YYYY/MM/DD(요일)" 포맷으로 출력
# %a = 요일 축약(Mon, Tue ...)
print("오늘:", now_kst.strftime("%Y/%m/%d(%a)"))


# ------------------------------------------------------------
# 5) pip 
#
# 가상환경(venv)이란?
# - 파이썬 프로젝트마다 독립적인 "작은 파이썬 집"을 만드는 것.
# - 각 프로젝트에서 필요한 패키지(pandas, numpy 등) 버전을 따로 설치/관리할 수 있다.
# - 이렇게 하면 프로젝트마다 버전 충돌을 막고, 깨끗한 상태를 유지할 수 있다.
#   예: 회사 프로젝트는 pandas 2.2, 개인 공부 프로젝트는 pandas 1.5 를 동시에 쓸 수 있음.
#
# 가상환경 생성과 활성화
# (이 명령어들은 Python 코드가 아니라 "터미널"에서 실행해야 함)
#
# - macOS/Linux (터미널):
#     python3 -m venv .venv
#     source .venv/bin/activate
#
# - Windows (명령 프롬프트 or PowerShell or VS Code 터미널):
#     python -m venv .venv
#     .venv\Scripts\activate
#
# 활성화되면 프롬프트 앞에 (venv) 또는 (.venv) 같은 표시가 붙는다.
# 이제 pip install을 실행하면 전역이 아니라 이 프로젝트 전용 공간에 설치된다.
#
# pip 사용법 (패키지 설치/관리 도구)
# - pip는 파이썬에서 외부 라이브러리를 설치할 때 쓰는 표준 도구이다.
# - 예시 명령 (터미널에서 실행):
#     python -m pip install --upgrade pip     # pip 최신 버전으로 업데이트
#     python -m pip install pandas==2.2.*     # pandas 2.2 대 버전 고정 설치
#
# 설치된 패키지 버전 확인하기
# - importlib.metadata 모듈로 설치된 버전을 안전하게 확인할 수 있다.
# - 설치 안 된 경우는 "(not installed)"라고 안내.
from importlib import metadata

def pkg_version_safe(name: str) -> str:
    """설치 안 되어 있으면 안내 문구 반환"""
    try:
        return metadata.version(name)
    except metadata.PackageNotFoundError:
        return "(not installed)"

print("[pkg] pip:", pkg_version_safe("pip"))
print("[pkg] pandas:", pkg_version_safe("pandas")) 

# 실제로 패키지를 설치해서 활용
# (아래 명령어는 "터미널"에서 실행해야 함)
# requests 설치
#   python -m pip install requests
# 설치 후 코드에서 버전 확인
print("[pkg] requests:", pkg_version_safe("requests"))

# requests: 웹 페이지 가져오기
import requests
res = requests.get("https://api.github.com")  # GitHub 공개 API
print("[requests] 상태 코드:", res.status_code)

# JSON 응답을 딕셔너리로 변환
data = res.json()

# print("[requests] data : ", data)
print("[requests] API 제공자:", data["current_user_url"])
print("[requests] Issues 엔드포인트:", data["issues_url"])

url = "https://api.github.com/repos/python/cpython"
res = requests.get(url)
repo = res.json()

# print("[repo] ", repo)
print("[repo] 이름:", repo["name"])
print("[repo] 별 개수:", repo["stargazers_count"])
print("[repo] 최근 업데이트:", repo["updated_at"])


# ------------------------------------------------------------
# 6) 실습: 로또 번호 추첨기 (1~45 중 6개, 오름차순)
# 당첨 번호와의 일치 개수 세기

import random

def draw_lotto(*, count=6, min_n=1, max_n=45):
    """
    로또 번호 한 세트 뽑기 (중복 없음, 오름차순).
    - 인자는 키워드 전용으로 강제(*, ...)하여 실수 방지.
    - range(min_n, max_n+1)에서 count개를 random.sample로 뽑으면 자동으로 '중복 없음' 보장.
    - 풀보다 많이 요청되면 가능한 개수로 자동 조정.
    """
    # [TODO] 코드 작성
    pool_size = max_n - min_n + 1
    if count > pool_size:
        count = pool_size   # 뽑을 범위보다 뽑아야 할 값이 더 크면 안되므로 조정
    
    pool = range(min_n, max_n+1)
    picks = random.sample(pool, count)
    return sorted(picks)

def count_matches(winning, mine):
    """
    당첨 번호(winning)와 내 번호(mine) 사이의 일치 개수 반환.
    - 집합 교집합 크기를 사용하면 간단히 계산 가능.
    """
    # [TODO] 코드 작성
    return  len(set(winning) & set(mine))

winning = {1, 3, 5, 7, 9, 11}   # 예시 당첨 번호(임의 값)
mine = draw_lotto()             # 내가 뽑은 한 장
matches = count_matches(winning, mine)
print("[lotto/match] 당첨:", sorted(winning), "내 번호:", mine, "→", matches, "개 일치")