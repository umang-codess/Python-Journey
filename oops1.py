class Student:
    class Category:
        name1 = "umang"
        name2 = "sristi"
        category1 = "general"
        category2 = "obc"

s1 = Student()
c1 = Student.Category()   # or: Category = Student.Category; c1 = Category()
print(s1)
print(Student.Category.name1)
print(Student.Category.name2)
print(c1.category1)

#2
class car:
	car = "audi"
	colour = "red"
	price = 5000
car1 = car()
print(car1.price)
print(car1.colour)

#3 constructor (init function)
#Bilkul! __init__ Python ka constructor method hai, jo class ka object create hote hi automatically call hota hai. Iska use initial values set karne ke liye hota hai.

#1 example 1
class student:
	def __init__(self , name):
		self.name = name
s1 = student("priyanshu")
s2 = student("anshu")
print(s1.name)
print(s2.name)

#2 example 2
class student:
	def __init__(self , name , age , category):
		self.name = name
		self.age = age 
		self.category = category
s1 =  student("umang" , 20 , "general")
s2 =  student("srishti" , 24 , "obc")
print(s1.name , s1.age , s1.category)
print(s2.name , s2.age , s2.category)

#3 example 3- real world
class bankaccount:
	def __init__(self , owner , balance):
		self.owner = owner
		self.balance = balance
	def deposit(self , amount):
		self.balance += amount
acc = bankaccount("umang" , 1000)
print(acc.owner , acc.balance)
print(acc.balance + 1000)




			