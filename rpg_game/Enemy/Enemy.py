from Character.Character import Character
import random
class Enemy(Character):
  def __init__(self,name,level,is_turn,drop_xp,drop_items):
    super().__init__(name,level,is_turn)
    self.drop_xp = drop_xp
    self.drop_items = drop_items
    self.skills = {
            'serious_punch': 10,
            'leg_slap': 10,
            'head_but': 20,
            'flash': 50
        }

  def drop_exp(self):
      return self.drop_xp


  def choose_action(self):
        atk, atk_point = random.choice(list(self.skills.items()))
        return atk, atk_point

