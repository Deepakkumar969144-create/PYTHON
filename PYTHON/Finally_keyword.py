# dinally ka mtlab hai clianup code ko aakhir me chalana jaise file close karna ya resource release karna 

            # Exam - 1 
def func1():
    try:
        l = [1 , 2, 5, 6, 7 ]
        i = int(input("enter the index : "))
        print(l[i])
        return 1
    # aagar ye nhi chala to excep chalega 
    except:
        print("some error occurred ")
        return 0
    finally:        # finally keyword hamesa chalega 
        print(" I am always executed")
        # print(" i am always executed")

x = func1() # func1 function se jo bhi return milega bah x me store hoga 
print(x)
