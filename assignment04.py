# Challenge 1:Create a module named calculator.py containing functions add(), subtract(), multiply(), divide(). Import the module in another file and perform all operations.

# Challenge 2:Create a module named employee.py. Store employee name and salary. Create a function to display employee details. Import and use the function in another file.

# Challenge 3:Import the math module and write a program to find square root of 144, value of pi, and factorial of 6.

# Challenge 4:Import the random module and generate a random number between 1 and 100 and a random choice from ['Python', 'Java', 'React', 'Django'].

# Challenge 5:Create a custom module area.py with functions area_circle() and area_rectangle(). Import the module and calculate areas.

# Challenge 6:Create a class Student with attributes name and age. Create an object and display the values.
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Riya", 20)
print(s1.name, s1.age)


#Challenge 7:Create a class Car with attributes brand and model. Create two objects and display details.
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

c1 = Car("Tata", "Nexon")
c2 = Car("Hyundai", "i20")

print(c1.brand, c1.model)
print(c2.brand, c2.model)



#Challenge 8:Create a class Book with attributes title, author, and price. Create three objects and display details.
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

b1 = Book("Python Basics", "Amit", 300)
b2 = Book("Java Guide", "Sneha", 400)
b3 = Book("AI Intro", "Rahul", 500)

print(b1.title, b1.author, b1.price)
print(b2.title, b2.author, b2.price)
print(b3.title, b3.author, b3.price)



#Challenge 9:Create a class Laptop with attributes brand, RAM, and price. Create two objects and print information.
class Laptop:
    def __init__(self, brand, ram, price):
        self.brand = brand
        self.ram = ram
        self.price = price

l1 = Laptop("Dell", "8GB", 50000)
l2 = Laptop("HP", "16GB", 60000)

print(l1.brand, l1.ram, l1.price)
print(l2.brand, l2.ram, l2.price)



#Challenge 10:Create a class Mobile with attributes company, model, and storage. Create multiple objects and display details.
class Mobile:
    def __init__(self, company, model, storage):
        self.company = company
        self.model = model
        self.storage = storage

m1 = Mobile("Samsung", "Galaxy S21", "128GB")
m2 = Mobile("Apple", "iPhone 13", "256GB")

print(m1.company, m1.model, m1.storage)
print(m2.company, m2.model, m2.storage)



#Challenge 11:Create a class Employee. Use constructor to initialize emp_id, emp_name, and salary. Display employee information.
class Employee:
    def __init__(self, emp_id, emp_name, salary):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.salary = salary

e1 = Employee(101, "Riya", 50000)
print(e1.emp_id, e1.emp_name, e1.salary)



#Challenge 12:Create a class BankAccount. Initialize account_number, holder_name, and balance. Create two accounts and display details.
class BankAccount:
    def __init__(self, acc_no, holder, balance):
        self.acc_no = acc_no
        self.holder = holder
        self.balance = balance

a1 = BankAccount(123, "Riya", 10000)
a2 = BankAccount(456, "Amit", 20000)

print(a1.acc_no, a1.holder, a1.balance)
print(a2.acc_no, a2.holder, a2.balance)



#Challenge 13:Create a class Movie. Initialize movie_name, hero, and rating. Display movie details.
class Movie:
    def __init__(self, movie_name, hero, rating):
        self.movie_name = movie_name
        self.hero = hero
        self.rating = rating

m1 = Movie("RRR", "Ram Charan", 9.0)
print(m1.movie_name, m1.hero, m1.rating)

#Challenge 14:Create a class Product. Initialize product_id, product_name, and price. Create multiple products and print details.
class Product:
    def __init__(self, product_id, product_name, price):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price

p1 = Product(101, "Laptop", 50000)
p2 = Product(102, "Mobile", 20000)

print(p1.product_id, p1.product_name, p1.price)
print(p2.product_id, p2.product_name, p2.price)


#Challenge 15:Create a class College. Initialize college_name, city, and students_count. Display details using objects.
class College:
    def __init__(self, college_name, city, students_count):
        self.college_name = college_name
        self.city = city
        self.students_count = students_count

c1 = College("SPPU", "Pune", 5000)
print(c1.college_name, c1.city, c1.students_count)

#Challenge 16:Create a class Person. Use self to store name and age. Display values using a method.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display(self):
        print("Name:", self.name, "Age:", self.age)

p1 = Person("Riya", 20)
p1.display()



#Challenge 17:Create a class Animal. Store animal_name and color. Print values using self.
class Animal:
    def __init__(self, animal_name, color):
        self.animal_name = animal_name
        self.color = color
    
    def show(self):
        print("Animal:", self.animal_name, "Color:", self.color)

a1 = Animal("Dog", "Brown")
a1.show()



#Challenge 18:Create a class Vehicle. Store company and model. Display details using a method and self.
class Vehicle:
    def __init__(self, company, model):
        self.company = company
        self.model = model
    
    def display(self):
        print("Company:", self.company, "Model:", self.model)

v1 = Vehicle("Tata", "Nexon")
v1.display()



#Challenge 19:Create a class Teacher. Store teacher_name and subject. Display teacher information using self.
class Teacher:
    def __init__(self, teacher_name, subject):
        self.teacher_name = teacher_name
        self.subject = subject
    
    def show(self):
        print("Teacher:", self.teacher_name, "Subject:", self.subject)

t1 = Teacher("Sneha", "Math")
t1.show()



#Challenge 20:Create a class Player. Store player_name and team. Print details using self.
class Player:
    def __init__(self, player_name, team):
        self.player_name = player_name
        self.team = team
    
    def show(self):
        print("Player:", self.player_name, "Team:", self.team)

p1 = Player("Virat Kohli", "India")
p1.show()



#Challenge 21:Create a class Student with instance attributes name, roll_no, and marks. Create three students and display details.
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

s1 = Student("Riya", 1, 85)
s2 = Student("Amit", 2, 90)
s3 = Student("Sneha", 3, 75)

print(s1.name, s1.roll_no, s1.marks)
print(s2.name, s2.roll_no, s2.marks)
print(s3.name, s3.roll_no, s3.marks)



#Challenge 22:Create a class Employee with instance attributes emp_id, emp_name, and department. Display all employee details.
class Employee:
    def __init__(self, emp_id, emp_name, department):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.department = department

e1 = Employee(101, "Riya", "IT")
e2 = Employee(102, "Amit", "HR")

print(e1.emp_id, e1.emp_name, e1.department)
print(e2.emp_id, e2.emp_name, e2.department)



#Challenge 23:Create a class Hospital with instance attributes doctor_name and specialization. Create multiple objects and display details.
class Hospital:
    def __init__(self, doctor_name, specialization):
        self.doctor_name = doctor_name
        self.specialization = specialization

d1 = Hospital("Dr. Mehta", "Cardiology")
d2 = Hospital("Dr. Patil", "Neurology")

print(d1.doctor_name, d1.specialization)
print(d2.doctor_name, d2.specialization)



#Challenge 24:Create a class Course with instance attributes course_name, duration, and fees. Display course details.
class Course:
    def __init__(self, course_name, duration, fees):
        self.course_name = course_name
        self.duration = duration
        self.fees = fees

c1 = Course("Python", "3 months", 5000)
print(c1.course_name, c1.duration, c1.fees)



#Challenge 25:Create a class CricketPlayer with instance attributes player_name, runs, and matches. Display player details.
class CricketPlayer:
    def __init__(self, player_name, runs, matches):
        self.player_name = player_name
        self.runs = runs
        self.matches = matches

cp1 = CricketPlayer("Sachin", 18000, 400)
print(cp1.player_name, cp1.runs, cp1.matches)

#Challenge 26:Create a class Rectangle with an instance method calculate_area(). Take length and width from constructor.
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def calculate_area(self):
        return self.length * self.width

r = Rectangle(10, 5)
print("Area:", r.calculate_area())

#Challenge 27:Create a class Circle with an instance method calculate_area(). Take radius from constructor.
class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    def calculate_area(self):
        return 3.14 * self.radius * self.radius

c = Circle(7)
print("Area:", c.calculate_area())

#Challenge 28:Create a class Employee with an instance method annual_salary(). Calculate yearly salary.
class Employee:
    def __init__(self, name, monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary
    
    def annual_salary(self):
        return self.monthly_salary * 12

e1 = Employee("Riya", 40000)
print("Annual Salary:", e1.annual_salary())

#Challenge 29:Create a class Student with an instance method calculate_percentage(). Calculate percentage from marks.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    def calculate_percentage(self):
        total = sum(self.marks)
        return total / len(self.marks)

s1 = Student("Riya", [80, 90, 70, 85, 75])
print("Percentage:", s1.calculate_percentage())



#Challenge 30:Create a class BankAccount with methods deposit() and withdraw(). Update account balance.
class BankAccount:
    def __init__(self, acc_no, holder, balance):
        self.acc_no = acc_no
        self.holder = holder
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount, "New Balance:", self.balance)
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount, "New Balance:", self.balance)
        else:
            print("Insufficient Balance")

a1 = BankAccount(123, "Riya", 10000)
a1.deposit(2000)
a1.withdraw(5000)
