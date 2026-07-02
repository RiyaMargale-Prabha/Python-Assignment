# Question 1 (Hybrid Inheritance) 
# -Create a School Management System using Person, Student, Teacher and TeachingAssistant classes. Display complete details of a Teaching Assistant. 
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

class TeachingAssistant(Student, Teacher):
    def __init__(self, name, age, course, subject):
        Student.__init__(self, name, age, course)
        Teacher.__init__(self, name, age, subject)

    def display_details(self):
        print(f"TA Name: {self.name}, Age: {self.age}, Course: {self.course}, Subject: {self.subject}")

ta = TeachingAssistant("Riya", 22, "Computer Science", "Python")
ta.display_details()



# Question 2 (Hybrid Inheritance) 
# -Create a Vehicle Management System using Vehicle, Car, Bike, ElectricCar and SportsElectricCar classes. 
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_vehicle(self):
        print("Brand :", self.brand)
        print("Model :", self.model)

class Car(Vehicle):
    def __init__(self, brand, model, fuel_type):
        super().__init__(brand, model)
        self.fuel_type = fuel_type

    def display_car(self):
        print("Fuel Type :", self.fuel_type)

class Bike(Vehicle):
    def __init__(self, brand, model, bike_type):
        super().__init__(brand, model)
        self.bike_type = bike_type

    def display_bike(self):
        print("Bike Type :", self.bike_type)

class ElectricCar(Car):
    def __init__(self, brand, model, fuel_type, battery_capacity):
        super().__init__(brand, model, fuel_type)
        self.battery_capacity = battery_capacity

    def display_electric_car(self):
        print("Battery Capacity :", self.battery_capacity, "kWh")

class SportsElectricCar(ElectricCar):
    def __init__(self, brand, model, fuel_type, battery_capacity, top_speed):
        super().__init__(brand, model, fuel_type, battery_capacity)
        self.top_speed = top_speed

    def display_sports_car(self):
        print("Top Speed :", self.top_speed, "km/h")

car = SportsElectricCar("Tesla", "Roadster", "Electric", 200, 400)

print("------ Vehicle Details ------")
car.display_vehicle()
car.display_car()
car.display_electric_car()
car.display_sports_car()

print("\n------ Bike Details ------")
bike = Bike("Royal Enfield", "Classic 350", "Cruiser")
bike.display_vehicle()
bike.display_bike()


# Question 3 (Hybrid Inheritance) 
# -Create an Employee System using Employee, Developer, Manager and TechLead classes. Show coding and team-management functionalities. 
class Employee:
    def __init__(self, name):
        self.name = name

class Developer(Employee):
    def code(self):
        print(f"{self.name} is coding...")

class Manager(Employee):
    def manage_team(self):
        print(f"{self.name} is managing the team...")

class TechLead(Developer, Manager):
    def __init__(self, name):
        Developer.__init__(self, name)
        Manager.__init__(self, name)

tl = TechLead("Pravin")
tl.code()
tl.manage_team()



#  Question 4 (Hybrid Inheritance) 
# -Create a Hospital System using Person, Doctor, Nurse and HeadNurse classes.
class Doctor(Person):
    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization

class Nurse(Person):
    def __init__(self, name, age, ward):
        super().__init__(name, age)
        self.ward = ward

class HeadNurse(Nurse, Doctor):
    def __init__(self, name, age, ward, specialization):
        Nurse.__init__(self, name, age, ward)
        Doctor.__init__(self, name, age, specialization)

    def display(self):
        print(f"Head Nurse: {self.name}, Age: {self.age}, Ward: {self.ward}, Specialization: {self.specialization}")

hn = HeadNurse("Sneha", 30, "ICU", "Cardiology")
hn.display()



#  Question 5 (Hierarchical Inheritance) 
# -Create an Animal class and derive Dog, Cat and Cow classes. Implement sound() method in each class. 
class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog says Woof!")

class Cat(Animal):
    def sound(self):
        print("Cat says Meow!")

class Cow(Animal):
    def sound(self):
        print("Cow says Moo!")

for animal in [Dog(), Cat(), Cow()]:
    animal.sound()





#  Question 6 (Hierarchical Inheritance) 
# -Create a BankAccount class and derive SavingsAccount, CurrentAccount and FixedDepositAccount classes. 

class BankAccount:
    def account_type(self):
        print("This is a Bank Account")

class SavingsAccount(BankAccount):
    def account_type(self):
        print("Savings Account")

class CurrentAccount(BankAccount):
    def account_type(self):
        print("Current Account")

class FixedDepositAccount(BankAccount):
    def account_type(self):
        print("Fixed Deposit Account")

s = SavingsAccount()
c = CurrentAccount()
f = FixedDepositAccount()

s.account_type()
c.account_type()
f.account_type()



#  Question 7 (Hierarchical Inheritance) 
# -Create an Employee class and derive Developer, Tester and Designer classes. Override work() method. 
class Employee:
    def work(self):
        print("Employee is working")

class Developer(Employee):
    def work(self):
        print("Developer writes code")

class Tester(Employee):
    def work(self):
        print("Tester tests software")

class Designer(Employee):
    def work(self):
        print("Designer creates UI designs")

d = Developer()
t = Tester()
des = Designer()

d.work()
t.work()
des.work()



#  Question 8 (Hierarchical Inheritance) 
# -Create a Shape class and derive Circle, Rectangle and Square classes. Display area calculations. 
class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        print("Area of Circle =", 3.14 * self.r * self.r)

class Rectangle(Shape):
    def __init__(self, l, b):
        self.l = l
        self.b = b

    def area(self):
        print("Area of Rectangle =", self.l * self.b)

class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        print("Area of Square =", self.s * self.s)

c = Circle(5)
r = Rectangle(4, 6)
s = Square(4)

c.area()
r.area()
s.area()



#  Question 9 (Polymorphism) 
# -Create Shape, Circle, Rectangle and Triangle classes. Override area() method and call it using a loop.
class Shape:
    def area(self):
        pass

class Circle(Shape):
    def area(self):
        print("Circle Area =", 3.14 * 5 * 5)

class Rectangle(Shape):
    def area(self):
        print("Rectangle Area =", 6 * 4)

class Triangle(Shape):
    def area(self):
        print("Triangle Area =", 0.5 * 8 * 5)

shapes = [Circle(), Rectangle(), Triangle()]

for shape in shapes:
    shape.area()



#  Question 10 (Polymorphism) 
# -Create Payment, CreditCardPayment, UPIPayment and NetBankingPayment classes. Override pay() method. 
class Payment:
    def pay(self):
        print("Payment processing")

class CreditCardPayment(Payment):
    def pay(self):
        print("Payment made using Credit Card")

class UPIPayment(Payment):
    def pay(self):
        print("Payment made using UPI")

class NetBankingPayment(Payment):
    def pay(self):
        print("Payment made using Net Banking")

payments = [CreditCardPayment(), UPIPayment(), NetBankingPayment()]

for payment in payments:
    payment.pay()



#  Question 11 (Polymorphism) 
# -Create Notification, EmailNotification, SMSNotification and PushNotification classes. Override send() method. 
class Notification:
    def send(self):
        print("Sending Notification")

class EmailNotification(Notification):
    def send(self):
        print("Email Notification Sent")

class SMSNotification(Notification):
    def send(self):
        print("SMS Notification Sent")

class PushNotification(Notification):
    def send(self):
        print("Push Notification Sent")

notifications = [EmailNotification(), SMSNotification(), PushNotification()]

for n in notifications:
    n.send()



#  Question 12 (Polymorphism) 
# -Create Animal, Dog, Cat and Lion classes. Override make_sound() method. 
class Animal:
    def make_sound(self):
        print("Animal makes sound")

class Dog(Animal):
    def make_sound(self):
        print("Dog says Woof")

class Cat(Animal):
    def make_sound(self):
        print("Cat says Meow")

class Lion(Animal):
    def make_sound(self):
        print("Lion Roars")

animals = [Dog(), Cat(), Lion()]

for animal in animals:
    animal.make_sound()



#  Question 13 (Polymorphism) 
# -Create Employee, Developer, Tester and Manager classes. Override role() method. 
class Employee:
    def role(self):
        print("Employee")

class Developer(Employee):
    def role(self):
        print("Role: Developer")

class Tester(Employee):
    def role(self):
        print("Role: Tester")

class Manager(Employee):
    def role(self):
        print("Role: Manager")

employees = [Developer(), Tester(), Manager()]

for emp in employees:
    emp.role()



#  Question 14 (Polymorphism) 
# -Create Vehicle, Car, Bike and Bus classes. Override start() method. 
class Vehicle:
    def start(self):
        print("Vehicle Starts")

class Car(Vehicle):
    def start(self):
        print("Car starts with key")

class Bike(Vehicle):
    def start(self):
        print("Bike starts with self-start")

class Bus(Vehicle):
    def start(self):
        print("Bus starts with ignition")

vehicles = [Car(), Bike(), Bus()]

for vehicle in vehicles:
    vehicle.start()



#  Question 15 (Polymorphism + Inheritance) 
# -Create Device, Camera, Phone and SmartPhone classes. Demonstrate runtime polymorphism.
class Device:
    def feature(self):
        print("General Device")

class Camera(Device):
    def feature(self):
        print("Camera takes photos")

class Phone(Device):
    def feature(self):
        print("Phone makes calls")

class SmartPhone(Phone):
    def feature(self):
        print("SmartPhone makes calls and runs apps")

devices = [Camera(), Phone(), SmartPhone()]

for device in devices:
    device.feature()