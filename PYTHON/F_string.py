# use for string formating 
# f- string replace in variable with value


         # Example 1
letter = "hey my name {} and i am from {}"
country = "India "
name = "D.K."
print (letter .format (name , country))

        # Example 2
letter = "hey my name {} and I am from {}"
country = "India "
name = "D. K. "
print(f" hey my name is {name } and I am from {country}")   # variable dal sakte hai 

        # Example 3
price = 49.0999
txt = f"for only {price : 2f} dollars!"
print (txt)
