# tuple ko change nahi kar sakte 
# similar to kist in tuples

        # exam - 1 
tup = ( 1, 2 , 3 )      # tuple me coma (, ) lagan jaruri hai taki python samjh sake ki ye tuple hai
print(tup)
tup = ( 1 , 2 )
print(tup)

        #exam - 2
tup = ( 1 , 2 , 3, "geeeks", [1, 2, 3,3 ])
print (tup ) 
print (tup[0])
print (tup[2])
print(tup[4])
if 3 in tup:
    print("yes 3 is present in this ")

        #exam- 3
tup = ( 1, 2, 3, 4, )
tup2 = tup[ 1:4]    # yek new tuplen return hoga (tuple change nhi hoga )
print (tup2)
