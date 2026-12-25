class Employee:
  language="py"#here salary and laguage are class attributes because they directly belong to the class
  salary=120000


  def getinfo(self):
    print(f"the language is {self.language}.the salary is {self.salary}")

  @staticmethod#to use this fn withoout self we have to define  greet()
  def greet():
    print("good morning")

harry =Employee()
#harry.language="Javascript"#this is an instance attribute
harry.getinfo()
harry.greet()
#employee.getinfo(harry)