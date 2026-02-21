str1 ="this is a string"
str2 ='aayush'
str3 ='''yuhhh, ummmm'''

"hey i am aayush singh . my age is 19 that's why my born age is 2007"

str1 ="hey i am aayush singh. \n my age is 19."
print(str1)


str1 ="hey i am aayush singh. \t my age is 19."
print(str1)


str1 ="apna"
len1 =len(str1)
print (len1)

str2="hey"
len2 =len(str2)
print (len2)

add = str1 + ""+str2
print (add)
print(len(add))




#index


str="aayush singh"
ch =str[5]
print (ch)

#slicing

str="aayush singh"
print(str[2:8])  #2 to 8
print(str[2:len(str)]) # 2 to all
print(str[2:])  #[2:0]
print(str[:8])  #[0:8]


#slicing -ve index

str="aayush singh"
print(str[-8:-2])  #[-8:-2]
print(str[-8:len(str)]) # -8 to all
print(str[-6:-1])  #[-6:-1]
print(str[-8:-1])  #[-8:-1]



#string functions

str="hey, i am aayush singh. i am 19 years old."
print(str.endswith("old."))  #end with old.  its true 
print(str.capitalize())    # create first letter in capital letter
print(str.replace("a","2"))  #replace a to 2
print(str.find("i"))   #give  5
print(str.find("aayush"))    #give 10
print(str.find("w")) #give -1 because not exist
print(str.count("a"))    #count word or letter
print(str.count("am"))    #count word or letter



#lets  practice

#question is   
# WAP to input user's first name & print it's length.
name =input("input your name:")
print("length of your name is:",len(name))


#WPL to find occurrence of '$' in the string

str="hi i am $ ok $ is not exist what $"
print(str.count("$"))



#conditional Statements


age = 88
if (age>=18):
    print("can apply for license")
elif (age<=18):
    print("can't apply for license")
    
    
    
light="green"

if(light =="green"):
    print("go")              #indentation means proper spacessing
elif(light =="yello"):
    print ("look")
elif(light =="red"):
    print ("stop")
else:
    print("light is broken")
 
print("end of code")







#conditional Statement




marks = int(input("enter your student marks:"))

if(marks >=90):
    Grade="A"
elif(marks >=80 and marks <90):
    Grade="B"
elif(marks >=70 and marks <80):
    Grade="C"
else:
    Grade="F"


print("grade of the student:-->", Grade)
    

#WAP to check if a number entered by the user is odd or even.


num=int(input("enter your number:"))

if(num %2==0):
    print("EVEN")
else:
    print("ODD")



#WAP to find gratest of 4 number entered by the user.

a=int(input("enter your first number:"))
b=int(input("enter your second number:"))
c=int(input("enter your third number:"))
d=int(input("enter your fourth number:"))


if(a>=b and a>=c):
    print("first num is largest",a)
elif(b>=c and c>=d):
    print("second number is largest",b)
elif(c>=d):
    print("third number id largest",c)
else:
    print("fourth number is largest",d)

    


#WAP to check if a number is a multiple of 7 or not.


X=int(input("enter number:"))

if(X %7 ==0):
    print ("multiple of 7")
else:
    print("not a multiple")




































































