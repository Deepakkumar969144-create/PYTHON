
x = int(input("Enter your number: "))

match x:
    case 0:
        print("x is zero")

    case 1:
        print("x is one")

    case 2:
        print("x is two")

    case 3 if x % 3 == 0:
        print("x is divisible by 3")

if x % 2 == 0:
    print("x is even")
else:
    print("x is odd")
