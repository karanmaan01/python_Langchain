#EASY
#1 
# Len=int(input("Enter the length :"))
# Brdth=int(input("Enter the Breadth :"))

# Area=Len*Brdth
# print(Area)

#2
# A=int(input("Enter a integer:"))

# if A%5==0:
#     print(A,"is mod of 5")
# else:
#     print(A,"is not mod of 5")    
    
#3
# Age=int(input("Enter your age:"))

# if Age>=18:
#     print("You are Eligible for Driving")

# else:
#     print("You are Not Eligible for Driving")

#4

# for i in range(7):
#     print("python")

#5

# x=int(input("Enter the value of X:"))
# y=int(input("Enter the value of Y:"))
# x=x+y
# y=x-y
# x=x-y
# print("The value is changed without use of 3rd variable:",x,y)


#MEDIUM
#1 calculator
# A=int(input("Enter the value of A:"))
# B=int(input("Enter the value of B:"))

# opr=str(input("Enter your operator (+,-,*,/): "))

# if opr=='+':
#     sum=A+B
#     print("Sum is :",sum)

# elif opr=='-':
#     sub=A-B
#     print("Sub is :",sub)

# elif opr=='*':
#     Mul=A*B
#     print("Multiply is :",Mul)

# elif opr=='/':
#     if B!=0:
#      div=A/B
#      print("Division is :",div)
#     else:
#         print("Error")

# else:
#     print("Invalid operator")        

#2 Leap year

# year=int(input("Enter year :"))

# if year%4==0 and year%100 !=0 or year%400==0:
#     print(year,"is a leap year")
# else:
#     print(year,"is not a leap year")    
     
#FizzBuzz

# for i in range (1,21):

#     if i%3==0 and i%5==0:
#         print(" FizzBuzz", end=" ")

#     elif i%3==0:
#         print(" Fizz", end=" ")


#     elif i%5==0:
#         print(" Buzz", end=" ")

#     else:
#         print(i, end=" ")    