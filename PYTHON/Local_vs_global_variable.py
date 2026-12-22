# Exam - 1
x = 4 
print (x )
def hello():
    x = 5 
    print(f"the local x is {x}: ")
    print("hello harry ")

print(f"the global x is {x} : ")
hello()


# Exam - 2
# function ke aandar se global variable change 
x = 10 
def my_function():
    global x 
    x = 4 
    y = 5 
    print("this is local variable !")
    print(y)
my_function()
print(f"this is global variable : {x}")
# print(y)      # error aayega kiyo ki global me y hai hi nhi to use pata nhi hai ki y kya hai 


# Exa - 3 
