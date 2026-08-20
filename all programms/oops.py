# class Employee:
#     pass
# Employee1 = Employee()
# Employee2 = Employee()

# class employee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

# class BankAccount:
#     def deposwit(self):
#         pass
#     def withdraw(self):
#         pass
#     def check_balance(self):
#         pass

# we don't use oops means this
# customer1_name = "Ravi"
# customer1_balance = 1000

# customer2_name = "Sai"
# customer2_balance = 2000

# customer3_name = "Sunny"
# customer3_balance = 3000

# # then
# def deposit(balance, amount):
#     return balance + amount
# def withdraw(balance, amount):
#     return balance - amount

# managing evering bacomes difficult.
# but in oop allows us to model each customer/account as an object.
# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount

#     def withdraw(self, amount):
#         self.balance -= amount

# # without means to create this like
# account1 = BankAccount("Ravi", 10000)
# account2 = BankAccount("Kiran", 20000)
# account3 = BankAccount("Sai", 30000)

# # now this each object maintains its own data
# account1.deposit(5000)
# account2.withdraw(3000)

# self is a reference to current instance of a class. it is used to access instance variable and instance method.
# class Student:

#     def show(self):
#         print(self)
# student1 = Student()
# student1.show()

# __init__ it calls automatically when object are created
# self.name is an instance variable
# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

# method is a function defined inside a classs
# class calculator:
#     def add(self, a, b):
#         return a + b
#     def subtaract(self, a, b):
#         return a - b
#     def multiply(self, a, b):
#         return a * b
# calc = calculator()

# print(calc.add(10, 20))
# print(calc.subtract(20, 5))
# print(calc.multiply(5, 4))

# # class method ---> it works with class rather than particular object.
# class employee:
#     company = "ABC"
#     @classmethod
#     def change_company(cls, new_company):
#         cls.company = new_company

# static method doesn't require self or cls\
# class Calculator:
#     @staticmethod
#     def add(a, b):
#         return a + b
# print(Calculator.add(10, 20))
# when we use static method that function logically belongs to a class but doesn't need object/class data.

# private--> means self.__salary it will use
# class employee:
#     def __init__(self, salary):
#         self.__salary = salary

#     def get_salary(self):
#         return self.__salary
# emp = employee(5000)
# print(emp.get_salary())

# common encapsulation code

# inheritance
# class Vehicle:
#     def start(self):
#         print("Vehicle is started")
# class Car(Vehicle):
#     def drive(self):
#         print("Car is driving")
# car = Car()
# car.start()
# car.drive()

# # single inheritance
# class Animal:
#     def eat(self):
#         print("Eating")

# class dog(Animal):
#     def bark(self):
#         print("Barking")
# Animal = dog()
# Animal.eat()
# Animal.bark()

# # multible inheitance
# class Father:
#     def father_property(self):
#         print("Father property")
# class Mother:
#     def mother_property(self):
#         print("Mother property")
# class child(Father, Mother):
#     pass
# child = child()
# child.father_property()
# child.mother_property()

# # multilevel\
# class Animal:
#     def eat(self):
#         print("Eating")
# class Dog(Animal):
#     def bark(self):
#         print("Barking")
# class Puppy(Dog):
#     def play(self):
#         print("playing")

# p = Puppy()
# p.eat()
# p.bark()
# p.play()

# # hierarchical inheritance
# class Vehicle:
#     def start(self):
#         print("Vehicle is started")
# class car(Vehicle):
#     pass
# class Bike(Vehicle):
#     pass
# Vehicle = car()
# Vehicle.start()

# # super()--> commonly used to call parent-class behaviour
# class parent:
#     def __init__(self):
#         print("Parent constructor")
# class child(parent):
#     def __init__(self):
#         super().__init__()
#         print("Child constructor")
# object = child()

# # method overriding
# class Animal():
#     def sound(self):
#         print("Animal sound")
# class dog():
#     def sound(self):
#         print("dog barks")
# dog = dog()
# dog.sound()

# polymorphism --> poly = many --> morphism = forms
# so, it means one interface can represent the different behaviors.
# class Dog:
#     def sound(self):
#         print("Bark")
# class Cat:
#     def sound(self):
#         print("Meow")
# animals = [Dog(), Cat()]
# for animal in animals:
#     animal.sound()

# Duck type --> IF OBJECT BEHAVES LIKE THE REQUIRED TYPE, PYTHON CAN USE IT
# class Dog :
#     def speak(self):
#         print("Bark")
# class Person:
#     def speak(self):
#         print("Hello")
# def make_speak(obj):
#     obj.speak()
# make_speak(Dog())
# make_speak(Person)

# abstraction --> hiding the internal details and showing it's funcanlity
# it means whatever unnessary implementation details are there to hide that and to show only what user needs that will show.
# abstract class 
# from abc import ABC, abstractmethod

# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
# class Car(Vehicle):
#     def start(self):
#         print("Car starts with key")
# car = Car()
# car.start()


