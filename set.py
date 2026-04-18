##set in python##
#repeated element stored only once, so itvresoves to 1,2
#1example
collection={2,3,2,2,"umang","dubey"}
print(collection)

##set method
set={1,3,3,"hii","hello"}
#1
print(set.add('a'))
print(set)
#2 
print(set.remove(1))
print(set)
#3 for emptiee the set
print(set.clear())
#4 remove the randomly value
collection={"hello","apan collage", "world"}
print(collection.pop())
print(collection)


#5 combine both set value and return new
value={1,2,3,4}
value={3,1,2,7,8}
print(set.union(value))
 
#6 intersection
set={1,2,3,3}
set={3,7,8,2}
print(set.intersection(set))
  
#practice#
num={2,3,4}
num={"a","b"}
print(set.union(num))

