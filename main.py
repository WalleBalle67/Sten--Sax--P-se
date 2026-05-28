import msvcrt
import game_functions as gf

def main():
    wins = 0
    losses = 0
    ties = 0
    total_rounds = 0

    gf.show_start_screen()

    while True:
        gf.clear_screen()
        gf.display_scoreboard(wins, losses, ties, total_rounds)
        
        print("Gör ditt val: [1/R] Sten, [2/P] Påse, [3/S] Sax | [N] Nytt spel | [Q] Avsluta")
        
        user_input = msvcrt.getwch().upper()
        player_choice = ""

        if user_input in ['1', 'R']:
            player_choice = "ROCK"
        elif user_input in ['2', 'P']:
            player_choice = "PAPER"
        elif user_input in ['3', 'S']:
            player_choice = "SCISSORS"
        elif user_input == 'N':
            wins = 0
            losses = 0
            ties = 0
            total_rounds = 0
            gf.show_start_screen()
            continue
        elif user_input == 'Q':
            print(gf.COLOR_CYAN + "\nTack för att du spelade! Hejdå!" + gf.COLOR_RESET)
            break
        else:
            print(gf.COLOR_RED + "\nOgiltig inmatning! Använd endast 1, 2, 3, R, P, S, N eller Q." + gf.COLOR_RESET)
            print("Tryck valfri tangent för att försöka igen...")
            msvcrt.getwch()
            continue

        computer_choice = gf.get_computer_choice()
        result = gf.determine_winner(player_choice, computer_choice)
        total_rounds += 1

        gf.clear_screen()
        gf.display_scoreboard(wins, losses, ties, total_rounds)
        
        gf.display_hands(player_choice, computer_choice)

        if result == "WIN":
            wins += 1
            print(gf.COLOR_GREEN + ">>> RESULTAT: Du vann denna rond! <<<" + gf.COLOR_RESET)
        elif result == "LOSE":
            losses += 1
            print(gf.COLOR_RED + ">>> RESULTAT: Datorn vann denna rond! <<<" + gf.COLOR_RESET)
        else:
            ties += 1
            print(gf.COLOR_YELLOW + ">>> RESULTAT: Det blev oavgjort! <<<" + gf.COLOR_RESET)

        print("\nTryck valfri tangent för nästa rond...")
        msvcrt.getwch()

if __name__ == "__main__":
    main()