#Question 1:Create a file named student.txt and write your name into it.

# Write name into student.txt
# f = open("student.txt", "w")
# f.write("Riya Margale")
# f.close()
# print("Name written successfully.")



# Question 2:Read data from student.txt.

f = open("student.txt", "r")
data = f.read()
print("File Data:", data)
f.close()



# Question 3:Append your city name to the file.

# f = open("student.txt", "a")
# f.write("\nPune")
# f.close()
# print("City appended successfully.")



# Question 4:Read the file using readline().

# f = open("student.txt", "r")
# line = f.readline()
# print("First Line:", line)
# f.close()



# Question 5:Check whether a file exists or not.

# import os

# if os.path.exists("student.txt"):
#     print("File exists.")
# else:
#     print("File does not exist.")



# Question 6:Create a program to store 5 student names in a file and display them.

# f = open("students.txt", "w")
# names = ["Riya", "Amit", "Sneha", "Rahul", "Priya"]
# for n in names:
#     f.write(n + "\n")
# f.close()

# f = open("students.txt", "r")
# print("Student Names:")
# print(f.read())
# f.close()
