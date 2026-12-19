
# dictionarie is the combination of key value of pairs 
# dictionari ordered hoti hai 

dic = { 
    "harry": "human being " , "spoon": "object" 
}
print(dic["harry"])
print(dic["spoon"])

        # Examp - 2 
info = {
    'name': 'karan' , "age": 19 , 'elegibile': True
}
print(info)
print(info.keys())        # key value pair 
for key in info.keys():
    print(info[key])
for key in info.keys():
    print(f" the value corresponding to the key {key} is {info[key]}")


        # dictionary method 
ep1 = {
    122 : 45, 123 : 89 , 567: 69 , 670 : 69
}
ep2 = {
    227 : 67 , 566 : 90 
}
ep1.update(ep2)         # update 
print(ep1)

ep1.clear()         # clear ho jayegi dictionary 
print(ep1)

ep1 = {
    122 : 45, 123 : 89 , 567: 69 , 670 : 69
}

empty = {
        # empty dictionary 
}
print(empty)

ep1.pop(123)        # 1 value ko delet kar sakte h
print(ep1)

ep1.popitem()       # dictionary me se last ki value delet ho jayegi 
print(ep1)

del ep1[122]        # delete value dictionary 
print(ep1)

