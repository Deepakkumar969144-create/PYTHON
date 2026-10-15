
fruit = "mango , banana"
print(fruit)
len1 = len(fruit)
print(fruit[ 0:4])
print(fruit[1:4])
print(fruit[:5])
print(fruit[0:-2])
print(fruit[0:len(fruit)-3])
print(fruit[-3:-1])


#string methods ( change ) -  

a = "!!!harry !! harry "
print(a)

print(a.upper)
print(a.lower)

print(a.rstrip("!"))

print(a.replace("deepak", "johan "))

print(a.split(" "))

blogHeading = 'introduction to js '
print(blogHeading)
print(blogHeading.capitalize)

str1 = "welcome to the console!!!"
print(len(str1))
print(len(str1.center(50))) # aage se 50 space de dega 

print(a.count("harry")) # a string me harry kitni bar aa raha ahi 

str2 = "wellcome to the console"
print(str2.endswith("!!!")) # the endswith method checks it the string ends with a given value if yes then return true else return false

print(str2.endswith("to ", 4 ,10 )) # we can even also check for a value in b/w the string by providing start and end index positon 

print(str2.find("is")) # aagar yeh string str2 me nahi milti hai to -1 return karega 

print(str2.isprintable()) # aagar print hone bale charecter hai to true return karega 

print(str2.isspace()) # space check karega ki string me sirf space hai ya nahi agar hai to true return karega

print(str2.istitle()) # agar string me har word ka first letter capital hai to true return karega

print(str2.swapcase()) # agar string me capital letter hai to small letter me convert karega aur small letter ko capital letter me convert karega

print(str2.title()) # agar string me har word ka first letter small hai to capital letter me convert karega



