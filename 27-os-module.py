# os module

import os

# open the file in read-only format

if not os.path.exists("data"):
    os.mkdir("data")

for i in range(0, 11):
    folder_path = f"data/data-{i}"

    if not os.path.exists(folder_path):
        os.mkdir(folder_path)

folders = os.listdir("data")
print(folders)
 

 