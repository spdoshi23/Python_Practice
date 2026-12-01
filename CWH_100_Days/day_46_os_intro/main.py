import os

os.chdir(r"C:\Users\Shubham\Developer\Python_Practice\CWH_100_Days\day_46_os_intro")

if not os.path.exists("data"):
    os.mkdir("data")

for i in range(100):
    os.mkdir(f"data/Day{i+1}")