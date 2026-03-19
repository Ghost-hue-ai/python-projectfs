class Skill :
  def __init__(self,name,atk_point,pp):
    self.name = name
    self.atk_point = atk_point
    self.pp = pp

  def use(self,player,enemy):
    if(self.pp <= 0):
      return -1
    print(self.atk_point)
    enemy.health -= (self.atk_point)//enemy.defense
    self.pp -=1
    return 'done'
    
