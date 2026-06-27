# a=[6,9,10,12,25]
# b=[i*i for i in a]

# print(b)

# a=[1,2,3,4,5]
# b=[i if i%2==0 else i*10 for i in a]

# print(b)


#1 LIST IS A MUTABLE DATA TYPE
#2 STORES THE VALUES IN THE ORDERED FORMAT
#3. STORES THE HETERGENOUS TYPE OF DATA
#4. It can store the duplicate data

a = list()

b=[]
print(type(a))
print(type(b))

a=[1,2,3,4,5,"sumit",'suman',8.7,True]
print(a)

# # traversing a list
# for i in a:
#     print(i)

# # sliciing in a list
# print(a[::-1])
# print(a[::2])
# print(a[8:2:-2])
# print(a[1:7:2])

# list methods
# Adding the element in the list
#1. apppend(), 2. extend()

a.append(9)
print("After using append")
print(a)
# a.append(1,2,34)
a.append([1,2,3,4])
print("Again after using append")
print(a)

a.extend([4,56,7])
# a.extend(2,4,5) It will create an error
print("After using extend")
print(a)

# creating the list by taking the input from the user
# n=int(input("Enter the size of the list:"))
# l=[]
# for i in range(n):
#     a=input("Enter the element you want to add ")
#     l.append(a)

# print(l)

# adding the element in the list on a specified index
a.insert(8,'False')
print(a)

# updating the element in the list
a[9]='False'
print(a)


# deleting the elements from the list
a.pop()
print("After using the pop ")
print(a)

a.pop(4)
print("again after uysing pop")
print(a)

del a[2],a[5],a[8]
print("After using the del")
print(a)

a.remove('sumit')

print("After using the remove funciton")
print(a)

# a.pop(15)
# a.remove('palwinder')


d=[1,5,6,2,3]

d.sort()
d.reverse()
print(d)

e=d.copy()
print(e)