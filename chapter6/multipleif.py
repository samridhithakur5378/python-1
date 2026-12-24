a=int(input("enter your age"))
#is statement no 1
if(a%2==0):
  print("a is even")
#if statement no 2
if(a>18):
  print("you are a legal adult")
  print("good for you")

elif(a<0):
  print("you are entering an invalid age")

elif(a==0):
  print("you are not entering a valid age")
else:
  print("you are not an adult")

print("end of program")