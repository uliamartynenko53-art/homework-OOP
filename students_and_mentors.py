class Student:
    
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []    # завершённые курсы
        self.courses_in_progress = [] # текущие курсы
        self.grades = {}              # оценки

    def rate_lecture(self, lecturer, course, grade):
        '''Метод выставления оценки лекторам'''
        if (not isinstance(lecturer, Lecturer)
            or not isinstance(grade, int) or grade < 1 or grade > 10):
            return 'Ошибка'
        
        if (course in self.courses_in_progress
            and course in lecturer.courses_attached):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'
        
class Mentor:
    
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []   # курсы, которые ведёт наставник

class Reviewer(Mentor):
       
    def rate_hw(self, student, course, grade):
        '''Метод выставления оценки студентам курса'''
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
    

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []

student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ["Python", "C++"]

print(student.rate_lecture(lecturer, 'Python', 7)) # None
print(student.rate_lecture(lecturer, 'Java', 8))   # Ошибка
print(student.rate_lecture(lecturer, 'C++', 8))    # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6)) # Ошибка

print(lecturer.grades)  # {'Python': [7]}  



 
