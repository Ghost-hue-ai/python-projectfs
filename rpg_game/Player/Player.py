from Character.Character import Character
class Player(Character):
  def __init__(self,name,is_turn,xp =0,level=1):
    super().__init__(name,level,is_turn)
    self.xp = xp
    self.xp_lv = 100
    self.inventory = {}
    self.skills = {}


  def gain_xp(self,xp):
    self.xp += xp
    if(self.xp >= self.xp_lv):
      self.level +=1
      print(f"\nlevel up to {self.level}\n")
      self.xp -= self.xp_lv
      self.xp_lv +=100


  def choose_action(self):
    print(" 1) attack \n 2) use an item")
    choice = int(input("Enter your choice : "))
    match choice:
      case 1:
        i=1
        for atk_name , atk_O in self.skills.items():
          print(f"{i}) {atk_name} - {atk_O.atk_point}\n")
        
        atk = input("Enter your choice")
        return 'atk', atk
      case 2:
        i=1
        for itm in self.inventory.keys():
          print(f"{i}) {itm} \n")
        
        item = input("Enter the item to choice : ")

        return 'item',item

      case _:
        print("please choosse an valid output")
        return 'not_chosen',-1

    