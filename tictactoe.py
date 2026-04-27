"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)

    # checking with parity whose turn it is
    return O if x_count > o_count else X


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    actions = set()
    for i in range(3):
        for j in range(3):
            # EMPTY_CELL -->> possible valid move
            if board[i][j] == EMPTY:
                actions.add((i, j))

    return actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    # unpacking action
    i, j = action

    # validity checking for i
    valid_i = i >= 0 and i <= 2

    # validity checking for j
    valid_j = j >= 0 and j <= 2

    # validity checking for both (i, j)
    valid_index = valid_i and valid_j

    # checking for INVALID_INDEX or ILLEGAL_MOVE
    if not valid_index or board[i][j] != EMPTY:
        raise Exception("INVALID_INDEX or ILLEGAL_MOVE")

    # deep copying everything
    new_board = [row.copy() for row in board]

    # writing the move on the copied board
    new_board[i][j] = player(board)

    # returing the resulting board after playing the move
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # adding the rows
    lines = [row for row in board]

    # adding the columns
    for c in range(3):
        lines.append([board[0][c], board[1][c], board[2][c]])

    # adding the diagonals
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    # checking if any row, column or diagonal has 3 IN A ROW
    for line in lines:
        if line == [X, X, X]:
            return X

        if line == [O, O, O]:
            return O

    # no 3 IN A ROW is found
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # no winner -->> INCOMPLETE or DRAW
    if winner(board) == None:

        # EMPTY cell -->> INCOMPLETE
        for row in board:
            if EMPTY in row:
                return False

    # Winner != None or NO_EMPTY_CELL -->> GAME_OVER
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    w = winner(board)

    if w == X:
        return 1

    if w == O:
        return -1

    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None

    turn = player(board)
    best_move = None

    if turn == X:
        max_val = -math.inf

        for action in actions(board):

            # min_value -->> after action -->> resulting board -->> O's turn
            value = min_value(result(board, action))

            if value == 1:
                return action

            if value > max_val:
                max_val = value
                best_move = action

    else:
        min_val = math.inf

        for action in actions(board):

            # max_value --> after action --> resulting board -->> 1's turn
            value = max_value(result(board, action))

            if value == -1:
                return action

            if value < min_val:
                min_val = value
                best_move = action

    return best_move


def max_value(board):
    # GAME_OVER -->> return score
    if terminal(board):
        return utility(board)

    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action)))

        # early pruning
        if v == 1:
            return 1

    return v


def min_value(board):
    # GAME_OVER -->> return score
    if terminal(board):
        return utility(board)

    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action)))

        # early pruning
        if v == -1:
            return -1

    return v
