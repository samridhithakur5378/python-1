class Employee:
  language="py"#here salary and laguage are class attributes because they directly belong to the class
  salary=120000

harry =Employee()
harry.language="Javascript"#this is an instance attribute
print(harry.language, harry.salary)
#instance attribute take priority oover calss attribute