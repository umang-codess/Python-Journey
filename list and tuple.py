""" list and tuple"""
##list in python
#example
marks=[99.3, 33, 22 ,9.2]
print(marks)
print(type(marks))
print(marks[0])
print(marks[3])

#string are unchangle but list hai
name=["umang, shristi, ujjwal, 11"]
print(name[0])
name[0]="arjun"
print(name)

#example
list=["umang", "general", "6ft", "hindu", "brahmin"]
print(type(list))
print(list[3])
list[2]="upper caste"
list[3]="bajarang daal"
print(list)

##list slicing
list=["umang", "500", "6ft", "hindu", "brahmin"]
print(list[1:3])
list[0]="dubey"
print(list[0:1])
print(list[2:5])


##list methods
list=[1,2,3,4,7]
#1
list.append(2) #for adding one element in last
print(list)
#2
list.sort()
print(list)
#3
list.reverse()
print(list)
#4
list.remove(3)
print(list)


""""tuples in python"""
#example
tup=(34,82,55,92,10)
print(type(tup))

print(tup[4])
print(tup[3])

##slicing
tup=(3, 4, 4, 2 ,6,)
print(tup[1:4])
print(tup[2:3])

##tuple methods
tup=[3,5,5,2,4]
#1
tup.index(2)
#2
tup.count(5)


