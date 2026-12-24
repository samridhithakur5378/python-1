word="Donkey"
with open("chapter9/d.txt","r") as f:
  content=f.read()
contentNew=content.replace("Donkey","######")

with open("chapter9/d.txt", "w") as f:
  content=f.write(content)