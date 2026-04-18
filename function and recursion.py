""" FUNCTIOIN"""
#1
def cal_sum(a , b):
	sum = a + b
	print(sum)
cal_sum(1 , 2)
cal_sum(1 , 4)

#2
def cal_mul(a , b):
	mul = a * b
	print(mul)
cal_mul(1 , 2)
cal_mul(1 , 4)

#3
def print_umang():
	print("umang")
print_umang()
print_umang()

#4 - avg of 3 number
def avg_num(a, b, c):
	avg = (a + b + c)/3
	print(avg)
avg_num(2, 3, 4)
avg_num(22, 12, 22)

#function in python
#1 built in fuction
#2 user defined fuction

#1 built in function
print("umang", end=" ")
print("dubey")

#example
numbers = [10, 20, 30]

print(len(numbers))      # 3
print(max(numbers))      # 30
print(min(numbers))      # 10
print(sum(numbers))      # 60
print(type(numbers))     # <class 'list'>
print(round(3.14159, 2)) # 3.14
print("finsied")

#2 User defined function
#function programmer likhenge usse user defined fuction kahenge 
#1
def cal_prod(a=1 , b=2):
	print(a * b)
	return a * b
cal_prod()

#2
def cal_prod(a=23 , b=21):
	print(a * b)
	return a * b
cal_prod()

""" recursion"""
