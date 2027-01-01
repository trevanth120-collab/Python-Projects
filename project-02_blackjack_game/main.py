
import random

cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]


def calculate_score(hand):
    score = sum(hand)

    while score > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)
        score = sum(hand)

    return score


def play_game():
    player_cards = [random.choice(cards), random.choice(cards)]
    computer_cards = [random.choice(cards), random.choice(cards)]

    game_over = False

    print("\n===== BLACKJACK GAME =====")

    while not game_over:
        player_score = calculate_score(player_cards)
        computer_score = calculate_score(computer_cards)

        print(f"\nYour cards: {player_cards}")
        print(f"Your score: {player_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if player_score > 21:
            print("You went over 21! You lose.")
            break

        choice = input("\nType 'hit' or 'stand': ").lower()

        if choice == "hit":
            player_cards.append(random.choice(cards))
        elif choice == "stand":
            game_over = True
        else:
            print("Invalid choice! Enter hit or stand.")

    if calculate_score(player_cards) <= 21:
        while calculate_score(computer_cards) < 17:
            computer_cards.append(random.choice(cards))

        player_score = calculate_score(player_cards)
        computer_score = calculate_score(computer_cards)

        print("\n===== FINAL RESULT =====")
        print(f"Your cards: {player_cards}")
        print(f"Your score: {player_score}")
        print(f"Computer cards: {computer_cards}")
        print(f"Computer score: {computer_score}")

        if computer_score > 21:
            print("Computer went bust! You win!")
        elif player_score > computer_score:
            print("Congratulations! You win!")
        elif player_score < computer_score:
            print("Computer wins!")
        else:
            print("It's a draw!")


play_game()
