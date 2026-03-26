import random

player_score = 0
computer_score = 0

print("=== Rock, Paper, Scissors Game ===")
print("Type rock, paper, scissors or 'quit' to stop.")

while True:
    user_choice = input("\nYour choice: ").lower()

    if user_choice == "quit":
        break

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Try again.")
        continue

    computer_choice = random.choice(["rock", "paper", "scissors"])
    print("Computer chose:", computer_choice)

    if user_choice == computer_choice:
        print("It's a draw!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You win!")
        player_score += 1
    else:
        print("Computer wins!")
        computer_score += 1

    print(f"Score → You: {player_score} | Computer: {computer_score}")

print("\n=== Final Score ===")
print(f"You: {player_score} | Computer: {computer_score}")
print("Thanks for playing!")