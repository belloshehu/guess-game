from player import Player

player1 = Player("Bello", "Shehu")
player2 = Player("John", "Doe")

print(player1.getInfo())
print(player2.getInfo())

def guess_number():
    import random
    attempts = 3
    total_rounds = 5
    round = 0
    players = [player1, player2]
    current_player_index = 0

    print("Welcome to the Guess the Number Game!")
    print("I have selected a number between 1 and 10.")
    print(f"You have {attempts} attempts to guess it.")

    while round < total_rounds:
        print(f"\n--- Round {round + 1} ---")
        while current_player_index < len(players):
            current_player = players[current_player_index]
            print(f"\n{current_player.first_name}'s turn:")
            number_to_guess = random.randint(1, 10)
            
            print(f"Number to guess: {number_to_guess}")
            for attempt in range(attempts):
                try:
                    guess = int(input("Enter your guess: "))
                    if guess < 1 or guess > 10:
                        print("Please guess a number between 1 and 10.")
                        continue
                    if guess == number_to_guess:
                        print(f"Congratulations! {current_player.first_name} guessed the number {number_to_guess} correctly!")
                        current_player.update_score(current_player.score + 1)
                        break
                    else:
                        print("Wrong guess. Try again.")
                    continue
                except ValueError:
                    print("Invalid input. Please enter a number between 1 and 10.")
                    continue
            
            current_player_index += 1
        round += 1
        current_player_index = 0
    print("\nGame Over!")
    #print players info
    print("Players info: ")
    for player in players:
        print(player.getInfo())

if __name__ == "__main__":
    guess_number()