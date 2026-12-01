import os 
os.chdir(r"C:\Users\Shubham\Developer\Python_Practice\CWH_100_Days\day_46_os_intro")

folders = os.listdir("data")

for folder in folders:
    print(folder)
    print(os.listdir(f"data/{folder}"))

print(os.getcwd())
os.chdir("/Users")
print(os.getcwd())
