"""loops"""
#while loops - While loop ek programming ka structure hai jo tab tak koi kaam repeat karta hai jab tak usme di hui condition true hoti hai.
#example
a=1
while a<=10:
	print(a)
	a+=1
print("finished")

#2 reverse
a=10
while a>=1:
	print(a)
	a -= 1
print("finised")

#quetion :print numver from 1 to 20
i=1
while a<=20:
	print(a)
	a+=1
print("finised")

#print number from 100 to 1
i=100
while i >=1:
	print(i)
	i-=1
print("end")

#print multiplcation table of number n
x=2
i=1
while i<=10:
	print(x*i)
	i+=1
   
print("finsed ")
  
#print the element of list by using loops 
x = [2,4,9,16,25,36,49,64,81,100]
i = 0
while i < len(x):
    print(x[i])
    i += 1
print("finised ")
    
#example 2
heros=("spiderman", "ironman", "superman")
i=0
while i< len(heros):
               print(heros[i])
               i+=1
print("finished")      

#example 3
pet=("horse", "cat", "dog")
i=0
while i< len(pet):
	  print(pet[i])
	  i+=1
	  
print("finished")                

	
#search for a number X in this tuple using loops :[1,4,9,16,25,36,49,64,81,100]
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x = 36
i = 0
while i < len(nums):
    if nums[i] == x:
        print("found at idx", i)
        found = True
        break
    i += 1

if not found:
    print("Not found")
		
print("finised")
#for x =29
nums=(1,22,29,28,29,37,39)
x=29
i=0
while i < len(nums):
	if (nums[i]==x):
	    print("found in line",i)
	i+=1
print("finished")



  
"""BREAK AND CONTINUE
break- used to terminate loops
continue- terinate excution in interation and continue"""
#BREAK
i = 1
while i <= 10:
    print(i)
    if i == 3:
        break
    i += 1
print("finised")

#2
nums = (1,4,9,16,25,36,49,64,81,64,100)
x = 64
i = 0
while i < len(nums):
    if nums[i] == x:
        print("found at index", i)
        break
    i += 1
     
     

#CONTINUE
i = 0
while i <= 5:
    if i == 4:
        i += 1
        continue  # skip printing for 4
    print(i)
   
    i += 1
    
#2
while i <= 5:
    if x == 3:
        i += 1  # increment before continue to avoid infinite loop
        continue
    print(i)
    i += 1




 

	



	