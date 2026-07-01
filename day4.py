# # #function- in function we need 3 things firstly we need to define then make their body and then call it
# # def std_name():
# #     print("armaan")
# # std_name()

# # #there are three ways to print Name
# # #1 simple print
# # #2 loop print
# # #3 function print

# # #functions with perameter
# # def student_name(a,b):
# #     c=a+b
# #     print(c)
# # student_name(5,6)

# # def student_name(name):
# #     print(name)
# # student_name("armaannn")
# # student_name("navjot")
# # student_name("satnam")
# # student_name("pankaj")

# # def std_name(q,l):
# #     area= q*l
# #     redturn area
# # a=std_name(9,7)
# # print(a)

# #
# # a= int(input("enter first value"))
# # b= int(input("enter second value"))
# # def std_name(a,b):
# #     c=a+b
# #     c=a-b
# #     print(c)
# # std_name(a,b)

# #lamda functions

# # ab=lambda x : x+x
# # print(ab(5))

# #file handling {txt, csv, json}
# # file=open("data.txt" ,"r")
# # s=file.read()
# # print(s)
# # file.close()

file=open("data.txt" ,"w")
s=file.write("chor jeha")
print(s)
file.close()

import os
os.remove("data.txt")

