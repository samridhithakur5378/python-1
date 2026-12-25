class Employee:
  a=1
  @classmethod#due to this it will show class attribute not instance attribute#we use cls in place of self
  def show(cls):
    print(f"the class value of a is {cls.a}")

e=Employee()
e.a=45

e.show()