#list type   

marks = [12.3, 34.4, 34.5, 34.5, 45.5, 45.5, 45.6]
print (marks)
print(type(marks)) 
print(marks[0])
print(marks[1])
print(len(marks)) 

Student =["Aayush", 98.99, 19, "Sitamarhi"]
print(Student)
 
 
student =["Aayush", 98.99, 19, "Sitamarhi"]
print (student[0])
student[0] = "Aaruhi"
print(student)






#list Slicing


marks=[12, 34, 56, 78, 67, 89]

print(marks[1:5])
print(marks[:4])
print(marks[5:])
print(marks[-5:-6])
print(marks[-1:])
print(marks[:-4])



list method



list=[2, 4, 3]
list.append(5)
print(list)  #add num in that collection

list.sort()
print(list)   # create assending order


list.sort(reverse=True)
print(list)             #create dessending order

list.reverse()
print (list)           #create dessending order


list.insert(1, 'p')
print(list)       #add in 1 element P and all are same added with this


list.remove('p')
print (list)   #remove element

list.pop(0)
print(list)    #remove 2 no element


#        different
list=['x', 'f', 'y']
list.append('g')
print(list)  #add num in that collection

list.sort()
print(list)   # create assending order


list.sort(reverse=True)
print(list)             #create dessending order

list.reverse()
print (list)          #create dessending order



list.insert(1, 'p')
print(list)   #add in 1 element P and all are same added with this


list.remove('x')
print (list)   #remove element

list.pop(2)
print(list)    #remove 2 no element







#Tuples in python




tup=(1, 2, 4, 5, 6)
print(tup)
print(type(tup))




tup=(1)
print(tup)
print(type(tup))




tup=("Aayush")
print(tup)
print(type(tup))



tup=(99.94)
print(tup)
print(type(tup))



tup=(1, 2, 4, 5, 6)
print(tup[1:3])


# Tuple Methods




tup=(1, 2, 3, 4, 5, 6)
print(tup.index(2))    #find to 2 in which element
print(tup.count(3))   #how many repert 3 in the element


#WAP to ask to user to enter names of their 3 fav movie & store them in a list

mov=[]
mov1 = input("enter 1st movie:")
mov.append(mov1)
mov2 = input("enter 1st movie:")
mov.append(mov2)
mov3 = input("enter 1st movie:")
mov.append(mov3)

print(mov)



#WAP to check if a list contains a palindrome of element. (HINT:  use copy() mrthod)



list1 =[1, 2, 3]
list2 =[3, 2, 1]

list1=list1.copy()
list1.reverse()

if(list1==list1):
    print("palindrome")
else:
    print("Not palindome")





#WAP to count the number of student with "A" grade in the following tuple



marks =["A", "s", "A", "S", "A"]

print(marks.count("A"))



#Store the above values in a list & short them from "A" to "D"



list=["d", "f", "r", "p"]
list.sort()
print(list)


























































































































