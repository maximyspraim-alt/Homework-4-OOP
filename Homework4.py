class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecturer(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        avg_grade = self.average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade:.2f}\n"
                f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
                f"Завершенные курсы: {', '.join(self.finished_courses)}")

    def average_grade(self):
        if not self.grades:
            return 0
        total_grades = [grade for grades_list in self.grades.values() for grade in grades_list]
        return sum(total_grades) / len(total_grades) if total_grades else 0

    # Магические методы для сравнения
    def __lt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self.average_grade() <= other.average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average_grade() == other.average_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Student):
            return self.average_grade() != other.average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() > other.average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.average_grade() >= other.average_grade()
        return NotImplemented


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        avg_grade = self.average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade:.2f}")

    def average_grade(self):
        if not self.grades:
            return 0
        total_grades = [grade for grades_list in self.grades.values() for grade in grades_list]
        return sum(total_grades) / len(total_grades) if total_grades else 0

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() <= other.average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() == other.average_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() != other.average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() > other.average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() >= other.average_grade()
        return NotImplemented


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


def avg_grade_students(students, course_name):
    total_grades = []
    for student in students:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


def avg_grade_lecturers(lecturers, course_name):
    total_grades = []
    for lecturer in lecturers:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])
    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


student1 = Student('Алёхина', 'Ольга', 'Ж')
student2 = Student('Перцов', 'Дмитрий', 'М')

lecturer1 = Lecturer('Артем', 'Иванов')
lecturer2 = Lecturer('Яна', 'Сидорова')

reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Виктория', 'Семенова')

student1.courses_in_progress += ['Python', 'Java']
student2.courses_in_progress += ['Python']

lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Java']

reviewer1.courses_attached += ['Python']
reviewer2.courses_attached += ['Java']

student1.rate_lecturer(lecturer1, 'Python', 10)
student1.rate_lecturer(lecturer1, 'Python', 8)
student1.rate_lecturer(lecturer2, 'Java', 9)
student1.rate_lecturer(lecturer2, 'Java', 7)

reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student1, 'Python', 7)
reviewer2.rate_hw(student2, 'Python', 6)
reviewer2.rate_hw(student2, 'Python', 8)

print("=== Студенты ===")
print(student1)
print()
print(student2)
print()

print("=== Лекторы ===")
print(lecturer1)
print()
print(lecturer2)
print()

print("=== Проверяющие ===")
print(reviewer1)
print()
print(reviewer2)
print()

print("=== Сравнение студентов ===")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")
print()

print("=== Сравнение лекторов ===")
print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
print()

print("=== Функции подсчёта средней оценки ===")
students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print(f"Средняя оценка студентов по курсу 'Python': {avg_grade_students(students, 'Python'):.2f}")
print(f"Средняя оценка лекторов по курсу 'Python': {avg_grade_lecturers(lecturers, 'Python'):.2f}")
print(f"Средняя оценка лекторов по курсу 'Java': {avg_grade_lecturers(lecturers, 'Java'):.2f}")