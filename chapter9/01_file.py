'''
a=" a very long string with emails


email=[]
3 seconds


'''
#two types of files:binary files and text files

f=open("chapter9/file.txt")#by default read mode for oepneing file by open fn
data=f.read()
print(data)
f.close()