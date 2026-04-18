def sum(a , b):
	return a + b
	
def sub(a , b):
	return a - b
	
def mul(a , b):
	return a * b

def div(a , b):
	return a / b
	
print (" operation : +,  - , * ,  / ")
choice = input(" operation: ")

num1 = float(input("enter first no.:"))
num2 = float(input("enter second no.:"))

if choice == "+":
	print("value =", sum (num1 , num2 ))

if choice == "-":
	print("value=", sub (num1 , num2))

if choice == "*":
	print("value=", mul (num1 , num2))
	
if choice == "/":
	print("value=", div (num1 , num2))

else:
	print("not found")
	
