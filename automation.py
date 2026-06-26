import os
import shutil

source_folder=input("enter source folder path")
destination_folder=input("enter destination folder path")

for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        source_path=os.path.join(source_folder,file)
        destination_path=os.path.join(destination_folder,file)

        shutil.move(source_path,destination_path)
        print(f"moved : {file}")

print("all files moved")