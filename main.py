def start_game():
    print("Welcome to PawPrint Adventure!")
    print("Help a lost pet find its way home.")

    player_name = input("What is your name? ")
    print(f"Good luck, {player_name}!")
    print("You begin at home.")

    inventory = []
    treat_available = True

    while True:
        action = input("Type look, take treat, inventory, or quit: ").strip().lower()

        if action == "look":
            if treat_available:
                print("You see paw prints leading outside and a treat on the floor.")
            else:
                print("You see paw prints leading outside.")

        elif action in ("take treat", "get treat"):
            if treat_available:
                inventory.append("treat")
                treat_available = False
                print("You picked up the treat.")
            else:
                print("You already picked up the treat.")

        elif action in ("inventory", "inv"):
            if inventory:
                print("You are carrying:", ", ".join(inventory))
            else:
                print("Your inventory is empty.")

        elif action in ("quit", "exit"):
            print(f"Thanks for playing, {player_name}!")
            break

        else:
            print("I don't recognize that action. Type look, take treat, inventory, or quit.")

start_game()