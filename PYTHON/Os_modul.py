# os modul yek built in library (modul ) hai . esse operating system me cheeje automate kar sakte hai 
# 
#             # Exam - 1

import os
os.mkdir("data")        # syntex 

        # ya 

for i in range(0, 10):
    os.mkdir(f"data\day{i + 1}")

#     # check 

if not os.path.exists("data"):
    os.mkdir("data")

#         Exam - 2 

import os
for i in range ( 0 , 10):
    os.rename (f"data\Day{i+1 }" , f"data\Tutorial{i+1}")
        # 0 TO 100 FOLDER KE NAME rename ho jayege 


# Check if data folder exists

if not os.path.exists("data"):
    os.mkdir("data")

# Create 100 folders inside data

for i in range(0, 10):
    folder_path = os.path.join("data", f"day{i + 1}")
    
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)


        # Exam = 3 

folders = os.listdir("data")
print(folders)
for folder in folders:
    print(folder)
        # kitne folder hai file me check karne 


        # Exma == 4 

folder = os.listdir("data")
print(folders)
for folder in folders:
    print(folder)
    print(os.listdir(f"data/{folder}"))


            # Exam = 5
# directary ko dekhna konsi use ho rahi hai python kaha se file ko acces kar raha ahi 
folders = os.listdir("data")
print(os.getcwd())      # check 
os.chdir("/Users")      # rename 
print(os.getcwd())      # check 

        # folder ko delete karne ke liye syntex
        #  
import os

os.rmdir("data")

        # folder ke aandar ke folder ko delete karna 

import os

for i in range(1, 101):
    folder_path = os.path.join("data", f"day{i}")

if os.path.exists(folder_path):
        os.rmdir(folder_path)

        # folder ke aandar aagar sab kuchh delete karna ho to 

import shutil

shutil.rmtree("data")
# - shutil Python ka built-in module hai.
# - Iska पूरा नाम Shell Utilities है।
# - Isse hum folders copy, move aur delete kar sakte hain.
