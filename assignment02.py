# Q1.Create a dictionary to store:
# -Student name
# -Age
# -Course
# -City
# Print all dictionary values.

student = {
    "name": "Riya",
    "age": 20,
    "course": "Python",
    "city": "Pune"
}
print(student.values())



# Q2.Create a dictionary of employee details and access:
# -Employee name
# -Salary
# -Department
# -using keys.

employee = {
    "name": "Amit",
    "salary": 50000,
    "department": "IT"
}
print("Name:", employee["name"])
print("Salary:", employee["salary"])
print("Department:", employee["department"])



# Q3.Add a new key-value pair to an existing dictionary.
# -Example:
# Add "email" to student details.

student["email"] = "riya@gmail.com"
print(student)



# Q4.Update the value of an existing key in a dictionary.

student["city"] = "Mumbai"
print(student)



# Q5.Remove a key from a dictionary using:
# -pop()
# -del

student.pop("email")   # using pop()
del student["course"]  # using del
print(student)



#Q6.Print all:
# -Keys
# -Values
# -Key-value pairs
# from a dictionary using loops.

for k in student.keys():
    print("Key:", k)

for v in student.values():
    print("Value:", v)

for k, v in student.items():
    print(k, ":", v)



#Q7.Count how many subjects are present in a student marks dictionary.

marks = {"Math": 80, "Science": 75, "English": 90}
print("Total subjects:", len(marks))



#Q8.Create a dictionary containing marks of 5 subjects and calculate the total marks.

marks = {"Math": 80, "Science": 75, "English": 90, "History": 70, "Geography": 85}
total = sum(marks.values())
print("Total Marks:", total)



#Q9.Check whether a key exists in a dictionary or not.

if "Math" in marks:
    print("Math exists")
else:
    print("Math not found")



#Q10.Create a dictionary of products with prices and display only products having price greater than 500.

products = {"Mobile": 1000, "Book": 300, "Laptop": 25000, "Pen": 50}
for p, price in products.items():
    if price > 500:
        print(p, ":", price)



#Q11.Create a set containing 5 numbers and print all elements.

numbers = {1, 2, 3, 4, 5}
print(numbers)

#Q12.Add new elements into a set using add().

numbers.add(6)
print(numbers)



# Q13.Remove an element from a set using:
# -remove()
# -discard()

numbers.remove(3)   # error if not found
numbers.discard(10) # no error if not found
print(numbers)



# Q14.Create two sets and perform:
# -Union
# -Intersection
# -Difference operations.

a = {1, 2, 3}
b = {3, 4, 5}
print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)



#Q15.Find common elements between two sets.
print(a & b)



# Q16.Check whether a particular value exists in a set.

if 2 in a:
    print("Exists")



# Q17.Take a list containing duplicate values and convert it into a set.

lst = [1, 2, 2, 3, 4, 4]
unique = set(lst)
print(unique)



# Q18.Create a set of student names and display the total number of unique students.

students = {"Riya", "Amit", "Sneha", "Riya"}
print("Unique students:", len(students))



# Q19.Create two sets of numbers and check whether both sets are equal or not.

x = {1, 2, 3}
y = {3, 2, 1}
print(x == y)



# Q20.Remove all elements from a set using clear().

x.clear()
print(x)



# Q21.Create a function that prints:
# "Welcome to Python Programming"

def welcome():
    print("Welcome to Python Programming")
welcome()



# Q22.Create a function to add two numbers and display the result.

def add(a, b):
    print("Sum:", a + b)

add(5, 3)



# Q23.Create a function that accepts a name as a parameter and prints:
# "Hello, Rohit"

def greet(name):
    print("Hello,", name)

greet("Rohit")



# Q24.Create a function to find the square of a number.

def square(n):
    return n * n
print(square(4))



# Q25.Write a function to check whether a number is even or odd.

def check(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")
check(7)



# Q26.Create a function to calculate the area of a rectangle.

def area(l, w):
    return l * w
print(area(5, 3))



# Q27.Write a function that returns the greater number between two numbers.

def greater(a, b):
    return a if a > b else b
print(greater(10, 20))



# Q28.Create a function to print numbers from 1 to 10.

def print_numbers():
    for i in range(1, 11):
        print(i)
print_numbers()



# Q29.Write a function to calculate the sum of all numbers in a list.

def sum_list(lst):
    return sum(lst)
print(sum_list([1, 2, 3, 4]))



# Q30.Create a function that checks whether a student is pass or fail based on marks.
# Condition:
# -Pass → marks >= 35
# -Fail → marks < 35

def result(marks):
    if marks >= 35:
        print("Pass")
    else:
        print("Fail")
result(30)



# Q31.Create a function with default arguments.
# -Example:Default city should be "Pune"

def student(name, city="Pune"):
    print(name, "from", city)
student("Riya")
student("Amit", "Mumbai")



#Q32.Create a function using keyword arguments.

def info(name, age):
    print(name, "is", age, "years old")
info(age=20, name="Riya")



#Q33.multiple numbers using *args and prints them.

def show(*nums):
    for n in nums:
        print(n)
show(1, 2, 3, 4)



# Q34.Create a function that returns:
# -Maximum number
# -Minimum number

from a list.
def max_min(lst):
    return max(lst), min(lst)
print(max_min([10, 20, 5, 30]))



#Q35.Write a function to count vowels in a string.

def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    return count
print(count_vowels("Hello World"))

