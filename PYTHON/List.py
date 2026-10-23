list1 = [ 1, 3 , 2, 5,3 ]
list2 = [ "red", "green", "blue", "yellow", "black"]
list3 = [ 1, 3, 4, "red", "harry", True ]
print(list1)
print(list2)
print(list3)
print(list1[1:]) #indexing
print(list2[ : ]) # indexing 

print(list1[-3]) # negative indexing
print(list1[len(list1) - 3]) # positive indexing creating 

# item present in list (if else use )
if "harry" in list3:
    print("yes")
else:
    print("no")

#list comprehension ex - 1
names = ["milo", "search" , "bruna"]
nameswith_0 = [item for item in names if "0" in item ] 
print(nameswith_0)

# ex - 2
lst = [i*i for i in range(10)]
print(lst)
lst = [i*i for i in range(10) if i%2 == 0 ] # multiple condition laga sakte hai 
print(lst)

# method of list - 

l = [ 11, 1 , 2 ,3 ,4, 6]
print(l)

l.append(7) # 6 ko bad list me add hoga 

l.sort() # list sort hogi encreaging order
print(l)

l.sort(reverse= True) # reverse order sort 
print(l)

l.reverse() # list ko reverse kar dega 

l.index(1) # index 1 ki value return dega 
print(l)

print(l.count(1)) # 1 kitni var aa raha hai count karega 
print(l)

m = l.copy() # copy hogi list fir use kar sakte hai 
m[0] = 0 # main list me change nahi hoga 
print(l)

l.insert(1, 899) # 1 index par this value insert hogi 
print(l)

m = [ 900, 1000, 1100]
l.extend(m) # m list me end me append ho jayega 
print(l)

m = [900 , 1000 , 1100 ] 
l = [ 11, 1, 2 , 4, 6 ]
k = l + m  # list l and list m dono yek sath marge ho jayegi 
print(k)



