"""OOPS"""
#attribute -- Attributes are variables that belong to a class or object
#1
class Student:
    def __init__(self, name, age, grade):
        self.name = name      # attribute
        self.age = age        # attribute
        self.grade = grade    # attribute

s1 = Student("Umang", 18, "A")
s2 = Student("Karthik", 20, "B")

print(s1.name, s1.age, s1.grade)  # Umang 18 A
print(s2.name, s2.age, s2.grade)  # Karthik 20 B

#there are two types of attribute
#1 intance , 2 class

#CLASS ATTRIBUTE
class student:
	school_name = "abc school"
s1 = student()
s2 = student()

print(s1.school_name)
print(s2.school_name)

"""ABSTRACTION AND ENCAPSULATION"""
#abs- hide unnessary detail
#encap- wrapping data and fucntion into a single unit


#create account class with 2 attribute balance and account no., create method for debit and credit
class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    # Debit method
    def debit(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Rs", amount, "debited successfully")
            print("Total balance =", self.get_balance())
        else:
            print("Insufficient balance")

    # Credit method
    def credit(self, amount):
        self.balance += amount
        print("Rs", amount, "credited successfully")
        print("Total balance =", self.get_balance())

    # Get balance method
    def get_balance(self):
        return self.balance

# Create account
acc1 = Account(1000, 12344)
print("Initial balance:", acc1.balance, "| Account no:", acc1.account_no)

# Test debit and credit
acc1.debit(200)
acc1.credit(500)
