# Write a program to clear the clutter inside a folder on your computer. You should use os module to rename all the png images from 1.png all the way till n.png where n is the number of png files in that folder. Do the same for other file formats. For example:

# sfdsf.png --> 1.png
# vfsf.png --> 2.png
# this.png --> 3.png
# design.png --> 4.png
# name.png --> 5.png


import os

files = os.listdir("CWH_100_Days/day_75_cluttered folder")
i = 1
for file in files:
    if file.endswith(".png"):
        try:
            os.rename(f"CWH_100_Days/day_75_cluttered folder/{file}", f"CWH_100_Days/day_75_cluttered folder/{i}.png")
        except FileNotFoundError:
            print("File already renamed")

        i = i + 1
        
        print(file)
    


try:  
    os.rename("CWH_100_Days/day_75_cluttered folder/file.txt", "CWH_100_Days/day_75_cluttered folder/6.txt")
except FileNotFoundError:
    print("File already renamed")



