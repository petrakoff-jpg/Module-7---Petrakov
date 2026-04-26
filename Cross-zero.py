def print_board(board):
    """
    This function correctly displays the matrix that we are
    passing to it in the form of a 3x3 playing field.
    """
    print('Текущее состояние поля:')
    print(f'  0 1 2')
    for i in range(3):
        print(f'{i} {board[i][0]} {board[i][1]} {board[i][2]}')
    print()

def define_winner(board):
    """
    This function determines the current state of the playing field
    and determines whether there are three identical symbols standing in a row or diagonally.
    If this condition is met, the function returns the symbol (the winner), otherwise it returns None.
    :param board: Matrix
    :return: A symbol if the condition is met, and nothing else.
    """
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != '-':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != '-':
            return board[0][i]

    if board[0][0] == board[1][1] == board[2][2] != '-':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != '-':
        return board[0][2]

    return None

def define_draw(board):
    """
    This function determines whether there are any free zones on the playing field.
    :param board: Matrix
    :return: If there are no empty zones, returns True, otherwise False.
    """
    for row in board:
        if '-' in row:
            return False
    return True

def checking_the_values(board):
    """
    This function is used to check whether the coordinates are entered correctly.
    The function checks their number, whether the entered coordinates are numbers,
    whether they satisfy the conditions 0 <= x <= 2 and 0 <= y <= 2,
    and whether the cell is empty.
    If any of the conditions do not match the entered variables,
    the user is prompted to enter the coordinates again.
    :param board: Current game board
    :return: coordinates: (row, col)
    """
    while True:
        coordinates = input('Введите координаты: ').split()
        if len(coordinates) != 2:
            print('Введите 2 координаты!')
            continue

        if (coordinates[0].isdigit() == False) or (coordinates[1].isdigit() == False):
            print('Вы ввели не числа! Попробуйте снова.')
            continue

        row, col = map(int, coordinates)
        if (row < 0 or row > 2) or (col < 0 or col > 2):
            print('Введите значения в диапазоне [0, 2]!')
            continue

        # Проверка, что ячейка свободна
        if board[row][col] != '-':
            print('Эта ячейка уже занята! Выберите другие координаты.')
            continue

        return row, col

print("Добро пожаловать в игру: <<Крестики-нолики>>")
print("Правила игры: Кто составит 3 символа Х или О в ряд первым - тот побеждает")
print("Координаты необходимо вводить через пробел, значения должны быть в диапазоне от 0 до 2 и указываются в формате: 1 1\n")

board = [['-' for _ in range(3)] for _ in range(3)]
print_board(board)
player = 'X'
print(f'Игру начинает игрок с символом {player}')

while True:
    row, col = checking_the_values(board)  # Передаём доску в функцию
    board[row][col] = player
    print_board(board)

    winner = define_winner(board)
    if winner is not None:
        print(f'Победил игрок с символом {winner}')
        break

    if define_draw(board):
        print('Ничья')
        break

    player = 'O' if player == 'X' else 'X'
    print(f'Ход переходит к игроку с символом {player}')
