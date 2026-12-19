# set is the collection of  welldifine objects .
# set repatited value nahi leta 
# similar to list or laghbhag bahi sabi sabhi method hote hai sets me 
# set me unordered collection hota hai 
# ste is not change position of element 

        # exam - 1 
info = { "corla " , 19 , False , 3.4 , 23}
print (info)

harry = set()       # empty set banana 
print ( harry)

        # set method 
s1 = { 1 , 2, 3, 5, 6 }
s2 = { 3, 5, 6 }
print(s1.union (s2))  # union method

s1.update(s2)   #update set 
print(s1, s2)

        # exaple - 2  Union 
cities1 = { "tokyo " , "berlin " , " delhi " , " mumbai"}
cities2 = { "tokyo " , "seoul" , "kabul"}
cites3 =  cities1.union(cities2)
print(cites3)

        # intersection
cities4 = cities1.intersection(cities2)
print(cities4)

        # update 
cities1.intersection_update(cities2)
print(cities1)

        # symmetric difference 
cities5 = { "tokyo" , "mardrid", "delhi",}
cities6 = { "tokyo", "seoul","kabul"}
cities7 = cities5.symmetric_difference(cities6)
print(cities7)

                # difference 
cities8 = { "tokyo", "mardrid","berlin","delhi"}
cities9 ={ "seoul","kabul","delhi"}
cities10 = cities8.difference(cities9)
print(cities10)

print(cities8.isdisjoint(cities9))      # disjoint set 

print(cities8.issuperset(cities9))      # superset set 
print(cities10.issuperset(cities8)) 

cities8.add("helsinki")                 # add string 
print(cities8)
cities8.update(cities9)
print(cities8)

cities8.remove("tokyo")          # remove from set member 
print(cities8)

cities11 = { "tokyo " , "madrid", "berlin", " delhi"}
item  = cities11.pop()          # pop method 
print(cities11)
print(item)

cities12 = { "sfsfs", " afasdf", 34, " eee"}
del cities12           # delete set 
# print(cities12)  # error aayega kiyo ye delete ho gaya hai set 

cities11.clear()                # set me se sare member clear
print(cities11)

                # exam - 2
info = { "carla" , 19 , False , 5.9}
if "carla" in info:
        print("carla is present ")
else :
        print("carla is absent !")


