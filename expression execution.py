##string and string can operate with +
a,b="2",3
txt="@"
print ((a+txt)*b)
#or
a,b="2","3"
txt="$"
print(a+b+txt)

##numeric value can operate with all arithmetic operators
a,b=2,3
c=2
print(a+b*c)
#or 
a=2
b=3
c=4
print(a*b+c)

##arthmetic expresion with integer and float will result in float 
a,b=3,4
b=2.2
print(a/b+c)
#or
a=3
b=2.2
print(a+b)
print (a*b)

##result of division operator with two integer will be float
a=5
b=5
print(a/b)
#or 
a,b=5,6
c=2
print(a/b+c)

##integer division with flaot and integer will give int displayed as a float 
a,b=2,3
c=2
print(a/b)
print (a/c)
print(a/b/c)

##floor gives closest integer , which is lesser than or equal to the float value
a,b=2,4
c=7
print(a//b)
print(b//c//a)

#or
a=2
b=4
c=1
print(b//a)
print(a//b+c)

#or
a=-2
b=5
c=-3
print(b//a)
print(c//a)
print(b//c)

##remainder is negative when donominator is negative (%=modelo)
a,b=2,3
print(a%b)

#or 
a,b=3,-2
c=2
print(a%b)
print(b%c)
print(c%a%b)
#or
a=5
b=-2
print(a%b)


