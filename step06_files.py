from pathlib import Path

# ------------------------------------------------------------
# 경로 준비: 실습 파일을 저장할 전용 폴더 만들기
BASE_DIR = Path(".").resolve()            # 현재 작업 폴더(절대경로)
DATA_DIR = BASE_DIR / "data" / "step06"   # data/step06 하위 폴더
DATA_DIR.mkdir(parents=True, exist_ok=True)  # 존재하지 않으면 생성
print("[path] 작업 디렉토리:", DATA_DIR)

from datetime import datetime

# ------------------------------------------------------------
# 1) 텍스트 파일
# - 파일 모드
#   'w' : 새로 쓰기(기존 파일이 있으면 내용을 덮어씀)
#   'a' : 이어쓰기(append)
#   'r' : 읽기
# - 인코딩: 한글은 encoding="utf-8" 권장.
# - with 문: 자동 close → 파일 잠김/리소스 누수 예방
hello_path = DATA_DIR / "hello.txt"

# 쓰기(덮어쓰기)
# [TODO] 코드 작성
with open(hello_path, mode="w", encoding="utf-8") as f:
    f.write("Hello, HelloWorldLabs!\n")
    f.write("강사: Sheep\n")
    f.write(f"생성시각: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n")

# 이어쓰기(추가)
# [TODO] 코드 작성
with open(hello_path, mode="a", encoding="utf-8") as f:
    f.write("이 줄은 append로 추가 됨")

# 읽기
# [TODO] 코드 작성
with open(hello_path, mode="r", encoding="utf-8") as f:
    content = f.read()
    print("[txt/readd]\n", content)


import csv

# ------------------------------------------------------------
# 2) CSV : 쉼표로 구분된 표 (Excel/스프레드시트와 호환)

# 왜 csv 모듈을 사용할까?
# - 직접 문자열을 이어 붙이면 줄바꿈, 쉼표(,), 따옴표(")를 만날 때 깨지기 쉽다.
# - csv.writer / csv.reader / DictReader / DictWriter 가 이런 까다로운 부분을 안전하게 처리해준다.

# 파일 열기 옵션(newline="")은 왜 필요한가?
# - Windows에선 텍스트 모드에서 줄바꿈 변환이 자동으로 한 번 더 일어날 수 있다.
# - newline=""로 열면 csv 모듈이 줄바꿈을 정확히 한 번만 넣도록 제어한다.

LEDGER_CSV = DATA_DIR / "ledger_sample.csv"

# 샘플 데이터(가계부) 
rows = [
    # date,       category, item,     method, amount, note
    ("2025-01-03", "식비",  "김밥",   "card",  3500,  "점심"),
    ("2025-01-05", "교통",  "지하철", "card",  1250,  "출근"),
    ("2025-01-10", "식비",  "라면",   "cash",  4500,  "야식"),
    ("2025-02-01", "쇼핑",  "양말",   "card",  5000,  "마트"),
    ("2025-02-12", "식비",  "떡볶이", "card",  4000,  "간식"),
    ("2025-02-25", "주거",  "관리비", "acct", 80000,  "2월"),
    ("2025-03-03", "통신",  "휴대폰", "acct", 45000,  "3월"),
]

# CSV 쓰기
# - writerow(시퀀스) : 한 행을 쓴다. (예: 리스트/튜플 등)
#   각 원소를 칸으로 나눠 한 줄을 기록한다. 숫자는 자동으로 문자열로 변환된다.
# - writerows(시퀀스들의 시퀀스) : 여러 행을 한꺼번에 쓴다.
#   인자 타입: [ [...], [...], ... ] 형태(행들의 리스트)
#   내부에서 writerow를 반복 호출해 여러 줄을 기록한다.
with open(LEDGER_CSV, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "category", "item", "method", "amount", "note"])
    writer.writerows(rows)
print("[csv/write] 샘플 저장:", LEDGER_CSV.name)

# CSV 읽기 
# - csv.reader(f)는 각 행을 "리스트"로 읽어 준다. (모든 값은 문자열 str)
# - next(reader)는 한 줄씩 꺼내는 함수이다.
#   첫 호출 시 헤더 줄, 다음 호출 시 첫 데이터 행이 반환된다.
with open(LEDGER_CSV, "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)     # 첫 줄(헤더)
    first_row = next(reader)  # 두 번째 줄(첫 데이터 행)
print("[csv/reader] header:", header)
print("[csv/reader] first row:", first_row)

# CSV 읽기 
# - DictReader(f)
#   각 행을 "딕셔너리"로 읽어 준다. 키는 헤더(첫 줄의 열 이름), 값은 문자열(str).
#   row["amount"] → '3500' 처럼 문자이므로 필요한 경우 int()로 변환해야 한다.
total_amount = 0
by_category: dict[str, int] = {}
with open(LEDGER_CSV, "r", encoding="utf-8", newline="") as f:
    dr = csv.DictReader(f)
    for row in dr:
        print("[row]:", row)
        amt = int(row["amount"])  
        total_amount += amt
        by_category[row["category"]] = by_category.get(row["category"], 0) + amt
print("[csv/sum] 총 지출:", total_amount, "원")
print("[csv/by_category]", by_category)

# DictWriter로 새 행 추가(append)
# - DictWriter(f, fieldnames=[...])
#   딕셔너리로 한 행을 쓴다. 키는 fieldnames에 적은 열 이름과 일치해야 한다.
#   dw.writeheader()를 부르면 헤더 한 줄을 쓸 수 있다(이번 코드는 이미 헤더를 썼으므로 생략).
#   dw.writerow({"열이름": 값, ...})
# - 파일을 'a' 모드로 열고 fieldnames(헤더) 지정 → 한 행 쓰기
with open(LEDGER_CSV, "a", encoding="utf-8", newline="") as f:
    fieldnames = ["date", "category", "item", "method", "amount", "note"]
    dw = csv.DictWriter(f, fieldnames=fieldnames)
    dw.writerow({
        "date": "2025-03-15",
        "category": "식비",
        "item": "김치찌개",
        "method": "card",
        "amount": 9000,
        "note": "저녁"
    })
print("[csv/append] 한 행 추가 완료")


import json
# ------------------------------------------------------------
# 3) JSON

# 왜 JSON을 쓸까?
# - 프로그램 간(브라우저↔서버, 파이썬↔다른 언어) 데이터 교환 표준으로 가장 널리 쓰인다.
# - 중첩 구조(리스트 안에 딕셔너리, 딕셔너리 안에 리스트)를 자연스럽게 표현한다.
# - 사람이 읽고 쓰기 쉬우며(텍스트), 대부분의 언어에서 기본 지원한다.

# 자주 쓰는 함수들(문자열/파일 구분에 주의)
# - json.dumps(obj)  : 파이썬 객체 → "JSON 문자열" 로 변환 (s = string)
# - json.loads(s)    : "JSON 문자열" → 파이썬 객체 로 읽기 (l = load from string)
# - json.dump(obj,f) : 파이썬 객체 → 파일에 JSON 으로 저장
# - json.load(f)     : 파일에서 JSON 을 읽어 파이썬 객체 로 변환

# 한글/보기 옵션
# - ensure_ascii=False : 한글을 \uXXXX 로 이스케이프하지 않고 그대로 저장
# - indent=2           : 보기 좋게 들여쓰기(사람이 읽기 쉬움)

# 타입 매핑
# - dict  ↔ object   (키:문자열, 값: JSON 값)
# - list  ↔ array
# - str   ↔ string
# - int/float ↔ number
# - True/False ↔ true/false
# - None ↔ null

profile = {
    "company": "HelloWorldLabs",
    "teacher": "Sheep",
    "skills": ["python", "pandas", "ai"],
    "active": True,
    "students": [{"name": "홍길동"}, {"name": "유관순"}],
}
PROFILE_JSON = DATA_DIR / "profile.json"

# 저장
# - json.dump(profile, f, ...) : 파이썬 딕셔너리를 파일에 JSON 형식으로 직렬화하여 쓴다.
with open(PROFILE_JSON, "w", encoding="utf-8") as f:
    json.dump(profile, f, ensure_ascii=False, indent=2)
print("[json/write]", PROFILE_JSON.name)

# 읽기
# - json.load(f) : 파일에서 JSON 을 읽어 파이썬 타입(dict/list/...)으로 변환한다.
# - loaded["teacher"] 처럼 키로 접근 가능, 리스트 안의 딕셔너리는 반복/인덱싱으로 접근한다.
with open(PROFILE_JSON, "r", encoding="utf-8") as f:
    loaded = json.load(f)
print("[json/read] teacher:", loaded["teacher"], "| students:", [s["name"] for s in loaded["students"]])

# 응용: profile2 만들기 → location 추가 → 다른 파일로 저장
# [TODO] 코드 작성
profile2 = dict(profile)
profile2["location"] = "Seoul"

PROFILE2_JSON = DATA_DIR / "profile2.json"
with open(PROFILE2_JSON, "w", encoding="utf-8") as f:
    json.dump(profile2, f, ensure_ascii=False, indent=2)
print("[json/write]", PROFILE2_JSON.name)

# profile2.json을 읽어서 키 목록 출력
# - json.load(...)로 읽은 딕셔너리에서 .keys()는 키 뷰 객체를 돌려준다.
# - list(...)로 감싸면 리스트 형태로 확인 가능.
# [TODO] 코드 작성
with open(PROFILE2_JSON, "r", encoding="utf-8") as f:
    j = json.load(f)
print("[json/read]", list(j.keys()))


# ------------------------------------------------------------
# 4) 종합 실습: 가계부 CSV → 월별 요약(JSON 저장)
# - CSV(가계부)에서 날짜/금액을 읽어 월별 합계를 계산하고, 그 결과를 JSON 파일로 저장한다.

# 이미 위에서 선언됨
# import csv, json
# from pathlib import Path
# BASE_DIR = Path(".").resolve()
# DATA_DIR = BASE_DIR / "data" / "step06"
# LEDGER_CSV = DATA_DIR / "ledger_sample.csv"     
SUMMARY_JSON = DATA_DIR / "summary.json"         # 월별 합계를 저장할 JSON

# 1) CSV 읽기 → 월별 합계 계산
monthly = {}  
with open(LEDGER_CSV, "r", encoding="utf-8", newline="") as f:
    dr = csv.DictReader(f)
    for row in dr:
        # "YYYY-MM" 뽑기 (문자열 슬라이싱)
        # [TODO] 코드 작성
        month = row["date"][:7]

        # TODO-2: 문자열 금액을 int로 변환
        # [TODO] 코드 작성
        amt = int(row["amount"])

        # TODO-3: 딕셔너리 누적 (키가 없으면 0으로 시작)
        # [TODO] 코드 작성
        monthly[month] = monthly.get(month, 0) + amt

# 2) JSON으로 저장
with open(SUMMARY_JSON, "w", encoding="utf-8") as f:
    # json.dump로 저장(한글 그대로, 보기 좋게)
    # [TODO] 코드 작성
    json.dump(monthly, f, ensure_ascii=False, indent=2)

print("[mission] 월별 합계 저장 완료:", SUMMARY_JSON.name)

# 주어진 ledger_sample.csv 기준 결과
# {
#   "2025-01": 9250,
#   "2025-02": 89000,
#   "2025-03": 54000
# }