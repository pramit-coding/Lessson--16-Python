outputfile = open('blahblah.txt',"w")

inputfile = open('Repeated.txt',"r")

lines = set()
print("Eliminating the dupllicate lines")

for line in inputfile:
    if line not in lines:
        outputfile.write(line)

        lines.add(line)

inputfile.close()
outputfile.close()
