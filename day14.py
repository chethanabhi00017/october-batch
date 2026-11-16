# import time
# lst=[1,2,23,55]
# start=time.time()
# print(23 in lst)
# end=time.time()
# print(end-start)
#pgm1 lst time

# import time
# tup=(1,2,23,55)
# start=time.time()
# print(23 in tup)
# end=time.time()
# print(end-start)
#pgm2 tuple time

# import sys
# lst=[1,2,23,55]
# p=sys.getsizeof(lst)
# print(p)#pgm3 size lst

# import sys
# tup=(1,2,23,55)
# p=sys.getsizeof(tup)
# print(p)#pgm4 size tuple


grid=((1,2,3),(4,5,6))
total=0
for row in grid:
    for num in row:
        total+=num
print(total)
