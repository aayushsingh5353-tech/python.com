#loops in python  
count = 1
while count <=5 :
    print("hello")
    count += 1 
    
    
    
print(count)


i=1
while i<= 5:
    print("aayush")
    i+=1

i=5
while i >=1 :
    print(i)
    i-=1
    
    
print("loop ended")


#print num from 1 to 100

i =1
while i<=100:
    print(i)
    i+=1


#print num from 100 to 1


i =100
while i>=1:
    print(i)
    i-=1



#print the multiplication table of a num n



i=1
while i<=10:
    print(3*i)
    i+=1




n= int(input("enter your num:"))      #enter num and show output table automaticly
i =1
while i<=10:
    print(n*i)
    i+=1




#print the element of the following list using a loop


nums =[1, 2, 9, 16, 25, 36, 49, 64, 81, 100]
hey =["tu", "tuu", "re", "re"]

idx=0
while idx <len(hey):
    print(hey[idx])
    idx+=1


idx =0
while idx < len(nums):
    print (nums[idx])
    idx +=1




nums =[1, 2, 9, 16, 25, 36, 49, 64, 81, 100]

x= 36              #when we found then also searching to last point
i=0
while i < len(nums):
    if(nums[i] ==x):
        print("Found at idx", i)
    else:
        print("finding....")
    i+=1




x= 36                     #when we found then stop searching
i=0
while i < len(nums):
    if(nums[i] ==x):
        print("Found at idx", i)
        break
    else:
        print("finding....")
    i+=1




i = 0
while i <= 5:
    if(i==4):     #skip
        i  += 1
        continue  #skip
    print(i)
    i +=1




i = 1          #print odd num
while i <= 10:
    if(i%2 == 0):     #skip
        i  += 1
        continue  #skip
    print(i)
    i +=1




i = 1          #print even num
while i <= 10:
    if(i%2 != 0):     #skip
        i  += 1
        continue  #skip
    print(i)
    i +=1




veg =["apple", "green", "ow", "omg"]

for val in veg:
    print(val)




tup=[2, 3, 4, 5, 6,]
for val in tup:
    print(val)





str ="aayushsingh"

for char in str:
    print(char)




str ="aayushsingh"

for char in str:
    print(char)
else:
    print("END")





str ="aayushsingh"

for char in str:
    if(char=="i"):
        print("i is found")
        break
    print(char)
else:
    print("END")



#print the element of the following list using a loop:



nums =[1, 2, 9, 16, 25, 36, 49, 64, 81, 100]


for el in nums:
    print(el)



#search for a num X in this tuple using loops:


nums =[1, 2, 9, 16, 25, 36, 49, 64, 81, 100]

X =49

idx =0
for el in nums:
    if (el==X):
        print("num found", idx)      #found 49 in 6 no
        break
    idx += 1



#range  



seq=range(10)        #range (stop)
print(seq[0])
print(seq[1])
print(seq[2])
print(seq[3])
print(seq[4])



for i in seq:      #range (start, stop))
    print(i)





for i in range(2, 20):             #range (start, stop))
    print(i)



for i in range(2, 20, 2):             #range (start, stop, step)
    print(i)




for i in range(2, 101, 2):      #print even num
    print(i)





for i in range(1, 101, 2):      #print odd num
    print(i)




#print num from 1 to 100
for i in range(101):
    print(i)
    
    
    
    
#print num from 100 to 1
 
 
for i in range (100, 1, -1):
    print(i)






#print the multiplication table of a num n.

n= int(input("enter num:"))
for i in range(1, 10):
    print(n*i)





#pass Statement

for i in range(5):
    pass

if i>5:
    pass

print("some useful work")





#WAP to find sum of n num (using while)

n=7
sum =0                        # calculaate 7 addition
for i in range (1, n+1):
    sum+=i
    
print("total sum", sum)





#WAP to find factorial of first num (using for)


n=7
sum =0   
i=1              # calculaate 7!
while i<=n:
    
    sum+=i
    i+=1
    
print("total sum", sum)







n=4
factorial =1 
i=1             #factorial
while i<=n:
    
    factorial*=i
    i+=1
    
print("factorial", factorial)



#in for loop
n=5
fact =1
for i in range(1, n+1):
    fact*=1
    
print("fact =", fact)
















































