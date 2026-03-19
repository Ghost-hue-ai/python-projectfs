from Enemy import Enemy
class Game:
  def __init__(self,enemy,player):
    self.running = False
    self.games = {
      "enemy": enemy,
      "player": player
    } #will contain the current enemy and the player object

  def start_game(self):
    self.running = True
    while self.running:
      p = self.games['player']
      e = self.games['enemy']
      
      if(p.is_turn):
        action_type,action = p.choose_action()
        if(action_type =='atk'):
          result = p.skills[action].use(p,e)
          if result ==-1:
            print("no pp left for this move.")
            continue
          if e.health <= 0:#spawining enemy
            xp = e.drop_exp()
            p.gain_xp(xp)
            print("\n enemy defeated!! \n")
            e = self.spawn_enemies('enemy', 2, e.drop_xp+50, 'fresh_water')
            self.games['enemy'] = e
            e.is_turn = False
            p.is_turn = True  # reset so player goes first
            print("New enemy has arrived")
            continue
          print(f" \n enemy_health", e.health,"\n")
          print(f" \n player_health", p.health,"\n")



        elif(action_type == 'item'):
          result = p.inventory[action].use(p)
          if result ==-1:
            print("player no longer has this item.")
            continue


        else:
          print("please choose a correct action type.")
          continue
        print(f"player used {action}")
        self.switch_turn()
        continue
      elif(e.is_turn):
        Eatk,Eatk_point = e.choose_action()
        print(f"enemy used {Eatk}\n")
        damage = max(1, Eatk_point // p.defense)
        p.health -= damage

        print(f" \n enemy_health", e.health,"\n")
        print(f" \n player_health", p.health,"\n")
        
        game_over =self.check_game_over()
        if game_over =='game_over':
          return 'you_lost'

        self.switch_turn()
        continue

    



  def spawn_enemies(self,enemy,level,drop_xp,drop_items):
    enemy = Enemy(enemy,level,drop_xp=drop_xp,drop_items=drop_items,is_turn=False)
    return enemy

  def switch_turn(self):
    self.games['player'].is_turn = not self.games['player'].is_turn
    self.games['enemy'].is_turn = not self.games['enemy'].is_turn

  def check_game_over(self):
    if self.games["player"].health <=0:
      return 'game_over'
    return 1


