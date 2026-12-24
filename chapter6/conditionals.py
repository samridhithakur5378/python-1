# in order to perform something when the conditions are met
#if elif else ladder
a=int(input("enter your age"))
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