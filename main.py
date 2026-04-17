class Student:

    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.marks = []

    def add_mark(self, mark):
        self.marks.append(mark)

    def average(self):
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)


students = {}

while True:

    print("1 Add student")
    print("2 Add mark")
    print("3 Show students")
    print("4 Exit")

    ch = input("Choose: ")

    if ch == "1":
        id = input("ID: ")
        name = input("Name: ")
        students[id] = Student(id, name)

    elif ch == "2":
        id = input("ID: ")
        if id in students:
            m = int(input("Mark: "))
            students[id].add_mark(m)

    elif ch == "3":
        for s in students.values():
            print(s.name, "-", s.average())

    elif ch == "4":
        break
