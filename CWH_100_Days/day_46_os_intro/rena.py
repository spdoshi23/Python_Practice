import os

os.chdir(r"C:\Users\Shubham\Developer\Python_Practice\CWH_100_Days\day_46_os_intro")

for i in range(0, 100):
    os.rename(f"data/Day{i+1}", f"data/Tutorial {i+1}")
    