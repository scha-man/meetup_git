def print_board(board):
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")

def check_win(board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Columns
        [0, 4, 8], [2, 4, 6]             # Diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def check_draw(board):
    return all(cell in ['X', 'O'] for cell in board)

def play_game():
    board = ['0', '1', '2', '3', '4', '5', '6', '7', '8']
    current_player = 'X'

    while True:
        print_board(board)
        try:
            move = input(f"Player {current_player}, enter your move (0-8): ")
        except EOFError:
            break

        try:
            move = int(move)
            if move < 0 or move > 8:
                print("Invalid move. Please enter a number between 0 and 8.")
                continue
            if board[move] in ['X', 'O']:
                print("Cell already taken. Choose another one.")
                continue
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        board[move] = current_player

        if check_win(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            break

        if check_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    play_game()