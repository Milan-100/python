# def square(num):
#     return num**2
# print("With return")
# print(square(int(input("Enter the number: "))))

# def square1(num):
#     num**2
# print("Without return")
# print(square1(int(input("Enter the number: "))))

# def square2(num):
#     print(num**2)
# print("With print")
# square2(int(input("Enter the number: ")))
#find the length of keyword=5 in dict 1
dict1={2:22,3:33,4:44,1:{5:{6:66},7:{8:88,9:99}}}
print(len(dict1[1][5]))
#update the key 8 with new key by 81
dict1[1][7][81]=dict1[1][7][8]
del dict1[1][7][8]
print(dict1)
