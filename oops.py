# class Car:

#     def start(self):
#         print("Car is starting")

#     def stop(self):
#         print("Car is stopping")


# # Creating an object
# car1 = Car()

# car1.start()
# car1.stop()#########create an object


# class Car:

#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#     def display(self):
#         print("Brand:", self.brand)
#         print("Color:", self.color)


# car1 = Car("BMW", "Black")
# car2 = Car("Audi", "White")

# car1.display()
# car2.display()##########constructor


# class student:

#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def display(self):
#         print("name : ",self.name)
#         print("age : ",self.age)

# student1=student("abhi","22")
# student2=student("chethan","25")

# student1.display()
# student2.display()###########student example







# class Animal:

#     def eat(self):
#         print("Animal is eating")


# class Dog(Animal):

#     def bark(self):
#         print("Dog is barking")


# dog1 = Dog()

# dog1.eat()
# dog1.bark()###########inheritance


# class vehicle:
#     def start(self):
#         print("vehicle is starting")
# class car(vehicle):
#     def drive(self):
#         print("car is driving")
# car1=car()
# car1.start()
# car1.drive()#########inheritance example

# class Animal:
#     def eat(self):
#         print("Animal is eating")


# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")


# class Puppy(Dog):
#     def weep(self):
#         print("Puppy is weeping")


# p = Puppy()

# p.eat()
# p.bark()
# p.weep()###########multilevel inheritance


    
# class Father:
#     def skills(self):
#         print("Father: Programming")


# class Mother:
#     def talent(self):
#         print("Mother: Singing")


# class Child(Father, Mother):
#     def hobby(self):
#         print("Child: Cricket")


# c = Child()

# c.skills()
# c.talent()
# c.hobby()############multiple inheritance








# class Animal:
#     def eat(self):
#         print("Animal is eating")


# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")


# class Cat(Animal):
#     def meow(self):
#         print("Cat is meowing")


# d = Dog()
# c = Cat()

# d.eat()
# d.bark()

# c.eat()
# c.meow()#############hierarchial inheritance





# class A:
#     def show(self):
#         print("class A")
# class B(A):
#     pass
# class C(A):
#     pass
# class D(B,C):
#     pass
# obj=D()
# obj.show()#######hybrid inheritance





# class BankAccount():
#     def __init__(self,balance):
#         self.__balance=balance
#     def deposit(self,amount):
#         self.__balance +=amount
#     def withdraw(self,amount):
#         if amount<=self.__balance:
#             self.__balance -=amount
#             print("withdraw successful")
#         else:
#             print("insufficient balance")
#     def show_balance(self):
#         print("balance : ",self.__balance)
# account=BankAccount(40000)
# account.deposit(900000)
# account.withdraw(113300)
# account.show_balance()############encapsulation



# class Dog:
#     def sound(self):
#         print("Dog barks")


# class Cat:
#     def sound(self):
#         print("Cat meows")


# dog = Dog()
# cat = Cat()

# dog.sound()
# cat.sound()###########polymorphism




# class vehicle:
#     def start(self):
#         print("vehicle is starting")
# class bike(vehicle):
#     def start(self):
#         print("bike is moving")
# class car(vehicle):
#     def start(self):
#         print("car is moving")
# b=bike()
# c=car()
# b.start()
# c.start()#########method overridden polymorphism




# class Calculator:
#     def add(self, a, b, c=0):
#         print(a + b + c)


# obj = Calculator()

# obj.add(10, 20)
# obj.add(10, 20, 30)##############method overloading





# from abc import ABC, abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass


# class Dog(Animal):

#     def sound(self):
#         print("Dog barks")


# class Cat(Animal):

#     def sound(self):
#         print("Cat meows")

# d = Dog()
# c = Cat()

# d.sound()
# c.sound()##########3abstraction



# from abc import ABC, abstractmethod
# class payment(ABC):
#     @abstractmethod
#     def pay(self):
#         pass
# class upi(payment):
#     def pay(self):
#         print("payment through upi")
# upi=upi()
# upi.pay()#########abstraction example
