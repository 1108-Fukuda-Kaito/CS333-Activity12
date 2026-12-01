import unittest
from board import Board

class TestBoard(unittest.TestCase):
    def test_board_is_created(self):
        boardTest = Board()
        self.assertEqual(boardTest.board, ["1", "2", "3", "4", "5", "6", "7", "8", "9"])

    def test_board_passed_in(self):
        passedBoard = Board(["1", "1", "1", "1", "1", "1", "1", "1", "1"])
        self.assertEqual(passedBoard.board, ["1", "1", "1", "1", "1", "1", "1", "1", "1"])

    def test_is_draw(self):
        test_draw = Board(["X", "X", "O", "O", "X", "X", "X", "O", "O"])
        self.assertEqual(test_draw.is_draw(), True)

    def test_is_no_draw(self):
        test_no_draw = Board()
        self.assertEqual(test_no_draw.is_draw(), False)

    def test_vertical_win(self):
        vertical_win = Board(["X", "2", "3", "X", "5", "6", "X", "8", "9"])
        self.assertEqual(vertical_win.is_winner(), True)

    def test_horizontal_win(self):
        horizontal_win = Board(["X", "X", "X", "4", "5", "6", "7", "8", "9"])
        self.assertEqual(horizontal_win.is_winner(), True)

    def test_diagonal_win(self):
        diagonal_win = Board(["X", "2", "3", "4", "X", "6", "7", "8", "X"])
        self.assertEqual(diagonal_win.is_winner(), True)

    def test_no_winner(self):
        no_winner = Board()
        self.assertEqual(no_winner.is_winner(), False)

    def test_display_board(self):
        test_board = Board()
        self.assertEqual(test_board.display_board(), "1 2 3 \n4 5 6 \n7 8 9 ")

    def test_place_marker(self):
        test_board = Board()
        test_board.place_marker("X", 1)
        self.assertEqual(test_board.board[0], "X") # MADE CHANGES

    

if __name__ == '__main__':
    unittest.main()