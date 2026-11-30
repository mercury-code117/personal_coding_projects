class Enemy:
  def __init__(self, name, hp, attack, ac):
    self.name = name
    self.hp = hp
    self.attack = attack
    self.ac = ac

# Act 1 Enemies
rat = Enemy("Rat", 4, 1, 6)
slime = Enemy("Slime", 6, 2, 7)

# Act 2 Enemies
skeleton = Enemy("Skeleton", 10, 3, 11)
guard = Enemy("Guard", 11, 4, 12)

# Act 3 Enemies
undeadKnight = Enemy("Undead Knight", 12, 4, 15)
necromancer = Enemy("Necromancer", 11, 7, 13)
king = Enemy("King", 18, 7, 17)

