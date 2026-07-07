# Question 1:Create a School Management System using Person, Student, Teacher and TeachingAssistant classes. Display complete details of a Teaching Assistant.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

class TeachingAssistant(Student, Teacher):
    def __init__(self, name, age, roll_no, subject):
        Student.__init__(self, name, age, roll_no)
        Teacher.__init__(self, name, age, subject)

    def show_details(self):
        print("Name:", self.name, "Age:", self.age, "Roll No:", self.roll_no, "Subject:", self.subject)

ta = TeachingAssistant("Riya", 22, 101, "Math")
ta.show_details()



# Question 2:Create a Vehicle Management System using Vehicle, Car, Bike, ElectricCar and SportsElectricCar classes.
class Vehicle:
    def __init__(self, company):
        self.company = company

class Car(Vehicle):
    def __init__(self, company, model):
        super().__init__(company)
        self.model = model

class Bike(Vehicle):
    def __init__(self, company, model):
        super().__init__(company)
        self.model = model

class ElectricCar(Car):
    def __init__(self, company, model, battery):
        super().__init__(company, model)
        self.battery = battery

class SportsElectricCar(ElectricCar):
    def __init__(self, company, model, battery, speed):
        super().__init__(company, model, battery)
        self.speed = speed

sec = SportsElectricCar("Tesla", "Model S", "100kWh", "250km/h")
print(sec.company, sec.model, sec.battery, sec.speed)



# Question 3:Create an Employee System using Employee, Developer, Manager and TechLead classes. Show coding and team-management functionalities.
class Employee:
    def __init__(self, name):
        self.name = name

class Developer(Employee):
    def coding(self):
        print(self.name, "is coding...")

class Manager(Employee):
    def manage_team(self):
        print(self.name, "is managing the team...")

class TechLead(Developer, Manager):
    pass

tl = TechLead("Amit")
tl.coding()
tl.manage_team()



# Question 4:Create a Hospital System using Person, Doctor, Nurse and HeadNurse classes.
class Person:
    def __init__(self, name):
        self.name = name

class Doctor(Person):
    def __init__(self, name, specialization):
        super().__init__(name)
        self.specialization = specialization

class Nurse(Person):
    def __init__(self, name, ward):
        super().__init__(name)
        self.ward = ward

class HeadNurse(Nurse):
    def __init__(self, name, ward, experience):
        super().__init__(name, ward)
        self.experience = experience

hn = HeadNurse("Sneha", "ICU", 10)
print(hn.name, hn.ward, hn.experience)



# Question 5:Create an Animal class and derive Dog, Cat and Cow classes. Implement sound() method in each class.
class Animal:
    def sound(self): pass

class Dog(Animal):
    def sound(self): print("Woof!")

class Cat(Animal):
    def sound(self): print("Meow!")

class Cow(Animal):
    def sound(self): print("Moo!")

for a in [Dog(), Cat(), Cow()]:
    a.sound()



# Question 6:Create a BankAccount class and derive SavingsAccount, CurrentAccount and FixedDepositAccount classes.
class BankAccount:
    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.balance = balance

class SavingsAccount(BankAccount): pass
class CurrentAccount(BankAccount): pass
class FixedDepositAccount(BankAccount): pass

sa = SavingsAccount(123, 5000)
print(sa.acc_no, sa.balance)



# Question 7:Create an Employee class and derive Developer, Tester and Designer classes. Override work() method.
class Employee:
    def work(self): print("Employee working...")

class Developer(Employee):
    def work(self): print("Developer coding...")

class Tester(Employee):
    def work(self): print("Tester testing...")

class Designer(Employee):
    def work(self): print("Designer designing...")

for e in [Developer(), Tester(), Designer()]:
    e.work()



# Question 8:Create a Shape class and derive Circle, Rectangle and Square classes. Display area calculations.
class Shape: pass

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14 * self.r * self.r

class Rectangle(Shape):
    def __init__(self, l, w): self.l, self.w = l, w
    def area(self): return self.l * self.w

class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s * self.s

print("Circle:", Circle(5).area())
print("Rectangle:", Rectangle(4, 6).area())
print("Square:", Square(4).area())



# Question 9:Create Shape, Circle, Rectangle and Triangle classes. Override area() method and call it using a loop.
class Shape:
    def area(self): pass

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14 * self.r * self.r

class Rectangle(Shape):
    def __init__(self, l, w): self.l, self.w = l, w
    def area(self): return self.l * self.w

class Triangle(Shape):
    def __init__(self, b, h): self.b, self.h = b, h
    def area(self): return 0.5 * self.b * self.h

shapes = [Circle(5), Rectangle(4, 6), Triangle(3, 7)]
for s in shapes:
    print("Area:", s.area())

# Question 10:Create Payment, CreditCardPayment, UPIPayment and NetBankingPayment classes. Override pay() method.
class Payment:
    def pay(self): pass

class CreditCardPayment(Payment):
    def pay(self): print("Paid using Credit Card")

class UPIPayment(Payment):
    def pay(self): print("Paid using UPI")

class NetBankingPayment(Payment):
    def pay(self): print("Paid using Net Banking")

for p in [CreditCardPayment(), UPIPayment(), NetBankingPayment()]:
    p.pay()



# Question 11:Create Notification, EmailNotification, SMSNotification and PushNotification classes. Override send() method.
class Notification:
    def send(self): pass

class EmailNotification(Notification):
    def send(self): print("Email sent")

class SMSNotification(Notification):
    def send(self): print("SMS sent")

class PushNotification(Notification):
    def send(self): print("Push notification sent")

for n in [EmailNotification(), SMSNotification(), PushNotification()]:
    n.send()



# Question 12:Create Animal, Dog, Cat and Lion classes. Override make_sound() method.
class Animal:
    def make_sound(self): pass

class Dog(Animal):
    def make_sound(self): print("Woof!")

class Cat(Animal):
    def make_sound(self): print("Meow!")

class Lion(Animal):
    def make_sound(self): print("Roar!")

for a in [Dog(), Cat(), Lion()]:
    a.make_sound()



# Question 13:Create Employee, Developer, Tester and Manager classes. Override role() method.
class Employee:
    def role(self): pass

class Developer(Employee):
    def role(self): print("Developer codes")

class Tester(Employee):
    def role(self): print("Tester tests")

class Manager(Employee):
    def role(self): print("Manager manages")

for e in [Developer(), Tester(), Manager()]:
    e.role()



# Question 14:Create Vehicle, Car, Bike and Bus classes. Override start() method.
class Vehicle:
    def start(self): pass

class Car(Vehicle):
    def start(self): print("Car started")

class Bike(Vehicle):
    def start(self): print("Bike started")

class Bus(Vehicle):
    def start(self): print("Bus started")

for v in [Car(), Bike(), Bus()]:
    v.start()



# Question 15:Create Device, Camera, Phone and SmartPhone classes. Demonstrate runtime polymorphism.
class Device:
    def start(self): pass

class Camera(Device):
    def start(self): print("Camera started")

class Phone(Device):
    def start(self): print("Phone started")

class SmartPhone(Phone):
    def start(self): print("SmartPhone started with apps")

devices = [Camera(), Phone(), SmartPhone()]
for d in devices:
    d.start()


