print("===== TIC TAC TOE =====")


def display_board(board):
    print()
    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i + 3]))
        if i < 6:
            print("---+---+---")
    print()


def check_winner(board, player):
    winning_combinations = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combination in winning_combinations:
        if all(board[position] == player for position in combination):
            return True

    return False


def play_game():
    board = [" " for _ in range(9)]
    current_player = "X"

    while True:
        display_board(board)

        print("Player", current_player)

        try:
            position = int(input("Choose a position (1-9): "))

            if position < 1 or position > 9:
                print("Invalid position! Choose 1-9.")
                continue

            if board[position - 1] != " ":
                print("Position already occupied!")
                continue

            board[position - 1] = current_player

            if check_winner(board, current_player):
                display_board(board)
                print("Congratulations! Player", current_player, "wins!")
                break

            if " " not in board:
                display_board(board)
                print("It's a draw!")
                break

            current_player = "O" if current_player == "X" else "X"

        except ValueError:
            print("Please enter a valid number!")


while True:
    play_game()

    again = input("\nPlay again? (yes/no): ").lower()

    if again != "yes":
        print("Thanks for playing Tic Tac Toe!")
        break