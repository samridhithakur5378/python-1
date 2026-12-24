words=["Donkey","bad","ganda"]

with open("chapter9/d.txt","r") as f:
  content=f.read()

for word in words:
  content = content.replace(word,"#"*len(word))

with open("chapter9/d.txt","w") as f:
  f.write(content)