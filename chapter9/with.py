f=open("chapter9/file.txt")
print(f.read())
f.close()
#the same can be written with with staementr as follows and we dont ahve to expliditly close the file:
with open("file.txt") as f:
  print(f.read())


#you donot ahve to close the file