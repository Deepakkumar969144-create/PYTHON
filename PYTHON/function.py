def calculateGmain( a , b ) :
    mean = (a*b)/(a+b)
    print(mean)
a = 9 
b= 8
calculateGmain(a , b)  # call karna function ko 
if(a>b):
    print("a is number greater than b")
else:
    print("b is number greaten than ")

calculateGmain(a,b)

# Ex- 2 

c = 3 
d = 67
if(c<d):
    print ( "secend number is greater ")
else:
    print( "first number is greater than ")
calculateGmain(c, d)

# ex - 3
# function arguments are passed by value in python
def average(a = 8 , b= 1):
    print("average of two numbers is " , (a+b)/2)
average(a,b)
# and 
average(4 , 5 )

# four type of arguments in python 
# 1. default arguments
# 2. keyword arguments
# 3. variable length arguments
# 4 . required arguments 
    # ex - 1 default arguments
def name(fname, lname="sharma", mname="kumar"):
    print("hello", fname, mname, lname)

name("fname")

#exam - 2 keyword arguments
def average(a = 9, b = 3):
    print("the average is ", (a+b)/2)
average(b = 9 , a= 32)

#exam= 3
def name(fname, mname, lname):
    print("hello", fname, mname, lname)

name(fname="Deepak", mname="Kumar", lname="Patel")

#examp - 4  required arguments
def average (a, b= 3 ):
    print("the average is " , ( a+b)/2)
average(a= 32)

# example - 5 
def average ( a, b , c = 1 ):
    print( "the average is " , ( a+ b + c )/2)
average( 3 , 5 )

# ex - 6 variable length arguments
def average (*numbers):
    sum = 0 
    for i in numbers : 
        sum = sum + i
        print("the average is " , sum / len(numbers))
average( 5, 10 )
# example - 7
def name(**name):
    print("hello", name["fname"], name["mname"], name["lname"])
name(mname = "buchanan" , lname = "kumar" , fname = "patel")
