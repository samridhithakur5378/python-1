class Employee:
  language="py"#here salary and laguage are class attributes because they directly belong to the class
  salary=120000


  def __init__(self,name,salary,language):#here init is a constructor #dundor method which is automatically called
    self.name=name
    self.language=language
    self.salary=salary
    print("i am creating an object")

  def getinfo(self):
    print(f"the language is {self.language}.the salary is {self.salary}")

  @staticmethod#to use this fn withoout self we have to define  greet()
  def greet():
    print("good morning")

harry =Employee("harry",13000,"javascript")
#harry.language="Javascript"#this is an instance attribute
print(harry.name,harry.salary,harry.language)

