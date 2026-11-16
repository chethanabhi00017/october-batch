# # s={1,2,3}
# # s.discard(9)
# # print(s)#discard 

# # s={1,2,3}
# # s.remove(9)
# # print(s)#remove

# # s={1,2}
# # s.add(3)
# # s.add(2)
# # s.update([4,5,5])
# # print(s)#add update

# A={1,2}
# B={1,2,3,4}
# print(A.issubset(B))
# print(B.issubset(A))
# print(A.issuperset(B))
# print(B.issuperset(A))
# print(A.isdisjoint({7,8}))
# print(B.isdisjoint({4,9}))

# from geopy.geocoders import nominatim
# geolocator=nominatim(user_agent="geoapi")
# location=geolocator.reverse("12.57,77.39")
# print("appropriate location : ",location.address)

A=(2,3)
B=(3,6)
dot_product=A[0]*B[0]+A[1]*B[1]
print("dot product: ",dot_product)