# a={1,2,3}
# b={3,2,6,7}
# c={8,9,2}
# print((a-b-c)|(b-a-c)|(c-a-b))#difference union#how many users in single channel


# a={1,2,3}
# b={3,2,6,7}
# c={8,9,2}
# print((a&b)|(b&c)|(c&a))#intersection union#how many users in 2 or more

# a={1,2,3}
# b={3,2,6,7}
# c={8,9,2}
# print(a&b&c)#intersection#who subscribed all the channels

# a={1,2,3}
# b={3,2,6,7}
# c={8,9,2}
# print(a|b|c)#union#how many users present in ovberall 3

# a={1,2,3}
# b={3,2,6,7}
# c={8,9,2}
# print(a-(b|c))#who subscribed only 'a' channel

# a={1,2,3}
# a|={3,4}
# a&={2,3,4,9}
# a-={4}
# print(a)

# squares=[]
# for  x in range(5):
#     squares.append(x**2)
# print(squares)#takes 5sec time

# squares=[x**2 for x in range(5)]
# print(squares)#takes 1sec time#list comprehensive

# squares=tuple(x**2 for x in range(5))
# print(squares)#tuple comprehensive

# squares={x**2 for x in range(5)}
# print(squares)#set

# squares={x:x**2 for x in range(5)}
# print(squares)#dictionary

# squares=[x**2 for x in range(10) if x%2==0]
# print(squares)#list example

# squares=tuple(x**2 for x in range(10) if x%2==0)
# print(squares)#tuple example

# squares={x**2 for x in range(10) if x%2==0}
# print(squares)#set

# squares={x:x**2 for x in range(10) if x%2==0}
# print(squares)#dictionary



