from tic_tac_toe import TicTacToe
from player import Player

player1 = Player("James")
player2 = Player("Bob")
game = TicTacToe(player1, player2)
game.start()
