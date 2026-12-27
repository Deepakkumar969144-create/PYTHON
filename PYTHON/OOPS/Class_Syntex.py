
    # Syntex class 
class details: 
    name = "rohan "
    age = 20

obj1 = details()
print(obj1.name)
print(obj1.age)

#Exam - 2 
class details:
    name = "rohit"
    age = 39

obj2 = details()
print(obj2.name)

    # self - self wo object hai jiske liye call kiya ja raha hai (mtlab khudd ka object bhi pass hota hai )
class person:
    name = "harry"
    occupation = "software developer "
    networth = 1000
    def info (self):
        print(f"{self.name} is a { self.occupation}")

a = person()
b = person()
a.name= "shubham"
b.occupation = "accounted"
# aagar name ya occu. jese cheeje update karni hai to yahi sheedhe kar sakte hai 
b.name = "nikita "
b.occupation = "user interface "
print(a.name , a.occupation)
print(b.name , b.occupation )
#  a.person    # error aayega kiyo python me class ko darect call nhi kar sakte 
a.info()
b.info()
