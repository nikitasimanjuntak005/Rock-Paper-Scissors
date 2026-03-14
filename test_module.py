import unittest
from RPS_game import play, quincy, abbey, kris, mrugesh
from RPS import player


class UnitTests(unittest.TestCase):

    def test_quincy(self):
        self.assertTrue(play(player, quincy, 1000) > 60)

    def test_abbey(self):
        self.assertTrue(play(player, abbey, 1000) > 60)

    def test_kris(self):
        self.assertTrue(play(player, kris, 1000) > 60)

    def test_mrugesh(self):
        self.assertTrue(play(player, mrugesh, 1000) > 60)


if __name__ == "__main__":
    unittest.main()