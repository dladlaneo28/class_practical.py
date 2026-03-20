class Human:
    def __init__(self, name, LastName, age):
        self.name = name
        self.LastName = LastName
        self.age = age

class Student(Human):
    def __init__(self, name, LastName, age):
        super().__init__(name, LastName, age)

class Main:
    def __init__(self):
        self.student1 = Student("John", "Doe", 20)
        self.student2 = Student("Jane", "Smith", 22)
        self.student3 = Student(input("Enter first name: "), input("Enter last name: "), int(input("Enter age: ")))

    def display_students(self):
        print(f"Student 1: {self.student1.name} {self.student1.LastName}, Age: {self.student1.age}")
        print(f"Student 2: {self.student2.name} {self.student2.LastName}, Age: {self.student2.age}")
        print(f"Student 3: {self.student3.name} {self.student3.LastName}, Age: {self.student3.age}")

if __name__ == "__main__":
    app = Main()
    app.display_students()