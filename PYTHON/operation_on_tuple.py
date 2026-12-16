
countries = ("spain" , "freance" , "germany" , "india", "england")
temp = list (countries)

temp.append("germany")      # add item

temp.pop(3)     # remove item

temp[2]= "freance"      # change item 

countries = tuple(temp)     # convert list to tuple
print(countries)

countries2 = ("china" , "japan" , "korea" , "pakistan", "nepal")
southest = countries + countries2        # Two tuple ko add karne se new tuple return hoga (tuple change nhi hoga )
print(southest)

tuple1 = ( 0 , 1, 2, 3, 2, 3, 1, 3, 2, 3)
res = tuple1.count(3)           # count function return the number of times a specified value occurs in a tuple ( 3 kitne war aaya)
print('count of 3 in tuple1 is :', res)

res = tuple1.index(3)       # index function return the first index of the specified value (3 ka first index kya hai)    
print(res)
res= tuple1.index(3 , 4 , 8 )           #3 to 4 and 4 to 8 index ke beech me 3 ka first index kya hai
print(res)

res = len(tuple1)       # len function return the length of the tuple
print(res)
