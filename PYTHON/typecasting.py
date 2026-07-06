# explicite type casting - 
string = "4"
number = 5
string_number = int (string)
# throws an error if the string is not a valid inter
sum = number + string_number
print("the sum of both the number is : ",sum)

# Implicit typecasting - 
    # python automatically converts 
    # a to int 
a=7 
print(type(a))

# python automatically converts c to float as it is a float addition 
b=4
c = a+b
print(c)
print(type(c))
