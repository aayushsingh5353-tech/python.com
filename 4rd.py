#Distionary in python 


inf={
    "key" :"aayush",
    "name" : "aayush",
    "age" : 19,
    "marks" : 56.55,
    "is_adult" : True,
    "subject" : ("dist", "set")
}

print(inf)  #print information
print(type(inf))
 

print(inf["key"])   #we can print line by line
print(inf["name"])
print(inf["age"])
print(inf["marks"])
print(inf["is_adult"])
print(inf["subject"])

inf["key"] ="Aaruhi"
inf["add"] = "pinky"    #we can added   
print(inf)


null_dist = {                #we can also create null distionary
    
}


print(null_dist)



# Nested Dictionary 


student = {
    "name" : "aayushsingh",
    "sub" : {
        "math" : 56,
        "phy" :34,
        "C++" : 65,
    }
}
print(student)   # we print all of in student

print(student["sub"]) #we print only sub
print(student["sub"] ["phy"]) # we print sub k andar ka phy shirf




#Dictionary  Method


student = {
    "name" : "aayushsingh",
    "sub" : {
        "math" : 56,
        "phy" :34,
        "C++" : 65,
    }
}

#return all keys
print(student.keys())   # we creatr dict_keys list

print(list(student.keys()))  #we create list

print(len(student))   #we create all  length = lenght is 2

#return all values
print(student.values())      
print(list(student.values()))
print(len(student)) 

#return all (key, val) pair as tuples

print(student.items())      
print(list(student.items()))
print(len(student)) 


pairs = list(student.items())    #only wo get 1st tupple
print(pairs[0])

#return the key according to value
print(student.get("sub"))      
print(list(student.get("sub")))
print(len(student)) 

#insert the specified items to the  dist
student.update({"city" : "sitamarhi"})   
print(student)   #we can added and (key and value)



# #we also added like this 

# new_dist={"city" : "sitamarhi"}
# student.update(new_dist)


#print(list(student.update()))
print(len(student)) 





#Set in python
 # egnore dublicate value

collection={2, 3, 4, 5, 6, 7, "aayush", "Aaruhi"}    # egnore dublicate value
print(collection)
print(type(collection))
print(len(collection))








#empty_set; syntax
empty_set= set()
print(empty_set)
print(type(empty_set))



#set Methods

collection= set()
collection.add (1)     #add set
collection.add (2)
collection.add (2)
collection.add (3)
print(collection)

collection.remove(3)     #remove set
print(collection)


collection.clear() #remove all set
print(len(collection))
print(collection)


collection={"hello", "aayush", "hey baby", "world"}    # create any random pop
print(collection.pop())
print(collection.pop())
print(collection.pop())




set1 ={1, 2, 3, 4}      #create set 
set2 ={3, 4, 5, 6} 

print(set1.union(set2))           #create union set
print(set1)
print(set2)


print(set1.intersection(set2))  #create intersection set






#lets PRACTICE


dist={
    "table" :["a piece of furniture",  "list of facts & figures"],
    "cat" : "a small animal"
}

print (dist)


#2nd question 
classes={
    
    "python", "js", "c", "c++", "java"
    "python", "js", "c", "c++"
}
print(classes)
print(len(classes))



#3rd question

#we make set and add marks on that subject


mark ={}

X= int(input("enter your marks:"))
mark.update({"phy" : X})

X= int(input("enter your marks:"))
mark.update({"math" : X})

X= int(input("enter your marks:"))
mark.update({"chem" : X})

print (mark)





# 4th question


values={9, 9.34}
value={9, "9.0"}   # when we create same in .o otherwise any in point then we create one in string
valu={9, 8, 8.0}
print(values)
print(value)
print(valu)





#5th questuins

values={
    ("float", 3.4),
    ("int", 54)
    
}
print(values)








