
# constructor kisi class ka object bante hi aapne aap chalta hai or us object ki shuruaati value set karta hai 
# syntex 
    # def __init__(self):
            # initialization

# Exam - 1
class person:
    def __init__ (self, n , o):
        print("harry i am a person")
        self.name = n
        self.occ = o

    def info(self):
        print(f"{sefl.name} is a { self.occ}")

a = person("Harry", "developer")
b = person("divya" , "HR")
# c = person (1,2,3) # error aayega kiyo ki constructor me 3 3 argument pass ho sakte hai but hmne de diye 4 , yek object khud hi hota hai mtlab obj (c) khud hi - c , 1, 2, 3 = 4 argument 

print(a.name)

