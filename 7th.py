
#when we read data

f = open ("demo.txt", "r")
data = f.read()
print(data)
print(type(data))
f.close()


#when we read first 5 letter in that

f = open ("demo.txt", "r")
data = f.read(5 )
print(data)

f.close()


#when we write line and in downward also space

f = open ("demo.txt", "r")


line1 =f.readline()
print (line1)

line2 =f.readline()
print (line2)

line3 =f.readline()
print (line3)



f.close()



#when we write update any input


f = open ("demo.txt", "w")

f.write("yes u are 440")

f.close()


#when we write in next line  overwrite /append

f = open ("demo.txt", "a")

f.write("\nyes u are 440")

f.close()



# when we create any file


f=open("sample.txt", "a")
f.close()



#when we want overwrite to starting

f = open ("demo.txt", "r+")

f.write("okay")

f.close()




# but in this clear overwrite

f = open ("demo.txt", "r+")

f.write("abc")
print(f.read())
f.close()


# jo hoga clear hoke tb write hoga

f = open ("demo.txt", "w+")
print(f.read())
f.write("abc")

f.close()


#  ya jo print hoga aappend hoke print hoga means end k baad print hoke


f = open ("demo.txt", "a+")
print(f.read())
f.write("abc")

f.close()




# with syntax

#read data

with open("demo.txt", "r") as f:
    data=f.read()
    print(data)


#  whose who we want to write  new data


with open("demo.txt", "w") as f:
    f.write("pink")              #pink



#deleting a file



import os
os.remove("sample.txt") 



# create  new file "practice.txt" using python add the following data in it 


with open("practice.txt", "w") as f:
    f.write("hi everyone\nWe are learning file i/o\n")
    f.write("using java\nI like programming in java")


# WAF that replace all occurrences of "java" with "python" in above file


with open("practice.txt", "r") as f:
    data =f.read()

new_data=data.replace("java", "python")
print(new_data)


with open("practice.txt", "w") as f:
    f.write(new_data)


#  search if the word "learning" exist in the file or not

word ="learning"
with open("practice.txt", "r") as f:
    data=f.read()
    if(data.find(word) !=-1):
        print("found")
    else:
        print("Not found")


# 











































































































































































































































