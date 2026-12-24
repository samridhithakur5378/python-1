# to find factorial of a  no n
n=int(input("enter a no form the integer"))
i=1
product=1
for i in range(1,n+1):
  product= product*i
print()

print(f"The factorial of {n} is {product}")
