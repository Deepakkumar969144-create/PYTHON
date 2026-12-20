
# error Handling 
            # Exam - 1
a = input("enter the number : ")        # input lena user se 
print(f"multiplication table {a} is : ")
try:
    for i in range ( 1, 11):
        print(f"{int (a)} * {i} = {int (a) * i}")   # table of input

except Exception as e:
    print(e)        #  e Ya invalid input 
print("some imp lines of code ")
print("end of program ")

            # Exam = 2
try:
    num = int(input("enter as integer : "))
    a = [6 ,3]          # list hai 
    print(a[num])
except ValueError:      # aagar integer ke bajay "hello " jaise input diya to int() number nahi bana paayega aur yeh block chalega 
    print("number entered is not an integral ")
except IndexError:          # agar input 2 jaisa index diya jo list meain nahi hai to yeh block chalega 
    print("Index Error ")


