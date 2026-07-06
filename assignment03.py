# Challenge 1: Student Management System Create a Student class. 
# Requirements:
# - Create instance variables: name, age, course.
# - Create a class variable school_name = "ABC College".
# - Create an instance method display_student() to display student details.
# - Create a class method change_school_name() to change the school name.
# - Create 2 student objects and demonstrate the class method. 

# class Student:
#     school_name = "ABC College"   # class variable

#     def __init__(self, name, age, course):
#         self.name, self.age, self.course = name, age, course

#     def display_student(self):    # instance method
#         print(f"Name: {self.name}, Age: {self.age}, Course: {self.course}, School: {Student.school_name}")

#     @classmethod
#     def change_school_name(cls, new_name):   # class method
#         cls.school_name = new_name

# s1 = Student("Riya", 20, "Computer Science")
# s2 = Student("Sham", 21, "IT")

# s1.display_student()
# s2.display_student()

# Student.change_school_name("XYZ University")  # change class variable
# s1.display_student()
# s2.display_student()






# Challenge 2: Employee Counter Create an Employee class. 
# Requirements:
# - Create instance variables: emp_id, emp_name, salary.
# - Create a class variable employee_count to count total employees.
# - Increment the count whenever a new employee object is created.
# - Create an instance method display_employee().
# - Create a class method show_total_employees() to display the total employee count. 

# class Employee:
#     employee_count = 0   # class variable

#     def __init__(self, emp_id, emp_name, salary):
#         self.emp_id, self.emp_name, self.salary = emp_id, emp_name, salary
#         Employee.employee_count += 1   # increment count

#     def display_employee(self):   # instance method
#         print(f"ID: {self.emp_id}, Name: {self.emp_name}, Salary: {self.salary}")

#     @classmethod
#     def show_total_employees(cls):   # class method
#         print("Total Employees:", cls.employee_count)

# e1 = Employee(101, "Riya", 50000)
# e2 = Employee(102, "Sham", 60000)

# e1.display_employee()
# e2.display_employee()
# Employee.show_total_employees()






# Challenge 3: Bank Account System Create a BankAccount class. 
# Requirements:
# - Create instance variables: account_number, holder_name, balance.
# - Create a class variable bank_name = "State Bank of India".
# - Create instance methods deposit(amount), withdraw(amount), check_balance().
# - Create a class method change_bank_name() to update the bank name.
# - Create multiple account objects and test all methods. 

# class BankAccount:
#     bank_name = "State Bank of India"   # class variable

#     def __init__(self, acc_no, holder, balance):
#         self.acc_no, self.holder, self.balance = acc_no, holder, balance

#     def deposit(self, amount):
#         self.balance += amount
#         print(f"{amount} deposited. New Balance: {self.balance}")

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print(f"{amount} withdrawn. New Balance: {self.balance}")
#         else:
#             print("Insufficient balance!")

#     def check_balance(self):
#         print(f"Account: {self.acc_no}, Holder: {self.holder}, Balance: {self.balance}, Bank: {BankAccount.bank_name}")

#     @classmethod
#     def change_bank_name(cls, new_name):
#         cls.bank_name = new_name

# a1 = BankAccount(1001, "Riya", 20000)
# a2 = BankAccount(1002, "Sham", 15000)

# a1.deposit(5000)
# a2.withdraw(2000)
# a1.check_balance()
# a2.check_balance()

# BankAccount.change_bank_name("HDFC Bank")
# a1.check_balance()






# Challenge 4: Mobile Store Inventory Create a Mobile class. 
# Requirements:
# - Create instance variables: brand, model, price.
# - Create a class variable discount_percentage = 10.
# - Create an instance method display_mobile().
# - Create an instance method calculate_discount_price().
# - Create a class method change_discount(new_discount) to update the discount percentage for all mobiles. 

# class Mobile:
#     discount_percentage = 10   # class variable

#     def __init__(self, brand, model, price):
#         self.brand, self.model, self.price = brand, model, price

#     def display_mobile(self):
#         print(f"Brand: {self.brand}, Model: {self.model}, Price: {self.price}")

#     def calculate_discount_price(self):
#         discount = (Mobile.discount_percentage / 100) * self.price
#         return self.price - discount

#     @classmethod
#     def change_discount(cls, new_discount):
#         cls.discount_percentage = new_discount

# m1 = Mobile("Samsung", "Galaxy S21", 50000)
# m2 = Mobile("Apple", "iPhone 13", 70000)

# m1.display_mobile()
# print("Discounted Price:", m1.calculate_discount_price())

# Mobile.change_discount(20)
# print("New Discounted Price:", m2.calculate_discount_price())






# Challenge 5: Library Book Management Create a Book class. 
# Requirements:
# - Create instance variables: book_id, title, author.
# - Create a class variable library_name = "City Library".
# - Create an instance method display_book_info().
# - Create a class method change_library_name() to change the library name.
# - Create at least 3 book objects and display their information before and after changing the library name.

# class Book:
#     library_name = "City Library"   # class variable

#     def __init__(self, book_id, title, author):
#         self.book_id, self.title, self.author = book_id, title, author

#     def display_book_info(self):
#         print(f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Library: {Book.library_name}")

#     @classmethod
#     def change_library_name(cls, new_name):
#         cls.library_name = new_name

# b1 = Book(1, "Python Basics", "John")
# b2 = Book(2, "Java Guide", "Priya")
# b3 = Book(3, "React Handbook", "Sam")

# b1.display_book_info()
# b2.display_book_info()
# b3.display_book_info()

# Book.change_library_name("National Library")

# b1.display_book_info()
# b2.display_book_info()
# b3.display_book_info()
