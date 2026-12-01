import unittest
from game import Game

class TestGame(unittest.TestCase):
    def test_is_X_turn(self):
        x_turn = Game(0)
        self.assertEqual(x_turn.is_X_turn(), True)

    def test_is_not_X_turn(self):
        o_turn = Game(1)
        self.assertEqual(o_turn.is_X_turn(), False)

    def test_restart_game(self):
        test_game = Game()
        test_game.restart_game()
        self.assertEqual(test_game.board.board, ["1", "2", "3", "4", "5", "6", "7", "8", "9"]) #Made changes

    # new requirments
    def test_increment_games_played(self):
        test_game = Game()
        test_game.increment_games_played()
        self.assertEqual(test_game.games_played, 1)

if __name__ == '__main__':
    unittest.main()
    
    
