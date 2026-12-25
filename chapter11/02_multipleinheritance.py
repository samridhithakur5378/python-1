class Employee:
  company="ITC"
  name="defaultname"
  def show(self):
    print(f"the name is {self.name} and the company  is{self.company}")

class Coder:
  language="python"
  def printlanguages(self):
    print(f"out of all languages here is your langauge:{self.language}")


class Programmer(Employee,Coder):
  company="ITC Infotech"
  def showLanguage(self):
    print(f"the name is {self.company} and he is good {self.language} language")


a=Employee()
b=Programmer()

b.show()
b.printlanguages()
b.showLanguage()

#here inheritance is used ,inheritance is a way of creating new class from existing class
#single inheritance, multiple inehritance,multilevel inheritance

#multiple inheritance , child class inherits from multiple parenst