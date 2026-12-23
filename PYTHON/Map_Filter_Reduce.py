
# Higher order 

# Map = map yek shortcute hai squre and cube etc. jese function ko short me complete karne ka 
    # map ka use hm list and set etc. jese variables ke liye bhi karte hai 

l = [ 1, 2, 3, 4, 5, 6]

def cube(number):
    return number ** 3

newl = list(map(cube, l))

print(newl)
print()

# Exam = 2 
l = [ 2,3,4,5,6,6]
newl = []
for item in l:
    newl.append((cube(item)))

print(newl)
print()

# Exam = 3
l = [3,4,6,8,1]
newl = list(map(cube, l))       # list ki jagah , jisme convert karna ho wo likh sakte ho 
print(newl)
print()

    # Filter = filter ka mtlab hai filter karna 
l = [ 1, 3, 5, 7]
def filter_function (a):
    return a > 2 
newnewl = list (filter(filter_function , l ))       # convert list 
                # filter_fuction - ye function true , false hi return karega 
print(newnewl)
print()

# Exam - 1 
l = [1, 2, 4 , 6, 3]
even = filter(lambda x : x%2 == 0 , l )
print(list(l))
print()

# Exam = 2
l = [1,2,4,6,8,5]
nrel = list(map(lambda x : x*x*x , l ))
print(newl)
print()


    # Reduce = reduce me cheeje reduce hoti jati hai , diye huye fuction ke acurding 
        # or reduce hokar funtion ke hisab se ans milte hai 
    
from functools import reduce
number = [ 1, 3, 4,  6, 7, 9]
def mysum (x , y ):
    return x +y 
sum = reduce(mysum , number)
print(sum)


# Exam = 1 
from functools import reduce
numbers = [ 2, 3, 54,6 ,7]
sum = reduce(lambda x , y : x + y , numbers)
print(sum)


# 