# a=5
# b=10
# sum = a+b 
# print(sum)

# name =input ("Enter your name:")
# print("Welcome",name)

# side = float(input("Enter your side:"))

# print("total area is ",side*side)

# Average of 2 number
# a = float(input("Enter 1st number "))
# b = float(input("Enter 2nd number "))

# average = (a+b)/2
# print("Average number is ",average)

# str = 'abcd'
# print(str[3])
# # // sliceing
# print(str[0:4])  #slicing

#------------------------------------------------------------------------
# wap to enter  number by user  is odd or even
# number = int(input("Enter your number: "))

# if(number % 2 ==0):
#     print("it is a even number")

# else:
#     print("it is a odd number")

#----------------------------------------------------------------------------------
# # wap to find greatest number  digit
# a= int(input("Enter 1st number: "))
# b= int(input("Enter 2nd number: "))
# c= int(input("Enter 3rd number: "))

# if(a>=b and a>=c):
#     print('a is greater')
# elif(b>=c):
#     print("b is greater ")
# else:
#     print("C is greater")

#------------------------------------------------------------------------
# # list in python 
# student = ["Rahul",'10',"ranchi"]

# student[2]="delhi"

# print(student)
#---------------------------------------------
# wap to ask the user to enter name of their 3 movies and store them in a list

# movie = []
# a = str(input("Enter 1st movie      "))
# b = str(input("Enter 2nd movie      "))
# c = str(input("Enter 3rd movie      "))

# movie.append(a)
# movie.append(b)
# movie.append(c)

# print(movie)
#---------------------------------------------------------------
# wap to check if a list contains a palindrome of elements

# user = [1,2,1]

# user1 = list(reversed(user)).copy()
# if(user == user1):
#     print("it is a palindrom")
# else:
#     print("it is not palindrome")
#---------------------------------------------------------------------
# sum of digit 

# num = int(input("Enter the number "))
# sum = 0
# for i in range(1, num + 1):
#     sum += i
    
# print("total number is : ",sum)
# -------------------------------------------using while loop-------------------

# num = int(input("Enter the number "))
# sum = 0
# i = 1
# while i<=num:
#     sum += i
#     i +=1
    
# print("total number is : ",sum)
# --------------------------factorial-------------------------
# num = int(input("Enter the number "))
# fact = 1
# i = 1
# while i<=num:
#     fact *= i
#     i +=1
    
# print("Total factorial is : ",fact)
# -------------------------------------using loop----------------------
# num = int(input("Enter the number "))
# fact = 1
# for i in range(1,num+1):
#     fact*= i
# print("Total factorial is ", fact)

# ------------------------------function---------------------------
# def sum(a,b):
#     s = a+b
#     return s

# print(sum(5,2))
# ----------------------------------------------------------------------
# a = {'name':"Rahul","age":"24","age":"25"}
# a= [1,2,5,5,5,6,4,4,10]

# b = set(a)
# print(b)
# print(a[1:5]) # slice 

for i in range(0,10,2):
    print(i)