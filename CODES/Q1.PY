# Question:
# Write a program which will find all such numbers which are divisible by 7 but are not a multiple of 5, between 2000 and 3200 (both included).
# The numbers obtained should be printed in a comma-separated sequence on a single line.
#Last number should not have comma.

#METHOD - 1
# x = range(2000,3201)
# for num in x:
#     if num%7==0 and num%5 !=0 :
#         if num!=3199:
#             print(num,end=",")
#         else :
#             print(num)

#METHOD -2
# x = range(2000,3201)
# list = []
# for num in x:
#     if num%7==0 and num%5 !=0 :
#         list.append(num)
# for num in list:
#     if num==list[-1]:
#         print(num)
#     else:
#         print(num,end=" , ")

# #METHOD - 3
# firstnum = True
# for num in range(2000,3201):
#     if num%7==0 and num%5 !=0 :
#         if firstnum:
#             print(num,end="")
#             firstnum = False
#         else:
#             print(",",end=str(num))   


            











































