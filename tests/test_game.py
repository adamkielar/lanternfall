import io
import unittest

from lanternfall.game import HEIGHT, PLAYER, Game, main


class GameTest(unittest.TestCase):
    def test_the_player_starts_inside_the_west_opening(self):
        game = Game()
        self.assertEqual((game.x, game.y), (1, HEIGHT // 2))

    def test_a_move_onto_floor_counts_a_turn(self):
        game = Game()
        game.step("d")
        self.assertEqual((game.x, game.turns), (2, 1))

    def test_a_wall_stops_the_player_and_costs_no_turn(self):
        game = Game(x=1, y=1)
        game.step("w")
        self.assertEqual((game.x, game.y, game.turns), (1, 1, 0))

    def test_the_player_is_drawn_where_it_stands(self):
        game = Game()
        self.assertEqual(game.draw().splitlines()[game.y][game.x], PLAYER)

    def test_piped_keys_play_a_session(self):
        out = io.StringIO()
        self.assertEqual(main(io.StringIO("dd\ns\nq\nd\n"), out), 0)
        self.assertIn("turn 3", out.getvalue())
        self.assertNotIn("turn 4", out.getvalue())


if __name__ == "__main__":
    unittest.main()
