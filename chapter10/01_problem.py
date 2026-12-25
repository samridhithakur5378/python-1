class programmers:
  company="Microsoft"

  def __init__(self,name,salary,pincode):
    self.name=name
    self.pincode=pincode
    self.salary=salary


p= programmers("Harry",120000,245001)
print(p.name,p.salary,p.pincode)
r=programmers("Rohan",15000,245003)
print(r.name,r.salary,r.pincode)