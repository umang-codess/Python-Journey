"""WRITE , READ AND APPEND"""
#write
f = open("myfile.txt" , "w")
f.write("this is my fisrt file \n")
f.write("by python ")
f.close()
print("now starting")

#read
f = open("myfile.txt" , "r")
data = f.read()
print(data)

#append
f = open("myfile.txt", "a")  # "a" = append mode
f.write("made by umang dubey!")
f.close()
print("Data appended successfully!")

#for print all program
f = open("myfile.txt" , "r")
content = f.read()
print(content)
print("THE END")

#W+ file -- file me overwrite karta hai
f = open("myfile.txt" , "w+")
f.write("Hello, this is w+ mode!\n")
f.write("File me overwrite karke likha gaya hai.")
# Cursor ab last me hai, isliye read karne se pehle seek(0) karo
f.seek(0)
data = f.read()
print(data)

f.close()


#R+ mode-----
f = open("myfile.txt", "r+")  

# Cursor ab last me hai, seek karke start me wapis aa jao
f.write("Overwritten using r+ mode!")

f.seek(0)
data = f.read()
print("\nAfter writing with r+:")
print(data)

f.close()