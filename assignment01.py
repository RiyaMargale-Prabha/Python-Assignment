# Q1. Write a program to display your name, college name, and favorite programming language using print().

# print("Name: Riya Margale")
# print("College: XYZ College")
# print("Favorite Language: Python")


# Q2.Take user input for name and age, then display: "Hello Sham, you are 22 years old."

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# print(f"Hello {name}, you are {age} years old.")


# Q3.Create variables for: 
# ● Student name 
# ● Roll number 
# ● Percentage 
# ● Passed status Print all values in a formatted way. 

# student_name = "Riya"
# roll_number = 101
# percentage = 85.5
# passed = True
# print(f"Name: {student_name}, Roll No: {roll_number}, Percentage: {percentage}, Passed: {passed}")


# Q5.Create variables of type: 
# ● int 
# ● float 
# ● str 
# ● bool 
# Print each variable with its data type using type()

# a = 10        # int
# b = 12.5      # float
# c = "Hello"   # str
# d = True      # bool
# print(type(a), type(b), type(c), type(d))


# Q6.Take two numbers as input from the user and display their sum. 

# x = int(input("Enter first number: "))
# y = int(input("Enter second number: "))
# print("Sum =", x + y)


# Q7.Take two numbers as input from the user and display their sum. 

# num = float(input("Enter a decimal number: "))
# print("Integer:", int(num))
# print("String:", str(num))


# Q8.Take user input for age and check whether the input type is string or integer

# age = input("Enter age: ")
# if age.isdigit():
#     print("Input type: Integer")
# else:
#     print("Input type: String")


# Q9.Write a program to perform: 
# ● Addition 
# ● Subtraction 
# ● Multiplication 
# ● Division 
# ● Modulus on two user-input numbers.

# x = int(input("Enter first number: "))
# y = int(input("Enter second number: "))
# print("Addition:", x + y)
# print("Subtraction:", x - y)
# print("Multiplication:", x * y)
# print("Division:", x / y)
# print("Modulus:", x % y)


# Q10.Take two numbers and display: 
# ● Greater than 
# ● Less than 
# ● Equal to 
# ● Not equal to comparison results. 

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# print("Greater than:", a > b)
# print("Less than:", a < b)
# print("Equal to:", a == b)
# print("Not equal to:", a != b)


# Q11.Create a login system using logical operators: 
# ● Username must be "admin" 
# ● Password must be "1234" Display login success or failure. 

# username = input("Enter username: ")
# password = input("Enter password: ")
# if username == "admin" and password == "1234":
#     print("Login Successful")
# else:
#     print("Login Failed")


# Q12. Write a program to check whether a number is: 
# ● Positive 
# ● Negative 
# ● Zero 

# num = int(input("Enter a number: "))
# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")


# Q13. Take marks as input and print grade:
#  ● A → 90 and above 
#  ● B → 75 to 89 
#  ● C → 50 to 74 
#  ● Fail → below 50 

# marks = int(input("Enter marks: "))
# if marks >= 90:
#     print("Grade A")
# elif marks >= 75:
#     print("Grade B")
# elif marks >= 50:
#     print("Grade C")
# else:
#     print("Fail")


# Q14. Write a program to check whether a number is even or odd. 

# num = int(input("Enter a number: "))
# print("Even" if num % 2 == 0 else "Odd")


# Q15. Take age as input and determine: 
# ● Child 
# ● Teenager 
# ● Adult 
# ● Senior Citizen

# age = int(input("Enter age: "))
# if age < 13:
#     print("Child")
# elif age < 20:
#     print("Teenager")
# elif age < 60:
#     print("Adult")
# else:
#     print("Senior Citizen")


# Q16. Create a simple calculator using if-elif-else. Operations: 
# ● Addition 
# ● Subtraction 
# ● Multiplication 
# ● Division

# x = int(input("Enter first number: "))
# y = int(input("Enter second number: "))
# op = input("Enter operation (+,-,*,/): ")
# if op == "+":
#     print("Result:", x + y)
# elif op == "-":
#     print("Result:", x - y)
# elif op == "*":
#     print("Result:", x * y)
# elif op == "/":
#     print("Result:", x / y)
# else:
#     print("Invalid Operation")


# Q17. Print numbers from 1 to 20 using a for loop. 

# for i in range(1, 21):
#     print(i)


# Q18. Print all even numbers between 1 and 50. 

# for i in range(2, 51, 2):
#     print(i)


# Q19. Print the multiplication table of a user-input number. 

# n = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(f"{n} x {i} = {n*i}")


# Q20. Use a while loop to print numbers from 10 to 1. 

# i = 10
# while i >= 1:
#     print(i)
#     i -= 1


# Q21. Write a program to calculate the sum of numbers from 1 to 100. 

# total = 0
# for i in range(1, 101):
#     total += i
# print("Sum =", total)




# Q22.Take a number from the user and count how many digits it contains.

# num = input("Enter a number: ")
# print("Digits:", len(num))





# Q23.Print numbers from 1 to 20, but stop the loop when the number becomes 15. 

# for i in range(1, 21):
#     if i == 15:
#         break
#     print(i)





# Q24.Print numbers from 1 to 20, skipping all multiples of 3. 

# for i in range(1, 21):
#     if i % 3 == 0:
#         continue
#     print(i)




# Q25.Create a password checking system that keeps asking until the correct password is entered. 

# while True:
#     pwd = input("Enter password: ")
#     if pwd == "python123":
#         print("Access Granted")
#         break
#     else:
#         print("Wrong password, try again.")


# Q26.Print the following pattern: 
# *
# **
# ***
# ****
# ***** 

# for i in range(1, 6):
#     print("*" * i)


# Q27.Print a multiplication table from 1 to 5 using nested loops

# for i in range(1, 6):
#     for j in range(1, 11):
#         print(f"{i} x {j} = {i*j}")
#     print()


# Q28.Create a number square pattern: 1111 2222 3333 4444 

# for i in range(1, 5):
#     print(str(i) * 4)


# Q29.Create a list of 5 student names and print: 
# ● First student 
# ● Last student 
# ● Total number of students 

# students = ["Riya", "Sham", "Amit", "Neha", "Pooja"]
# print("First:", students[0])
# print("Last:", students[-1])
# print("Total:", len(students))


# Q30.Take 5 numbers from the user and store them in a list. 

# nums = []
# for i in range(5):
#     nums.append(int(input("Enter number: ")))
# print(nums)


# Q31.Perform the following operations on a list: 
# ● append() 
# ● remove() 
# ● pop() 
# ● sort() 

# lst = [10, 20, 30]
# lst.append(40)
# lst.remove(20)
# lst.pop()
# lst.sort()
# print(lst)


# Q32.Print all elements of a list using a loop

# for item in [1, 2, 3, 4, 5]:
#     print(item)


# Q33.Find: 
# ● Maximum value 
# ● Minimum value 
# ● Sum of all elements from a number list. 

# nums = [10, 25, 5, 40, 15]
# print("Max:", max(nums))
# print("Min:", min(nums))
# print("Sum:", sum(nums))


# Q34.Create a list of 10 numbers and print: 
# ● First 5 elements 
# ● Last 3 elements 
# ● Alternate elements using slicing.

# nums = [1,2,3,4,5,6,7,8,9,10]
# print("First 5:", nums[:5])
# print("Last 3:", nums[-3:])
# print("Alternate:", nums[::2])


# Q35.Create a tuple containing: 
# ● Name 
# ● Age 
# ● City Print all values separately. 

# student = ("Riya", 20, "Pune")
# print("Name:", student[0])
# print("Age:", student[1])
# print("City:", student[2])


# Q36.Try changing a tuple value and observe what happens. 

# t = (1,2,3)
# # t[0] = 10 
# print("Tuples cannot be changed!")


# Q37.Create a tuple with 5 numbers and find: 
# ● Maximum value 
# ● Minimum value 
# ● Total sum 

# t = (10, 20, 30, 40, 50)
# print("Max:", max(t))
# print("Min:", min(t))
# print("Sum:", sum(t))


# Q38.Perform tuple packing and unpacking using student details. 

# student = ("Riya", 101, 85.5)
# name, roll, percent = student
# print(name, roll, percent)


# Q39.Create a mini ATM menu: 
# ● Check balance 
# ● Deposit 
# ● Withdraw 
# ● Exit Use loops and conditional statements. 

# balance = 1000
# while True:
#     print("\n1.Check Balance\n2.Deposit\n3.Withdraw\n4.Exit")
#     choice = int(input("Enter choice: "))
#     if choice == 1:
#         print("Balance:", balance)
#     elif choice == 2:
#         amt = int(input("Enter deposit amount: "))
#         balance += amt
#     elif choice == 3:
#         amt = int(input("Enter withdraw amount: "))
#         if amt <= balance:
#             balance -= amt
#         else:
#             print("Insufficient Balance")
#     elif choice == 4:
#         break


# Q40.Create a student result management program using lists and conditions.Requirements: 
# ● Store student marks 
# ● Calculate average 
# ● Display grade 
# ● Show highest marks 

# marks = [85, 90, 78, 88, 95]
# avg = sum(marks) /

