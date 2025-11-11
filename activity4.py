with open('blahblah.txt',) as file:
    data1 = file.read()

with open('sample.txt') as file:
    data2  = file.read()

data1 += "\n"
data1 += data2
print("The file  is getting merged")

with open('MergedFile.txt','w') as file:
    file.write(data1)



