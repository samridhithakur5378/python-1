#recusrion is a function taht calls itself

def  factorial(n):
  if(n==0 or n==1):
     return 1
  return n* factorial(n-1)

n=int(input("enter a number"))
print(f"factorial of this no is: {factorial (n)}")#here f string are used