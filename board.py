class Board:
    def __init__(self, board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]):
        self.board = board

    def is_winner(self) -> bool:
        winning_rows = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6)
        ]
        for win in winning_rows:
            if self.board[win[0]] == self.board[win[1]] == self.board[win[2]]:
                return True
        return False

    def is_draw(self) -> bool:
        for mark in self.board:
            if mark != "X" and mark != "O":
                return False
        if self.is_winner() == False:
            return True
        return False

    def display_board(self):
        counter = 0
        result = ""
        for x in self.board:
            counter+=1
            result += (x + " ")
            if counter%3==0 and counter<9:
                result += "\n"
        return result

    def place_marker(self, player, placement): # made changes to the checker
        self.board[placement-1] = player