import random 

class creaturestats: 
    def __init__(self, name, health, attack, healpotion) : 
        self.name = name
        self.health = health  
        self. attack = attack 
        self.healpotion = healpotion


monster = creaturestats('monster',15,10,10)
fox = creaturestats('fox', 10,7,7)
rabbit = creaturestats('rabbit',5,6,6)
rat = creaturestats('rat', 3,2,2)

CREATURES = [monster,fox, rabbit, rat]

thiscreature = random.choice(CREATURES)

print(thiscreature.name, thiscreature.health)


