new = open('Activity2new','x')
new.close()

import os
print("Checking whether the new file exists or not>>>>>>>")
if os.path.exists("Activity2del.txt"):
    os.remmove("Activity2del.txt")
else:
    print("The searching file does not exist")

file = open("file.txt","w")
file.write("This is the file in which is created if the file does no exist")

file.close()
os.remove('file.txt')
print("The file Codingal.txt has been removed")

os.rmdir('Activity2Folder')

