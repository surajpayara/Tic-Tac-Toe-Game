def init_board():
    return [" "] * 9


def display_board(board):
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")


def is_valid_move(board, i):
    return 0 <= i < 9 and board[i] == " "


def make_move(board, i, player):
    if is_valid_move(board, i):
        board[i] = player


def check_winner(board, player):
    patterns = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6],
    ]

    for pattern in patterns:
        if all(board[i] == player for i in pattern):
            return True

    return False


def is_draw(board):
    return (
        " " not in board
        and not check_winner(board, "X")
        and not check_winner(board, "O")
    )


def switch_player(player):
    if player not in ("X", "O"):
        raise ValueError("Invalid player")
    return "O" if player == "X" else "X"


def get_game_result(board):
    if check_winner(board, "X"):
        return "X"
    if check_winner(board, "O"):
        return "O"
    if is_draw(board):
        return "Draw"
    return None


def play_game():
    board = init_board()
    player = "X"
    while True:
        display_board(board)
        while True:
            try:
                i = int(input(f"Player {player}, enter valid move between (1-9): ")) - 1

                if is_valid_move(board, i):
                    break
                else:
                    print("Invalid move. Try again")

            except ValueError:
                print("Please enter valid number.")

        make_move(board, i, player)

        res = get_game_result(board)

        if res is not None:
            display_board(board)
            if res == "Draw":
                print("It's a Draw")
            else:
                print(f"{res} Wins!!!")
            break

        player = switch_player(player)

play_game()
