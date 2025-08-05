import random
choices = ['rock', 'paper', 'scissors']
user_score = 0
computer_score = 0
round_number = 1

def get_user_choice():
    while True:
        print("\nRound", round_number)
        choice = input("Choose rock, paper, or scissors: ").lower()
        if choice in choices:
            return choice
        print("Invalid input. Please try again.")

def get_computer_choice():
    return random.choice(choices)

def determine_winner(user, computer):
    global user_score, computer_score
    print(f"\nYou chose: {user}")
    print(f"Computer chose: {computer}")
    
    if user == computer:
        print("Result: It's a tie!")
        return 'tie'
    
    wins = {
        'rock': 'scissors',
        'scissors': 'paper',
        'paper': 'rock'
    }

    if wins[user] == computer:
        print("Result: You win!")
        user_score += 1
        return 'user'
    else:
        print("Result: You lose.")
        computer_score += 1
        return 'computer'

def play_again():
    while True:
        again = input("\nDo you want to play another round? (yes/no): ").lower()
        if again in ['yes', 'y']:
            return True
        elif again in ['no', 'n']:
            return False
        print("Please answer with yes or no.")

def display_scores():
    print("\n--- Scoreboard ---")
    print(f"You: {user_score}")
    print(f"Computer: {computer_score}")

def main():
    global round_number
    print("Welcome to Rock-Paper-Scissors!")
    print("Instructions: Type rock, paper, or scissors to play.")
    
    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        determine_winner(user_choice, computer_choice)
        display_scores()
        
        if not play_again():
            print("\nThanks for playing! Final Scores:")
            display_scores()
            break
        
        round_number += 1

if __name__ == "__main__":
    main()
