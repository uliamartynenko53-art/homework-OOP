class Student:
    
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []    # завершённые курсы
        self.courses_in_progress = [] # текущие курсы
        self.grades = {}              # оценки
        
class Mentor:
    
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []   # курсы, которые ведёт наставник

        
    def rate_hw(self, student, course, grade):
        '''Метод выставления оценки студентам курса'''
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
        
class Reviewer(Mentor):
    pass

class Lecturer(Mentor):
    pass

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []
lecturer.courses_attached.append("Python")
reviewer.courses_attached.extend(["Python", "Git"])
print(lecturer.courses_attached)    # ['Python']
print(reviewer.courses_attached)    # ['Python', 'Git']


 
