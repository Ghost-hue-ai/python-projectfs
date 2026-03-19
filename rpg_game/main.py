from Game import Game
from  Player import Player
from Character import Character 
from Enemy import Enemy
from Item import Item
from Skills import Skill
import random

print(Enemy)
print(type(Enemy))



def create_player(name):
  attacks = {
    "Slash": 100,
    "Fireball": 100,
    "Stab": 25,
    "Lightning": 12
  }

  player = Player(name=name,is_turn=True)

  for atk, atk_point in attacks.items():
    random_PP = random.randint(5,20)
    player.skills[atk] = Skill(atk,atk_point,random_PP)
    print(player.skills[atk].atk_point)


  return player

def create_items(player):
  items = {
    'fresh_water':17,
    'portion': 12,
    'x_attack': 2,
    'x_defense': 2
  }
  for item_name,val in items.items():
    item = Item(item_name,val,3)
    player.inventory[item_name]= item

  print("player: ",player)
  print("player_inventory: ",player.inventory)

def main ():
  while True:
    start = input("Press enter to start game ")
    if start != "":
      continue

    player_name = input("Enter a name for your player : ")
    player = create_player(player_name)
    enemy = Enemy(
    name='enemy',
    level=1,
    is_turn=False,
    drop_xp=50,
    drop_items='portion'
) 
    create_items(player)

    
    game = Game(enemy,player)
    print("game.games:",game.games)

    print("\ngame started....\n")
    game.start_game()

    




    



if __name__ == '__main__':
  main()