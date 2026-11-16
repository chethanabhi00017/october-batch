# arr=[10,20,30,40,50]
# position=2
# new_num=25
# arr.append(0)
# for i in range(len(arr)-1,position,-1):
#     arr[i]=arr[i-1]
# arr[position]=new_num
# print(arr)#insertion dsa

# arr=[10,20,30,35,40,50]
# position=3
# for i in range(position,len(arr)-1):
#     arr[i]=arr[i+1]
# arr.pop()
# print(arr)#deletion dsa

# arr = [5, 3, 8, 1, 2]

# n = len(arr)

# for i in range(n - 1):

#     for j in range(n - i - 1):

#         if arr[j] > arr[j + 1]:

#             arr[j], arr[j + 1] = arr[j + 1], arr[j]

# print("Sorted array:", arr)# bubble sorting

# guests=["ravi","sita","ravi","amit","sita"]
# empty_list=[]
# for x in guests:
#     if x in empty_list:
#         pass
#     else:
#         empty_list.append(x)
# print(empty_list)#pg5

# guests=["ravi","sita","ravi","amit","sita"]
# print(len(guests))
# print(len(set(guests)))#pgm6
