class Item:
  def __init__(self,name,effect_value,count):
    self.name = name,
    self.effect_value = effect_value
    self.count = count


  def use(self,player):
    if(self.count <= 0):
      return -1
    player.health += self.effect_value
    self.count -=1
    return 'done'
    