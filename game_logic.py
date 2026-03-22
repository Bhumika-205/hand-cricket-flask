# IMPORT LIBRARY
from hand_input import get_hand_number
import time
import random

# TOSS

user_choice = input('Choose Odd or Eve (O/E):').capitalize()

if user_choice not in ['O', 'E']:
    print("Invalid input! Please enter 'O' for Odd or 'E' for Eve.")
time.sleep(1)

while True:
    try:
        print("\nShow your number to the camera for toss...")
        user_num_choice = get_hand_number()
        print("You showed:", user_num_choice)

        if 1 <= user_num_choice <= 10:
            break  # valid input, so exit loop
        else:
            print("Number must be between 1 and 10.")
    except ValueError:
        print("Invalid input! Please enter a number.")
    
lap_num_choice =   random.randint(1, 10)
time.sleep(1)
print('Lappy choose:', lap_num_choice)
total = user_num_choice + lap_num_choice

if total % 2 == 0:
    toss_result = 'E'
else:
    toss_result = 'O'
    
if user_choice == toss_result:
    time.sleep(1)
    print(f'Congo! You Win the Toss')
    while True:
        play_choice = input('Choose to Bat or Bowl:').capitalize()
        if play_choice in ['Bat', 'Bowl']:
            break
        print("Invalid input! Please enter 'Bat' or 'Bowl'.")
        
    time.sleep(1)
    print(f'You choose to {play_choice}')
    
    
    if play_choice == 'Bat':
        user_batting_first = True
    else:
        user_batting_first = False
else:
    time.sleep(1)
    print(f'Hah! I Win the Toss')
    play_choice = random.choice(['Bat', 'Bowl'])
    time.sleep(1)
    print(f'Lappy choose to {play_choice}')
    if play_choice == 'Bat':
        user_batting_first = False
    else:
        user_batting_first = True


# MATCH FUNCTION


def play_innings(batting_first, target=None):
    score = 0
    while True:
        if batting_first:
            while True:
                try:
                    time.sleep(1)
                    print("\nShow your number to the camera...")
                    user_run = get_hand_number()
                    print("You played:", user_run)

                    if 1 <= user_run <= 10:
                        break
                    else:
                        print("Number must be between 1 and 10.")
                except ValueError:
                    print("Invalid input! Please enter a number.")
            lap_run = random.randint(1,10)
            time.sleep(1)
            print('Bowler choose:', lap_run)
        else:
            while True:
                try:
                    time.sleep(1)
                    print("\nShow your number to the camera...")
                    user_run = get_hand_number()
                    print("You bowl:", user_run)

                    if 1 <= user_run <= 10:
                        break
                    else:
                        print("Number must be between 1 and 10.")
                except ValueError:
                    print("Invalid input! Please enter a number.")
            lap_run = random.randint(1,10)
            time.sleep(1)
            print('Batter choose:', lap_run)
            
        if user_run == lap_run:
            print('OUT!')
            break
        else:
            score += user_run if batting_first else lap_run
            time.sleep(0.5)
            print('Score:', score)
            if target is not None and score > target:
                print('Target Achieved!')
                break
    return score

# FIRST INNINGS
time.sleep(2)
print('\nFirst Innings:')
first_innings_score = play_innings(user_batting_first)
# SECOND INNINGS
time.sleep(2)
print('\nSecond Innings:')
time.sleep(1)
print(f'Target: {first_innings_score + 1}')
second_innings_score = play_innings(not user_batting_first, target=first_innings_score)

# RESULTS
time.sleep(2)
print('\nMatch Results:')
if first_innings_score > second_innings_score:
    if user_batting_first:
        print('Congo! You Win the Match')
    else:
        print('Hah! I Win the Match')
        
elif first_innings_score < second_innings_score:
    if user_batting_first:
        print('Hah! I Win the Match')
    else:
        print('Congo! You Win the Match')
else:
    print('Match Drawn')