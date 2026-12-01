import os 
folders = os.listdir("data")

for folder in folders:
    print(folder)
    print(os.listdir(f"data/{folder}"))

print(os.getcwd())
os.chdir("/Users")
print(os.getcwd())
