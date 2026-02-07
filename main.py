class Areaofrectange():
  def __init__(self,length,breadth):
    self.len=length
    self.bre=breadth
  def Area(self):
    return self.len * self.bre
  


rect1 = Areaofrectange(10,20)

print(rect1.bre)

print(rect1.Area())