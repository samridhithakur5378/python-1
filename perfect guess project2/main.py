
import random
n=random.randint(1,100)
a=-1
guesses=1


while(a!=n):
  a=int(input("guess a number"))
  if (a>n):
    print("lower number please")
    guesses+=1
  else:
    print("higher no please")
    guesses+=1

print(f"you have guessed the number  {n}correctly in {guesses} attempt")