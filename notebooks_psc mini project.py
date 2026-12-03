#Rock,Paper,Scissors
import random
choices=['rock','paper','scissors']
player_score=0
computer_score=0
print('===============================')
print('Welcome to Rock,Paper,Scissors!')
print('===============================')
while True:
    #prompt the user to choose between rock,paper,or scissors.
    print("Enter 'q' to quit.")
    player_input=input('\nEnter Rock,Paper, or Scissors: ')
    #break the loop if player types 'q'.
    if player_input.lower()=='q':
        break
    #if the user chooses any other option.
    if player_input.lower() not in choices:
        print("'Invalid Choice.'\n Enter your choice again.")
        continue
    #computer generate a random choice of rock,paper,or scissors.
    computer_choice=random.choice(choices)
    print(f"Player chose: {player_input.lower()}")
    print(f"Computer chose: {computer_choice}")

    #player and computer chooses same option,its a draw.
    if player_input.lower()==computer_choice:
        print("DRAW!")
              
    # if player chooses rock, and computer chooses paper.
    elif player_input.lower() == 'rock' and computer_choice == 'paper':
        computer_score += 1
        print('Paper covers rock, Computer wins! ')

    # if player chooses rock, and computer chooses scissors.
    elif player_input.lower() == 'rock' and computer_choice == 'scissors':
        player_score += 1
        print('Rock beats Scissors, Player wins! ')

    # if player chooses paper, and computer chooses scissors.
    elif player_input.lower() == 'paper' and computer_choice == 'scissors':
        computer_score += 1
        print('Scissors cuts Paper, Computer wins! ')

    # if player chooses paper, and computer chooses rock.
    elif player_input.lower() == 'paper' and computer_choice == 'rock':
        player_score += 1
        print('Paper covers Rock, Player wins! ')

    # if player chooses scissors, and computer chooses rock.
    elif player_input.lower() == 'scissors' and computer_choice == 'rock':
        computer_score += 1
        print('Rock beats Scissors, Computer wins! ')

     # if player chooses scissors, and computer chooses paper.
    elif player_input.lower() == 'scissors' and computer_choice == 'paper':
        player_score += 1
        print('Scissors cuts paper, Player wins! ')

    else:
        # if computer chooses rock, and player chooses paper.
        if computer_choice == 'rock' and player_input.lower() == 'paper':
            player_score += 1
            print('Paper covers rock, Player wins! ')

        # if computer chooses rock, and player chooses scissors.
        elif computer_choice == 'rock' and player_input.lower() == 'scissors':
            computer_score += 1
            print('Rock beats Scrissors, Computer wins! ')

        # if computer chooses paper, and player chooses scissors.
        elif computer_choice == 'paper' and player_input.lower() == 'scissors':
            player_score += 1
            print('Scissors cuts paper, Player wins!')

        # if computer chooses paper, and player chooses rock.
        elif computer_choice == 'paper' and player_input.lower() == 'rock':
            computer_score += 1
            print('Paper covers Rock, Computer wins!')

        # if computer chooses scissors, and player chooses paper.
        elif computer_choice == 'scissors' and player_input.lower() == 'rock':
            computer_score+= 1
            print('Scissors cuts paper, Computer wins! ')
        # if computer chooses scissors, and player chooses paper.
        elif computer_choice == 'scissors' and player_input.lower() == 'paper':
            computer_score += 1
            print('Scissors cuts paper, Computer wins! ')


# print total score. 
print ('============')
print ('GAME OVER!')
print ('============')
print (f'Player Score = {player_score}')
print (f'Computer Score = {computer_score}')
if player_score > computer_score:
    print('~~~~~~~~~~~~~~~~~~~~~')
    print('Player wins the game!')
    print('~~~~~~~~~~~~~~~~~~~~~')
elif player_score == computer_score:
    print("-----")
    print("DRAW!")
    print("-----")
else:
    print('~~~~~~~~~~~~~~~~~~~~~~~')
    print('Computer Wins the game!')
    print('~~~~~~~~~~~~~~~~~~~~~~~')


        
        



