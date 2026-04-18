###dictionary and set###
dict={
  "value" : "integar",
  "name" : "umang",
  "marks" : "99.2",
}

print(dict)
print(type(dict))

#example 2
info={
   "name" : "umang",
   "age" : "22",
   "claas" : "btech mechinal",
   "subject " :  ["pthon", "java", "c++"] ,
   21 : 88.2
}
print(info)
info["class"] : "btech cs "
print(info)
info["age"]="21"
print(info)

null_dict={}
null_dict["subject"]="js"
print(null_dict)

##nested dictionary  #dictionary ke andar dictionsary
student={
 "name" : "umang",
 "marks" : "22.3",
   "subject" : {
      "maths" : "88",
      "physics" : "66",
      }
}
print(student)
print(student["subject"])
print(student["subject"]["maths"])

#example2
info={
 "student" : ["umang" , "raunak"],
 "marks" : [89 , 78],
  "subject":{
   "maths" : 88,
   "chemistry" : 90,
  }
}
print(info)
print(info["student"])
print(info["subject"],["maths"])

##  dictionary method 
info={
"subject" : "maths",
"marks" : "88",
    "grade":{
   "maths" : "A",
   }
}
print(info)
#1 for return all key
print(info.keys())
print(len(info))
#2 for return all values
print(info.values())
#3 for return all value and key 
print(info.items())
#4 return the key as order to value 
print(info.get("subject"))
print(info.get("marks"))



