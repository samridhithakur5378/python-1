f=open("chapter9/poem.txt")
c=f.read()
if "twinkle" in c:
  print("twinkle is present in the content")
else:
  print("the world twinkle is not present in the content")
f.close()
