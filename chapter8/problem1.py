#create a function to find out which no is teh greatest:
a=1
b=2
c=3


def greatest(a,b,c):
  if (a>b and  a>c):
    return a
  elif (b>c and b>a):
    return b
  elif (c>a and c>b):
    return c
    
    
d=greatest(a,b,c)
print(d)