health = 100

while health > 0 :

    enemy_attack = int(input("Hit your attack :"))

    if enemy_attack < health:
        health -= enemy_attack
        print(f"Enemy attack : {enemy_attack}")
        print(f"Health : {health}")

    else:
        health == 0
        print(f"Enemy attack :{enemy_attack}")
        print("Player defeated!")
        break