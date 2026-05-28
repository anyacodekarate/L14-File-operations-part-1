file1=open('codingal.txt','r')
file2=open('codingalupdate.txt','w')

for line in(file1.readlines()):
    if not(line.startswith('App')):
        print(line)
        file2.write(line)

file1.close()
file2.close()
