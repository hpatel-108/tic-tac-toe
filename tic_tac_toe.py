from player import Player
class TicTacToe:
    def __init__(self, player1: Player, player2: Player) -> None:
        self.player1 = player1
        self.player2 = player2
        self.player1.symbol = "x"
        self.player2.symbol = "o"
        self.board = [["1"], ["2"], ["3"],
                      ["4"], ["5"], ["6"],
                      ["7"], ["8"], ["9"]]
        self.current_player = self.player1
        self.turns = 0

    def start(self):
        print(f"\nWelcome to TicTacToe\n")

        new_game = "y"
        while new_game == "y":
            self.reset_game()
            self.display_board()
            print(f"Positions are numbered on the board. Player1 will start.\n")

            winner = None
            tie = False
            while winner is None and tie is False:
                self.make_move()
                self.display_board()
                winner = self.check_winner()
                tie = self.check_tie()

                if winner is None:
                    self.switch_player()

            if winner is not None:
                winner.wins += 1
                print(f"Congrats {winner.name}, you won!!!\n")
            else:
                print(f"It was a tie...\n")

            new_game = input("Play a new game (y/n): ")
            while new_game not in ["y", "n"]:
                new_game = input("Play a new game (y/n): ")

        print(f"\nThank you for playing\n")
        print("Here are the scores")
        print(f"-------------------")
        print(f"{self.player1.name}: {self.player1.wins} wins") 
        print(f"{self.player2.name}: {self.player2.wins} wins\n")
            
    def display_board(self):
        print(f"\n {self.board[0][0]} | {self.board[1][0]} | {self.board[2][0]} ")
        print("---+---+---")
        print(f" {self.board[3][0]} | {self.board[4][0]} | {self.board[5][0]} ")
        print("---+---+---")
        print(f" {self.board[6][0]} | {self.board[7][0]} | {self.board[8][0]} \n")

    def make_move(self):
        position = input("Enter a position: ")

        while not position.isdigit() or int(position) not in range(1, 10) or self.board[int(position) - 1][0] != position:
            position = input("Invalid, Enter a position: ")

        self.board[int(position) - 1][0] = self.current_player.symbol
        self.turns += 1

    def switch_player(self):
        if self.current_player == self.player1:
            self.current_player = self.player2
        else:
            self.current_player = self.player1

    def check_winner(self):
        combinations = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                       (0, 3, 6), (1, 4, 7), (2, 5, 8),
                       (0, 4, 8), (2, 4, 6)]
        for combination in combinations:
            x, y, z = combination
            if self.board[x][0] == self.board[y][0] == self.board[z][0]:
                if self.board[x][0] == self.current_player.symbol:
                    return self.current_player
        return None

    def check_tie(self):
        if self.turns == 9:
            return True
        return False

    def reset_game(self):
        self.board = [["1"], ["2"], ["3"],
                      ["4"], ["5"], ["6"],
                      ["7"], ["8"], ["9"]]
        self.current_player = self.player1
        self.turns = 0
