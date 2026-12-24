"""A terminal four-in-a-row exercise with two inexpensive starter opponents."""
import argparse
import random

ROWS = 6
COLUMNS = 7
EMPTY = 0


def new_board():
    return tuple((EMPTY,) * COLUMNS for _ in range(ROWS))


def legal_moves(board):
    return [column for column, cell in enumerate(board[0]) if cell == EMPTY]


def play(board, column, player):
    if player not in (1, 2) or column not in legal_moves(board):
        raise ValueError("Invalid player or column")
    updated = [list(row) for row in board]
    for row in reversed(updated):
        if row[column] == EMPTY:
            row[column] = player
            break
    return tuple(tuple(row) for row in updated)


def winner(board):
    for row in range(ROWS):
        for column in range(COLUMNS):
            player = board[row][column]
            if not player:
                continue
            for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
                end_row, end_column = row + 3 * dr, column + 3 * dc
                if 0 <= end_row < ROWS and 0 <= end_column < COLUMNS:
                    if all(board[row + offset * dr][column + offset * dc] == player
                           for offset in range(1, 4)):
                        return player
    return EMPTY


def random_move(board, player, rng):
    return rng.choice(legal_moves(board))


def center_move(board, player, rng):
    return min(legal_moves(board), key=lambda column: (abs(column - COLUMNS // 2), column))


def match(first, second, seed):
    board = new_board()
    rng = random.Random(seed)
    player = 1
    for turns in range(1, ROWS * COLUMNS + 1):
        agent = first if player == 1 else second
        board = play(board, agent(board, player, rng), player)
        if winner(board):
            return player, turns
        player = 3 - player
    return EMPTY, ROWS * COLUMNS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=440)
    args = parser.parse_args()
    for first, second in ((random_move, center_move), (center_move, random_move)):
        result, turns = match(first, second, args.seed)
        print(f"{first.__name__} vs {second.__name__}: winner={result}, turns={turns}")


if __name__ == "__main__":
    main()
