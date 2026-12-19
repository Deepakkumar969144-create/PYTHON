
# function ke underr yek or function ko call karna .

        # Example : 1

def factorial(n):
    if(n== 0 or n == 1 ):
        return 1
    else : 
        return n* factorial(n-1)
    
print(factorial(8))


        # Example : 2

def fibonacci(n):
    if( n==0 or n==1 ):
        return 1;
    else:
        return fibonacci(n-1)+ fibonacci(n-2)
print(fibonacci(6))


        # Example : 3

# f(0) = 0
#   f(1) = 1
#   f(2) = f(1) + f(0) = 1 + 0 = 1
#  f(3) = f(2) + f(1) = 1 + 1 = 2
# f(n) = f(n-1) + f(n-2)
