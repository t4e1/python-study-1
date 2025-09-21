# ------------------------------------------------------------
# 1) 클래스와 객체
# - 클래스: 객체를 만드는 설계도
# - 객체(인스턴스): 클래스로부터 실제로 생성된 것
# - 생성자(__init__): 객체가 만들어질 때 자동 실행되는 메서드
# - self: "바로 이 객체 자신"을 가리키는 예약된 첫 번째 매개변수
# - 인스턴스 변수: 각 객체가 개별적으로 가지는 데이터
# - 인스턴스 메서드: 객체가 동작하는 함수(자기 데이터에 접근 가능)

class Person:
    """사람 정보를 간단히 보관하는 예제 클래스"""

    def __init__(self, name, city="서울"):
        self.name = name      # 인스턴스 변수
        self.city = city      # 인스턴스 변수

    def introduce(self):
        return f"나는 {self.city}에 사는 {self.name}이야."

# 객체 만들기(인스턴스 생성) / 메서드 호출 / 속성 변경
p1 = Person("홍길동", "부산")
print("[Person] p1:", p1.introduce())

p2 = Person("유관순")           # city는 기본값 "서울"
print("[Person] p2:", p2.introduce())

p1.city = "대전"                # p1의 city 값만 바뀜
print("[Person] p1(수정):", p1.introduce())


# ------------------------------------------------------------
# 2) 클래스 변수
# - 인스턴스 변수: 각 객체마다 다른 값 (예: 이름, 학년, 공부 시간)
# - 클래스 변수: 모든 객체가 '공유'하는 값 (예: 학교 이름)
# - 인스턴스 메서드: study, level_up, info 등 객체의 동작을 정의
# - 클래스 변수에 접근: self.school 로 접근 가능 (없으면 클래스 변수 사용)
# - "섀도잉(shadowing)": 인스턴스에서 같은 이름의 변수를 새로 만들면
#   그 객체에서는 클래스 변수를 가려버림

class Student:
    # 클래스 변수
    school = "HelloWorldLabs Academy"

    def __init__(self, name, grade=1):
        self.name = name            # 인스턴스 변수
        self.grade = grade          # 인스턴스 변수
        self.study_minutes = 0      # 인스턴스 변수

    def study(self, minutes):
        if minutes <= 0:
            print("[Student] 0분 이하는 누적하지 않음")
            return
        self.study_minutes += minutes

    def level_up(self):
        self.grade += 1

    def info(self):
        hours = self.study_minutes // 60
        mins = self.study_minutes % 60
        return f"{self.name} / {self.grade}학년 / {hours}시간 {mins}분 / 학교: {self.school}"

# 인스턴스 생성
s1 = Student("장보고", 2)
s2 = Student("선덕여왕", 1)

print("\n[Student] 최초 상태")
print(" ", s1.info())
print(" ", s2.info())
print(" ", "Student.school =", Student.school)

# 클래스 변수 변경
Student.school = "HWL High"

print("\n[Student] 클래스 변수 변경 후")
print(" ", s1.info())
print(" ", s2.info())
print(" ", "Student.school =", Student.school)

# 인스턴스에 같은 이름의 변수를 만들면 섀도잉 발생
s1.school = "개별학교(개인 설정)"
print("\n[Student] 인스턴스 섀도잉 발생")
print(" ", s1.info())
print(" ", s2.info())
print(" ", "Student.school =", Student.school)

# 인스턴스 메서드 동작 확인
s1.study(45)
s1.study(30)
s1.level_up()
print("\n[Student] s1 진행상황:", s1.info())