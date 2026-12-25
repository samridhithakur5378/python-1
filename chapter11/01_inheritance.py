class Employee:
  company="ITC"
  def show(self):
    print(f"the name is {self.name} and the salary is{self.salary}")


# class Programmer:
#   def show(self):
#   print(f"the name is {self.name} and the salary is{self.salary}")

#   def showLanguage(self):
#     print(f"the name is {self.name} and he is good at {self.language} language")
  

class Programmer(Employee):
  company="ITC Infotech"
  def showLanguage(self):
    print(f"the name is {self.name} and he is good {self.language} language")


a=Employee()
b=Programmer()
print(a.company,b.company)

#here inheritance is used ,inheritance is a way of creating new class from existing class
#single inheritance, multiple inehritance,multilevel inheritance

#multiple inheritance , child class inherits from multiple parenst