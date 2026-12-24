
line=1
with open("chapter9/log.txt") as f:
  lines=f.readlines()


lineno=1
for line in lines:
 if("python" in line):
  print(f"Yes python is present, line no:{lineno}")
  break#break karte ahin to else nahin chalta
  line+=1
else:
  print("no , python is not present")