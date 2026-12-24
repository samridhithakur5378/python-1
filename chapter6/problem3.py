p1="make a lot of money"
p2="buy now"
p3="subscribe this"
p4="click this"
message=input("enter your message")
#in is memberhip operator
if((p1 in message)or (p2 in message)or(p3 in message)or (p4 in message)):
  print("the message is a spam")
else:
  print("the message is not a spam")