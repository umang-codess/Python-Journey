"""writing with syntax"""
# Writing to file
with open("myfile.txt", "w") as f:
    f.write("This is written using with statement")

# Reading from file
with open("myfile.txt", "r") as f:
    data = f.read()
    print(data)
  
# for delete a file
import os
os.remove("myfile.txt")
print("file deleted")
 
###example of with + file delete
import os  

# File create karna
with open("temp.txt", "w") as f:
    f.write("This is a temporary file.")

print("File created!")

# File delete karna
if os.path.exists("temp.txt"):
    os.remove("temp.txt")
    print("File deleted successfully!")
else:
    print("File not found!")