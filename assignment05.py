# Question 1:Create a Student class with instance variables name and age. Create 3 objects and display their details.
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Riya", 20)
s2 = Student("Amit", 21)
s3 = Student("Sneha", 22)

print(s1.name, s1.age)
print(s2.name, s2.age)
print(s3.name, s3.age)



# Question 2:Create an Employee class with a constructor to initialize employee_id, employee_name, and salary.
class Employee:
    def __init__(self, emp_id, emp_name, salary):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.salary = salary

e1 = Employee(101, "Riya", 50000)
print(e1.emp_id, e1.emp_name, e1.salary)



# Question 3:Create a Car class with instance variables brand and model. Write an instance method to display car details.
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def show(self):
        print("Brand:", self.brand, "Model:", self.model)

c1 = Car("Tata", "Nexon")
c1.show()



# Question 4:Create a BankAccount class with deposit() and withdraw() instance methods.
class BankAccount:
    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount, "Balance:", self.balance)
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount, "Balance:", self.balance)
        else:
            print("Insufficient Balance")

a1 = BankAccount(123, 10000)
a1.deposit(2000)
a1.withdraw(5000)



# Question 5:Create a Book class and create multiple objects to store book information.
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

b1 = Book("Python Basics", "Amit")
b2 = Book("Java Guide", "Sneha")

print(b1.title, b1.author)
print(b2.title, b2.author)



# Question 6:Create a Mobile class with a constructor and display mobile details using an instance method.
class Mobile:
    def __init__(self, company, model):
        self.company = company
        self.model = model
    
    def show(self):
        print("Company:", self.company, "Model:", self.model)

m1 = Mobile("Samsung", "Galaxy S21")
m1.show()



# Question 7:Create a Company class with a class variable company_name shared by all employees.
class Company:
    company_name = "Infosys"   # shared by all employees
    
    def __init__(self, emp_name):
        self.emp_name = emp_name

e1 = Company("Riya")
print(e1.emp_name, Company.company_name)



# Question 8:Create a Product class with a class variable tax_rate and calculate the final product price.
class Product:
    tax_rate = 0.1   # 10%
    
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def final_price(self):
        return self.price + (self.price * Product.tax_rate)

p1 = Product("Laptop", 50000)
print("Final Price:", p1.final_price())



# Question 9:Create a Student class with a class method to update the school name for all students.
class Student:
    school_name = "ABC School"
    
    def __init__(self, name):
        self.name = name
    
    @classmethod
    def update_school(cls, new_name):
        cls.school_name = new_name

s1 = Student("Riya")
print(s1.name, Student.school_name)
Student.update_school("XYZ School")
print(s1.name, Student.school_name)



# Question 10:Create a Vehicle class with a class variable vehicle_count. Count the total number of vehicles created.
class Vehicle:
    vehicle_count = 0
    
    def __init__(self, company):
        self.company = company
        Vehicle.vehicle_count += 1

v1 = Vehicle("Tata")
v2 = Vehicle("Honda")
print("Total Vehicles:", Vehicle.vehicle_count)



# Question 11:Create a Calculator class with static methods add(), subtract(), multiply(), and divide().
class Calculator:
    @staticmethod
    def add(a, b): return a + b
    @staticmethod
    def subtract(a, b): return a - b
    @staticmethod
    def multiply(a, b): return a * b
    @staticmethod
    def divide(a, b): return a / b

print(Calculator.add(10, 5))
print(Calculator.subtract(10, 5))



# Question 12:Create a TemperatureConverter class with a static method to convert Celsius to Fahrenheit.
class TemperatureConverter:
    @staticmethod
    def c_to_f(c):
        return (c * 9/5) + 32

print(TemperatureConverter.c_to_f(37))



# Question 13:Create a Utility class with a static method to check whether a number is even or odd.
class Utility:
    @staticmethod
    def even_odd(n):
        return "Even" if n % 2 == 0 else "Odd"

print(Utility.even_odd(7))



# Question 14:Create a Person class and a Student class that inherits from Person. Display inherited properties.
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no

s1 = Student("Riya", 101)
print(s1.name, s1.roll_no)



# Question 15:Create a Vehicle class and a Bike class that inherits from Vehicle. Add extra properties in Bike.
class Vehicle:
    def __init__(self, company):
        self.company = company

class Bike(Vehicle):
    def __init__(self, company, model):
        super().__init__(company)
        self.model = model

b1 = Bike("Honda", "Shine")
print(b1.company, b1.model)



# Question 16:Create a Shape class and inherit Circle and Rectangle classes from it.
class Shape:
    pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width



# Question 17:Create an Animal class and inherit Dog and Cat classes. Display different sounds using methods.
class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Woof!")

class Cat(Animal):
    def sound(self):
        print("Meow!")

d = Dog()
c = Cat()
d.sound()
c.sound()



# Question 18:Create a Person class with a private variable __salary and access it using getter and setter methods.
class Person:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary
    
    def get_salary(self):
        return self.__salary
    
    def set_salary(self, new_salary):
        self.__salary = new_salary

p1 = Person("Riya", 50000)
print(p1.get_salary())
p1.set_salary(60000)
print(p1.get_salary())



# Question 19:Create a BankAccount class and implement encapsulation using a private balance variable.
class BankAccount:
    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.__balance = balance
    
    def deposit(self, amount):
        self.__balance += amount
    
    def get_balance(self):
        return self.__balance



# Question 20:Create an Employee class with private data and update it using setter methods.
class Employee:
    def __init__(self, emp_name, salary):
        self.__emp_name = emp_name
        self.__salary = salary
    
    def set_salary(self, new_salary):
        self.__salary = new_salary
    
    def get_details(self):
        return self.__emp_name, self.__salary



# Question 21:Create a Library Management System using classes, objects, constructors, and methods.
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def show(self):
        print(self.title, "-", self.author)

b1 = Book("Python", "Amit")
b1.show()



# Question 22:Create a Hospital Management System using inheritance and encapsulation concepts.
class Doctor:
    def __init__(self, name, specialization):
        self.__name = name
        self.__specialization = specialization
    
    def get_details(self):
        return self.__name, self.__specialization



# Question 23:Create a School Management System using class variables, class methods, and instance methods.
class School:
    school_name = "ABC School"
    
    def __init__(self, student_name):
        self.student_name = student_name
    
    @classmethod
    def change_school(cls, new_name):
        cls.school_name = new_name



# Question 24:Create an Online Shopping System using OOP concepts including inheritance.
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price)
        self.quantity = quantity
    
    def total(self):
        return self.price * self.quantity

o1 = Order("Laptop", 50000, 2)
print("Total:", o1.total())



# Question 25:Create a Mini ATM System using encapsulation, constructors, and instance methods
class ATM:
    def __init__(self, acc_no, holder_name, balance=0):
        self.acc_no = acc_no
        self.holder_name = holder_name
        self.__balance = balance   # private variable

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount, "New Balance:", self.__balance)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount, "Remaining Balance:", self.__balance)
        else:
            print("Insufficient Balance")

    def check_balance(self):
        print("Account:", self.acc_no, "Holder:", self.holder_name, "Balance:", self.__balance)


# Example usage
a1 = ATM(12345, "Riya", 10000)
a1.check_balance()
a1.deposit(2000)
a1.withdraw(5000)
a1.check_balance()
