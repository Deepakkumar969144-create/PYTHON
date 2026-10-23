for i in range(12):
    if( i == 10):
        break
    print("5x" , i+1 , "=", 5*(i +1))
print("loop is broken because i is equal to 10 ")

#ex- 2 continue statement
for i in range(12):
    if( i == 10):
        continue
    print("5x" , i, "=",5*i)

#ex- 3  do while loop
# do while loop is not available in python but we can use while loop to achieve the same functionality
i = 0 
while True:
    print(i)
    i = i+1
    if( i%100 == 0):
        break