#Number guessing game
from art import logo
#print(logo)
# import art 
from random import randint # randint(1 , 100)
# 2 level : easy and hard

#global variables
EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

# let computer number = 70
# user number = 50

#function check user answer
def check_answer(guess , answer, turns):
    if guess>answer:
        print("Too High")
        return turns-1
    
    elif guess<answer:
        print("Too Small")
        return turns-1
    else:
        print("Your answer is Correct! YOU WON!")



# function to set difficulty of the game
def set_difficulty():
    input_level = input("Choose a difficulty level . Type 'easy' or 'hard': ").upper()
    #input from user
    while input_level not in('EASY' ,'HARD'):
        input_level = input("Choose a difficulty level . Type 'EASY' or 'HARD': ").upper()

    if input_level == "EASY":
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS
    


#function to execute a game
def game():
    print(logo)
    print("Welcome to the number guessing game")
    print("I'm thinking of a number between 1 and 100")
    #computer will generate a random number between 1 and 100

    answer = randint(1,100)
    no_of_turns = set_difficulty()
    guess = 0
    while guess!=answer :  #running the loop until & unless guess is same
        print(f"You have {no_of_turns} attempts remaining to guess the number :")
        #guess from user
        guess = int(input("Make a guess: "))
        no_of_turns = check_answer(guess,answer,no_of_turns)
        if no_of_turns == 0:
            print("You have run out of guesses, YOU LOST THE GAME!")
            print(f"The Correct Answer was {answer}")
            return   #exit the game
        elif guess!=answer:
            print("Guess again ")
    
    
game() 






