
# Is - is keyword se hm koi value None hai to hm likh sakte hai 
# if a is None  # aagar None hoga to true return karega 
# == - operator bhi akfi same hota hai but 'is' compare karta hai , exact location ko or "==" compare karta hai value ko 
# or hai enka ans true or false me milta hai 67
# Exam  = 1
a = 3 
b = "5"
print(a is b)

# exact location of object i memory 
print(a == b )      # value 

# Exa = 2 
a = [ 2, 4 ,5 ,6]       # list 
b = [ 3 , 4, 6,8]
print(a is b )
print( a == b )
    # changable hoti hai list 


# exam = 3
a = 3 
b = 3
    # yah memory me yek hi memory location par save hoga esliye dono true aa rahe hai kiyo variable changable nhi hote to same location hoti hai 
print( a is b )
print( a == b )

