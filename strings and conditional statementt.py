"""strings and condtional stament"""
#escape seqence charcter
str="IF you are bad \n your dad"
print(str)
str="my name is \n umang"
print(str)

###basic operator
##concentration 
str1="umang"
str2="dubey"
print(str1+str2)
#example2 
str3=" lagawelu jab lipstick " 
str4=" hilela aara distric " 
str5=" jila top lagela " 
print(str3 +str4 +str5)

#example3
val1=6
val2=4
val3=3
print(val1+val2+val3)

##length of str 
str="umang dubey"
print(len(str))

#example
val="my name is kallu kalia"
print(len(val))

##INDEXING
str="my self umang kumar dubey"
print(str[11])
print(str[22])
print(str[23])

##slicing 
str="jawabi mor jarata ee raja"
print(str[1:3])
print(str[4:9])


"""STRING FUNCTION"""
str = "my self umang"
print(str.endswith("ang"))


str="lund le le mera"
print(str.capitalize())  #for first characeter capi.


str="how are you"
print(str.replace('o', 'a'))
#example 2
str="say no to next chance and no to career"
print(str.replace('no', 'yes'))


str="why are you mentally fucked up"
print(str.find("you"))
print(str.find("up"))


str="how have you been im fine i hope you are doing well"
print(str.count('o'))  #for count charcter
print(str.count('e'))


