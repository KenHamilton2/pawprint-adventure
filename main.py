def start_game():
    print("Welcome to PawPrint Adventure!")
    print("Help a lost pet find its way home.")

    player_name = input("What is your name? ")
    print(f"Good luck, {player_name}!")
    print("You begin at home.")

    while True:
        action = input("Type look or quit: ").strip().lower()

        if action == "look":
            print("You see paw prints leading outside.")
        elif action in ("quit", "exit"):
            print(f"Thanks for playing, {player_name}!")
            break
        else:
            print("Please type look or quit.")

start_game()