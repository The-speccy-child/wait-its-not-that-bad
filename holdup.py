#attempt number 5000000
import random
#set scores
player1 = 0
player2 = 0
def diceroll():
    global dice1
    global dice2
    global dice3
    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)
    total = dice1 + dice2
    dice3 = None
    if dice1 == dice2:
        roll3 = input("You rolled a double!! press enter to roll another dice")
        if roll3 == input():
            dice3 = random.randint(1,6)
            total += dice3
        else:
            print("tf, i said press enter...too bad")
    
        return dice1, dice2, dice3, total
    else:
        return total
def login():
    user1 = input("Ok, player 1, enter your username: ")
    pass1 = input("Now your password: ")
    if user1 == "defonotkenji" and pass1 == "kishimoto":
        print("Hello, Kenji.")
        user2 = input("Player 2, your turn. enter username: ")
        pass2 = input("Now your password: ")
        if user2 == "callmewarner" and pass2 == "supreme":
            print("Hello, Aaron. press enter to continue")
        else:
            print("invalid credentials")
            exit()
    else:
        print("invalid credentials")
        login()
        user2 = input("Player 2, your turn. enter username: ")
        pass2 = input("Now your password: ")
        if user2 == "callmewarner" and pass2 == "supreme":
            print("Hello, Aaron.")
        else:
            print("invalid credentials")
            exit()
    return 
input("Welcome to the worlds most useless diceroll game. press enter to start")
login()
print("Hello. We welcome you to the game.")
input('''Ok, so:
1. This is just for fun, so no extreme crashouts
2. If you don't like what you got, deal with it
3. You can make deals or bets, but they cannot include any of the following:
    - sacrifice of any sort
    - torture
    - or just anything that can be considered morally wrong
cheers, have a good game :)...oh and press enter''')
for round in range(5):
    input("Kenji, press enter to roll your dice")
    total = diceroll()
    player1 += total
    if dice3:
        print(f"You rolled {dice1}, {dice2}, and {dice3}")
    else:
        print(f"You rolled {dice1} and {dice2}")
    print(f"Kenji's score is now {player1}\n")
    input("Aaron, press enter to roll")
    total = diceroll()
    player2 += total
    if dice3:
        print(f"You rolled {dice1}, {dice2}, and {dice3}")
    else:
        print(f"You rolled {dice1} and {dice2}")
    print(f"Aaron's score is now {player1}\n")

input("Game over!")
print(f'''Final scores:
          Kenji: {player1}
          Aaron: {player2}''')
if player1 > player2:
    print("Kenji wins!!")
elif player2 > player1:
    print("Aaron wins.")
else:
    print("It's a tie")
    






        





      
