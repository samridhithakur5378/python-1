n=int(input("enter a valid number"))

def pattern(n):
  if (n==0):
    return
  print("*"*n)
  pattern(n-1)

pattern(5) 