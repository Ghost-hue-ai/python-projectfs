class Character:
  def __init__(self,name,level =1,is_turn=False):
    self.name = name
    self.health = 50
    self.attacks = {
      'punch':12,
      'conbination_punch': 22,
      'flying_kick': 18,
      'super_punch':50}
    self.defense = 2
    self.level = level
    self.is_turn = is_turn

  def attack(self):
    pass

  def take_damage(self):
    pass
  
