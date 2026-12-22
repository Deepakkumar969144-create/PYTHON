# python me file ko open and append , writing , reading kar sakte hai 
# 'a' = append 
# 'rb' = binary bites 
# 'w' =  writing 
# 'r' = reading 

# Exma = 1 
f = open('my file.txt', 'r')        # file ka name but file honi chahiye folder me but abhi es name ki file nhi hai to error aayega
print(text) 
f.close()

# #Exam = 2
# new file code se banana 
f = open("mufile2.txt", 'w')

# ex - 3
# append me file kholna and add content karna 
f = open('myfile.txt', 'a')
f.write('hello , world')
f.close()


# Exma - 4 
# file close automatic ho 
with open('myfile.txt', 'a') as f:
    f.write("hey I am inside with ")


# Exam = 5
# code ko line by line read karna 
f = open('myfile.txt ', 'r')
while True:
    line = f.readline()
    if not line :
        break
    print(line)

    # Exam = 6 
    # myfile .txct -   56 45 67
                        # 12 34 63 
                        # 13 64 23 
i = 0 
while True:
    i = i+1 
    line = f.readline()
    if not line:
        break
    m1 = int (line.split (", ")[0])
    m2 = int(line.split(',')[1])
    m3 = int (line.split(",")[2])
    print(f"marks of student{i}in math is :{m1*2}")
    print(f"marls of studnet {i} in english is :{m2*2}")
    print(f"marks of student {i} in sst is : {m3 *2 }")
    print(line)


    # Exam = 7 
    # kisi file ke aandar yek part ko change karna 
    with open("file.txt",'r') as f:
        print(type(f))
        # move to the 10th bites in the file 
        f.seek(10 )
        # read the next 5 bites 
        data = f.read(5)
        print(data )
        