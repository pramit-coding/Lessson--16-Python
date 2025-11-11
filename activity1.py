with open('Codingal.txt','w') as file:
    file.write("This is the write function")
file.close()

with open('Codingal.txt', 'r')  as file:
    data = file.readlines()
    print("The splitted words in the file include>>>>>>")
    for line in data:
        word = line.split()
        print (word)
file.close()
