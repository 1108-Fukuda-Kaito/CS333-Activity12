from board import Board

class Game:
    def __init__(self, current_turn: int = 0):
        self.current_turn = current_turn
        self.board = Board()

    def is_X_turn(self):
        if self.current_turn%2==0:
            return True
        else:
            return False

    def restart_game(self):
        counter = 0
        for x in self.board.board:
            self.board.board[counter] = str(counter+1) #made changes to test
            counter +=1
    