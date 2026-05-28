import random
# The part where player will enter it's move
def player_move():
    print("Welcome to the Rock Paper Scissor game")
    player_move = input("Enter your move(rock,paper,scissor) = ")
    computer_move(player_move)
# A part where a computer will make it's move in return
def computer_move(player_move):
    computer_move = random.randint(1,3)
    move = None
    if(computer_move == 1):
        move = "rock"
    elif(computer_move == 2):
        move = "paper"
    elif(computer_move == 3):
        move = "scissor"
    generate_result(player_move,move)
# A part where a program will make a decision that who will won the game player or computer
def generate_result(player_move,move):
    print(player_move)
    print(move)
    if(player_move == move):
        print("Tie")
    elif(not(player_move == move)):
        if(move == "rock" and player_move == "paper"):
            print("Congratulation you have won")
            print("Computer move = "+move)
            print("Player move = "+player_move)
        elif(move == "rock" and player_move == "scissor"):
            print("Sorry you lose")
            print("Computer move = "+ move)
            print("Player move = "+ player_move)
        elif(move == "paper" and player_move == "scissor"):
            print("Congratulation you have won")
            print("Computer move = "+move)
            print("Player move = "+player_move)
        elif(move == "paper" and player_move == "rock"):
            print("Sorry you have loss the game")
            print("Computer move = "+ move)
            print("Player move = "+ player_move)
        elif(move == "scissor" and player_move == "rock"):
            print("Congratulation you have won the game")
            print("Computer move = "+ move)
            print("Player move = "+ player_move)
        elif(move == "scissor" and player_move == "paper"):
            print("Sorry you lose")
            print("Computer move = "+ move)
            print("Player move = "+ player_move)
def playgame():
    start = False
    while(not(start)):
        player_move()
playgame()
