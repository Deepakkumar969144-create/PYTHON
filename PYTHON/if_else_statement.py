a = int(input( " enter your age : "))
print("your age is : " , a )
if(a > 18 ):
    print("your age is eligibil ")
else:
    print("your age is not eligibil ")


# example - 1 --

num = 18 

if num < 0: 
    print("number is negative")
elif num == 0:
    print("number is zero")
elif num > 0 and num <= 10:
    print("number is b/w 1 - 10")
elif num > 10 and num <= 20:
    print("number is b/w 11 - 20")
else: 
    print("number is greater than 20")
