"""LOOPS CLASS 2
#del key
class student:
	def __init__(self , name):
		self.name = name
s1 = student("umang")
#del s1
print(s1)

#private (__) hide secret things 
class account:
	def __init__(self , acc_no , acc_pass):
		self.acc_no = acc_no
		self.__acc_pass = acc_pass
acc1 = account("12333" , "abcbd")
print(acc1.acc_no)
print(acc1.__acc_pass)"""

## INHERITANCE- when one class(child/derived) derives the properties & method of another classb(parent/base) 
class Car:
    @staticmethod
    def start():
        print("car started")

    @staticmethod
    def stop():
        print("car stopped..")


class ToyotaCar(Car):
    def __init__(self, name):
        self.name = name


car1 = ToyotaCar("Fortuner")
car2 = ToyotaCar("Prius")

print(car1.name)
print(car2.name)
car1.start()          # just call it; don’t print the returned None

#- there are three types of inheritance
#multi level inheritance
class A:
	varA = "welcome to class A"
class B:
	varB = "welcome to class B"
class C(A , B):
	varC = "welcome to class C"
c1 = C()
print(c1.varC)
print(c1.varB)
print(c1.varA)


##super method - this method is used to access methods of the parent class
class Parent:
    def show(self):
        print("Parent method")

class Child(Parent):
    def show(self):
        super().show()  # calls Parent's show()
        print("Child method")

c = Child()
c.show()


##class method 
class Person:
    name = "umang"

    @classmethod
    def change_name(cls, new_name):   # method name me space nahi hota
        cls.name = new_name

# object banaya
p1 = Person()

# classmethod ko call kiya
p1.change_name("rahul kumar")

print(p1.name)       # rahul kumar
print(Person.name)   # rahul kumar

#example
class Student:
    def __init__(self, phy, che, maths):
        self.phy = phy
        self.che = che
        self.maths = maths
        self.percentage = (self.phy + self.che + self.maths)/3

  
       
stu1 = Student(87, 77, 99)
print(stu1.percentage)


"""polymorphism: operation overloading"""
#operations 
print(4 +5 )
print("umang" + "dubey")

#overloading
a = [1, 2, 3]
b = [4, 5, 6]
c = [i+j for i, j in zip(a, b)]
print(c)          # [5, 7, 9]

#dunder function
class Vector:
    __slots__ = ('x', 'y')          # memory efficient
    def __init__(self, x=0, y=0):
        self.x, self.y = x, y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(3, 4)
v2 = Vector(1, 2)
v3 = v1 + v2
print(v3)         # Vector(4, 6)


