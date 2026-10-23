def average(*numbers):
    sum = 0 
    for i in numbers:
        sum = sum + i
    return sum/len(numbers)
c = average(3, 5, 6, 7, 8)
print(c)