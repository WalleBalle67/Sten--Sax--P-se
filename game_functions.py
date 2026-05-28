import msvcrt
import random
import os

COLOR_GREEN = '\033[92m'
COLOR_RED = '\033[91m'
COLOR_YELLOW = '\033[93m'
COLOR_CYAN = '\033[96m'
COLOR_RESET = '\033[0m'

ASCII_HANDS = {
    "ROCK": r"""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
    """,
    "PAPER": r"""
         _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
    """,
    "SCISSORS": r"""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
    """
}

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_start_screen():
    clear_screen()
    print(COLOR_CYAN + r"""
 ____  _                 ____                ___     ____   __           
/ ___|| |_ ___ _ __     / ___|  __ ___  __  ( _ )   |  _ \ (()) ___  ___ 
\___ \| __/ _ \ '_ \    \___ \ / _` \ \/ /  / _ \/\ | |_) / _ '/ __|/ _ \
 ___) | ||  __/ | | |_   ___) | (_| |>  <  | (_>  < |  __/ (_| \__ \  __/
|____/ \__\___|_| |_( ) |____/ \__,_/_/\_\  \___/\/ |_|   \__,_|___/\___|
                    |/                                                   
                                                                     
    """ + COLOR_RESET)
    print("Välkommen till Sten, Sax & Påse!")
    print("--------------------------------------------------")
    print("Spelkontroller:")
    print(" [1] eller [R] - Sten (Rock)")
    print(" [2] eller [P] - Påse (Paper)")
    print(" [3] eller [S] - Sax (Scissors)")
    print(" [N]           - Starta om spelet (Nytt spel)")
    print(" [Q]           - Avsluta spelet (Quit)")
    print("--------------------------------------------------")
    print("Tryck på valfri tangent för att börja spela...")
    msvcrt.getwch()

def get_computer_choice():
    random_number = random.randint(1, 3)
    if random_number == 1:
        return "ROCK"
    elif random_number == 2:
        return "PAPER"
    else:
        return "SCISSORS"

def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "TIE"
    
    if player_choice == "ROCK":
        return "WIN" if computer_choice == "SCISSORS" else "LOSE"
    elif player_choice == "PAPER":
        return "WIN" if computer_choice == "ROCK" else "LOSE"
    elif player_choice == "SCISSORS":
        return "WIN" if computer_choice == "PAPER" else "LOSE"

def display_scoreboard(wins, losses, ties, total_rounds):
    print(COLOR_YELLOW + "=== RESULTATTAVLA ===" + COLOR_RESET)
    print(f"Ronder spelade: {total_rounds}")
    print(f"{COLOR_GREEN}Vinster: {wins}{COLOR_RESET} | {COLOR_RED}Förluster: {losses}{COLOR_RESET} | Oavgjorda: {ties}")
    print("=====================\n")

def display_hands(player_choice, computer_choice):
    print(f"\nDatorn valde {COLOR_RED}{computer_choice}{COLOR_RESET}:")
    print(COLOR_RED + ASCII_HANDS[computer_choice] + COLOR_RESET)
    
    print(f"Du valde {COLOR_CYAN}{player_choice}{COLOR_RESET}:")
    print(COLOR_CYAN + ASCII_HANDS[player_choice] + COLOR_RESET)