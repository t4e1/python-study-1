# ------------------------------------------------------------
# 1) try / except 기본, 예외 객체 살펴보기

# SyntaxError 
# if True print("hi")

# 런타임 예외 
a, b = 10, 0
# result = a / b

# try / except 처리
# [TODO] 코드 작성
try:
    result = a / b
    print("결과:", result)
except ZeroDivisionError as e:
    print("[exception 발생] 메세지:", str(e))

# try / except 처리2
# 문자열에 숫자 외 문자가 섞이면 int()가 실패한다 → ValueError
s = "42원"
# [TODO] 코드 작성
try:
    num = int(s)
    print("변환 성공:", num)
except ValueError:
    print("숫자만 필요")

# ------------------------------------------------------------
# 2) except 여러 개 + else + finally
# 흐름:
#   try:      예외 가능성이 있는 코드
#   except:   해당 예외가 발생했을 때만 실행
#   else:     예외가 "안" 발생하면 실행
#   finally:  예외와 무관하게 항상 실행(리소스 정리)

# 파일 열기 예시(일부러 없는 경로로 시도)
from pathlib import Path

no_such = Path("data/step07/없는파일.txt")
f = None
try:
    f = open(no_such, "r", encoding="utf-8")
except FileNotFoundError as e:
    print("[except] 파일 없음:", e.filename)
else:
    # 예외 없을 때만 동작
    first = f.readline().rstrip("\n")
    print("[else] 첫 줄:", first)
finally:
    # f가 열렸다면 닫기
    if f is not None and not f.closed:
        f.close()
    print("[finally] 파일 핸들 정리 완료")

# ------------------------------------------------------------
# 3) 예외 일으키기(raise)와 사용자 정의 예외
# - 프로그램이 "잘못된 상태"임을 발견했을 때, 그냥 진행하지 않고
#   명시적으로 예외를 '발생(raise)'시켜 호출자에게 알릴 수 있다.
# - 이렇게 하면 호출자가 try/except로 상황을 구분해 처리할 수 있어
#   버그를 조용히 숨기기보다, "문제 상황"을 명확히 다루게 된다.
#
# - 사용자 정의 예외: 우리가 이름을 붙인 예외 클래스를 하나 만들어 쓰면
#   어떤 종류의 실패인지(정책 위반/네트워크 오류/권한 문제 등)를
#   더 구체적으로 구분하기 쉬워진다.

# 아직 'class' 문법을 안 배웠으니, 지금은
# "예외 이름을 새로 만드는 최소한의 틀" 정도로만 이해하면 충분!
class ScoreRangeError(Exception):
    """점수 범위(0~100) 위반을 나타내는 사용자 정의 예외"""

def validate_score(score):
    """
    점수 유효성 검사:
      - 숫자 타입(int/float)인지 확인
      - 0 이상 100 이하인지 확인
    위반 시 ScoreRangeError(범위) 또는 TypeError(타입) 발생.
    통과하면 None(그냥 리턴).
    """
    if not isinstance(score, (int, float)):
        raise TypeError("점수는 숫자여야 합니다.")
    if not (0 <= score <= 100):
        raise ScoreRangeError("점수는 0~100 사이여야 합니다.")

def to_grade(score):
    """검증 통과 후 등급(A/B/C/D/F) 반환"""
    validate_score(score)  # 유효하지 않으면 여기서 예외 발생
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"

# 테스트
samples_scores = [95, -3, 101, 72.5, "88"]
for s in samples_scores:
    try:
        g = to_grade(s)
        print(f"[ok/score] {s!r} → 등급 {g}")
    except (TypeError, ScoreRangeError) as e: # 여러 예외를 묶어 처리할 수도 있음(튜플)
        print(f"[bad/score] {s!r} → {type(e).__name__}: {e}")


# ------------------------------------------------------------
# 4) 실습: 비밀번호 정책 검사

SPECIALS = set("!@#$%^&*")  # 허용하는 특수문자 집합

class PasswordPolicyError(Exception):
    """비밀번호 정책 위반(길이/문자조합 등)을 나타내는 사용자 정의 예외"""

def check_password(pw):
    """
    비밀번호 정책 검사:
      - 길이 ≥ 8
      - 숫자 ≥ 1
      - '영문자' ≥ 1  (한글/숫자만 있으면 실패) 
      - 특수문자(!@#$%^&*) ≥ 1
    위반 시 PasswordPolicyError를 raise한다.
    통과하면 None을 반환(그냥 리턴)한다.
    """
    # 길이
    # len(s): 문자열 s의 길이 반환
    if len(pw) < 8:
        raise PasswordPolicyError("8자 이상 필요")

    # 숫자
    # any(조건 for ch in pw): pw 문자열의 문자들을 하나씩 검사해서
    # 조건을 만족하는 게 하나라도 있으면 True, 전혀 없으면 False
    # ch.isdigit(): 문자가 '0'~'9' 숫자인지 확인
    if not any(ch.isdigit() for ch in pw):
        raise PasswordPolicyError("숫자 최소 1개 필요")

    # 영문자 (ASCII 알파벳만 허용: a~z, A~Z)
    # ch.isascii(): 아스키 코드(0~127)에 속하는 문자면 True
    # ch.isalpha(): 문자가 알파벳인지 확인 (a~z, A~Z, 한글 등 포함)
    if not any(ch.isascii() and ch.isalpha() for ch in pw):
        raise PasswordPolicyError("영문자 최소 1개 필요")

    # 특수문자
    if not any(ch in SPECIALS for ch in pw):
        raise PasswordPolicyError("특수문자(!@#$%^&*) 최소 1개 필요")

    # 모든 조건 통과 → None 리턴 (성공 신호)
    return None

# 여러 샘플에 정책 적용 확인
samples = ["1234", "abcdefgh", "a1b2c3d4", "한글1234", "Sheep2025!", "Hello12#"]
for pw in samples:
    try:
        check_password(pw)
        print(f"[ok] '{pw}' → 통과")
    except PasswordPolicyError as e:
        print(f"[bad] '{pw}' → {e}")