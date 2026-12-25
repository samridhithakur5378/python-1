class calculator:
  def __init__(self,n):
    self.n=n
    
  def square(self):
    print(f"sqaure is {self.n*self.n}")

  def cube(self):
    print(f"cube is {self.n*self.n*self.n}")

  def sqroot(self):
    print(f"the squuareroot is {self.n**1/2}")

  @staticmethod#used so taht we dont have to use self
  def hello():
    print("hello there")



a=calculator(4)
a.square()
a.hello()
a.cube()
a.sqroot()
    