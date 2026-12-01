from board import Board

class Game:
    def __init__(self, current_turn: int = 0):
        self.current_turn = current_turn
        self.board = Board()

    def is_X_turn(self) -> bool:
        pass

    def restart_game(self) -> None:
        pass
    