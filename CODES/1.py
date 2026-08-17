# x=5
# print(type(x))


# x=int(5)
# def atlas():         The () means:"Run the instructions stored in atlas."
#  x=str(5)
#  print(type(x))   
# print(type(x))
# atlas()


# y="t"
# def check(): 
#     global y
#     y = 5+3
#     print(y)
# check()

# print(y)



# list = ["a","b","c"]
# list.remove("a")
# print(list)
# list.append("a")
# print(list)



# x = [1,2,3,4,5]
# y = (1,2,3,4,5)
# x[0]=0
# # y[0]=0
# print(x)
# print(y)

# list = [1,2,3,4,5]
# tuple = (1,2,3,4,5,"hidkd")
# print(type(tuple))
# print(type(list)) 

# DICTIONARY = {"NAME" : "GJV", "AGE" : 17,"GENDER" : "MALE",}
# DICTIONARY['NAME']="GVD"  #MODYFYING VALUE
# DICTIONARY['CITY']="HYD"  #ADDING VALUE
# DICTIONARY.pop("AGE")     #REMOVING VALUE

# LIST = [1,2,3]
# LIST.pop(1)    #INDEX 1 ELEMENT WILL BE GONE
# print(LIST)

# numbers = {1,2,2,3,3,3,4,4,4,4,5,5,5,5,5}
# print(numbers)

# list = frozenset([1,2,2,3,3])         NOTATION : ([       ])
# print(list)
# list.pop(0)   #frozen set it is not possible
# print(list)


# numbers = range(10)
# print(numbers)
# print((numbers))


# numbers=range(1,100,11)    #11 is the step list starts from 1 and move by 11 every time
# print(list(numbers))


# complex_number = 1+2j
# print(int(complex_number.real))
# print(int(complex_number.imag))

# TEXT = "HELLO"
# INPUT = TEXT.encode("UTF-8")
# print(INPUT)
# print(type(INPUT))

# import random
# print(random.randrange(1,100))

# a = "ABCD"
# print(a[0])

# for x in "123456789":
#     print(x)
# print("DONE")
# INTENDATION CODE IS INCUDED IN FOR LOOP


# txt = "The best things in life are "
# if "free" in txt:
#   print("Yes, 'free' is present.")
# else:
#   print("NO, 'free' is  not present.")

# TEXT = "ABCDEFGHI"
# print("A" not in TEXT)

# age = "36"
# if age is not str :
#  age = str(age)
#  txt = "My name is John, I am " + age
#  print(txt)
#  print("age is int")
# else :
#  txt = "My name is John, I am " + age
#  print(txt)
#  print("age is str")


# NAME = "GJV"
# AGE = 17
# print("MY NAME IS {},I AM {} YEARS OLD.".format(NAME,AGE))
# print(f"MY NAME IS {NAME},I AM {AGE} YEARS OLD.")

# print(len(''))

# x=5
# x=+3j
# print(x)

# print(x:=3)

# name = input().strip()
# print("Hello, " + str(name) + "!")
# print("Welcome to programming!")

# #CODE V1
# celsius = input().strip()
# celsius = int(celsius)
# fahrenheit = celsius * 9/5 + 32
# print(f"{celsius} Celsius = {fahrenheit} Fahrenheit")

# #CODE V2
# celsius = int(input().strip())
# fahrenheit = celsius * 9/5 + 32
# print(f"{celsius} Celsius = {fahrenheit} Fahrenheit")

# #CODE V3
# celsius = int(input().strip())
# print(f"{celsius} Celsius = {celsius * 9/5 + 32} Fahrenheit")

# #CODE V4
# print(f"{(c := int(input().strip()))} Celsius = {c * 9/5 + 32} Fahrenheit")


# a = str(input().strip())
# b = str(input().strip()) 
# A = a[0].upper()
# B = b[0].upper()
# ab = str(a)+str(b)
# ab = ab.lower()
# AB = str(A)+str(B)
# AB = AB.upper()
# print("Username : {}".format(ab))
# print("Initials : {}".format(AB))    

# print(list(range(6)))

#Based on a list of fruits, you want a new , containing only the fruits with the letter "a" in the name.
# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = []
# for x in fruits:
#    if "a" in x[0] :
#       newlist.append(x)
# print(newlist)

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newfruits = [x for x in fruits if "a" in x ]
# print(newfruits)

# generator = (x for x in range(3))
# for x in generator:
#     print(x)

# name = "GJV"
# for x in name:
#     print(x)


# fruits = ["banana", "kiwi", "apple", "mango"]
# print(sorted(fruits))

# #OUTPUT IS SORTED FRUITS
# fruits.sort()
# print(fruits)

# # OUTPUT IS NONE - BECAUSE SORT DOES NOT RETURNANYTHING IT JUST MAKES CHANGES TO THE LIST
# print(fruits.sort())

# thislist = [100, 50, 65, 82, 23]
# def myfunc():
#     for x in thislist :
#        return abs(x-50)
# print(sorted(thislist,key=myfunc()))

# thislist = ["banana", "Orange", "Kiwi", "cherry"]
# print(sorted(thislist,key = str.lower))
# print(thislist)


  















