import math
import random

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]  # 3x3 board represented as list
        self.current_winner = None
    
    def print_board(self):
        """Print the current board state"""
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')
    
    def print_board_nums(self):
        """Print board with position numbers (0-8) for reference"""
        number_board = [[str(i) for i in range(j*3, (j+1)*3)] for j in range(3)]
        for row in number_board:
            print('| ' + ' | '.join(row) + ' |')
    
    def available_moves(self):
        """Return list of available positions"""
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    
    def empty_squares(self):
        """Check if there are empty squares"""
        return ' ' in self.board
    
    def num_empty_squares(self):
        """Count empty squares"""
        return self.board.count(' ')
    
    def make_move(self, square, letter):
        """Make a move on the board"""
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False
    
    def winner(self, square, letter):
        """Check if the move resulted in a win"""
        # Check row
        row_ind = square // 3
        row = self.board[row_ind*3:(row_ind+1)*3]
        if all([spot == letter for spot in row]):
            return True
        
        # Check column
        col_ind = square % 3
        column = [self.board[col_ind+i*3] for i in range(3)]
        if all([spot == letter for spot in column]):
            return True
        
        # Check diagonals
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([spot == letter for spot in diagonal2]):
                return True
        
        return False


class MinimaxAI:
    def __init__(self, letter):
        self.letter = letter
        self.opponent_letter = 'O' if letter == 'X' else 'X'
    
    def get_move(self, game):
        """Get the best move using minimax algorithm"""
        if len(game.available_moves()) == 9:
            # First move: choose center or corner randomly
            return random.choice([0, 2, 4, 6, 8])
        
        # Get best move using minimax
        best_score = -math.inf
        best_move = None
        
        for move in game.available_moves():
            # Try the move
            game.make_move(move, self.letter)
            
            # Calculate score using minimax
            score = self.minimax(game, 0, False)
            
            # Undo the move
            game.board[move] = ' '
            game.current_winner = None
            
            # Update best move
            if score > best_score:
                best_score = score
                best_move = move
        
        return best_move
    
    def minimax(self, state, depth, is_maximizing):
        """
        Minimax algorithm implementation
        Returns:
        1 if AI wins
        -1 if AI loses
        0 if draw
        """
        # Base cases
        if state.current_winner == self.letter:
            return 1
        elif state.current_winner == self.opponent_letter:
            return -1
        elif not state.empty_squares():
            return 0
        
        if is_maximizing:
            # AI's turn (maximizing)
            best_score = -math.inf
            for move in state.available_moves():
                state.make_move(move, self.letter)
                score = self.minimax(state, depth + 1, False)
                state.board[move] = ' '
                state.current_winner = None
                best_score = max(score, best_score)
            return best_score
        else:
            # Opponent's turn (minimizing)
            best_score = math.inf
            for move in state.available_moves():
                state.make_move(move, self.opponent_letter)
                score = self.minimax(state, depth + 1, True)
                state.board[move] = ' '
                state.current_winner = None
                best_score = min(score, best_score)
            return best_score


class HumanPlayer:
    def __init__(self, letter):
        self.letter = letter
    
    def get_move(self, game):
        """Get valid move from human player"""
        valid_square = False
        val = None
        
        while not valid_square:
            square = input(f"{self.letter}'s turn. Input move (0-8): ")
            
            try:
                val = int(square)
                if val not in game.available_moves():
                    raise ValueError
                valid_square = True
            except ValueError:
                print("Invalid square. Try again.")
        
        return val


def play_game():
    """Main game loop"""
    # Game setup
    print("Welcome to Tic-Tac-Toe!")
    print("You'll play against an unbeatable AI (Minimax algorithm)")
    print("\nBoard positions:")
    TicTacToe().print_board_nums()
    print("\n" + "="*30 + "\n")
    
    # Choose player's letter
    while True:
        choice = input("Do you want to be X or O? ").upper()
        if choice in ['X', 'O']:
            break
        print("Please enter X or O")
    
    # Initialize players
    if choice == 'X':
        human = HumanPlayer('X')
        ai = MinimaxAI('O')
    else:
        human = HumanPlayer('O')
        ai = MinimaxAI('X')
    
    game = TicTacToe()
    
    # Randomly decide who goes first
    if random.choice([True, False]):
        print("\nAI goes first!")
        current_player = ai
    else:
        print("\nYou go first!")
        current_player = human
    
    # Game loop
    while game.empty_squares():
        # Get move
        move = current_player.get_move(game)
        
        # Make move
        game.make_move(move, current_player.letter)
        
        # Print board
        print("\n" + "="*30)
        game.print_board()
        print("="*30 + "\n")
        
        # Check for win or draw
        if game.current_winner:
            if current_player == human:
                print("Congratulations! You won! (How? 🤔)")
            else:
                print("AI wins! Better luck next time! 🤖")
            break
        
        # Switch players
        current_player = ai if current_player == human else human
        
        # Check for draw
        if not game.empty_squares() and not game.current_winner:
            print("It's a draw! 🤝")
            break


def play_with_difficulty():
    """Alternative game mode with adjustable difficulty"""
    print("Welcome to Tic-Tac-Toe with adjustable difficulty!")
    print("\nBoard positions:")
    TicTacToe().print_board_nums()
    
    while True:
        print("\nDifficulty levels:")
        print("1. Easy (Random moves)")
        print("2. Medium (Some smart moves)")
        print("3. Hard (Minimax - Unbeatable)")
        
        difficulty = input("Choose difficulty (1-3): ")
        if difficulty in ['1', '2', '3']:
            break
        print("Invalid choice!")
    
    human = HumanPlayer('X')
    
    if difficulty == '1':
        from easy_ai import EasyAI
        ai = EasyAI('O')
    elif difficulty == '2':
        from medium_ai import MediumAI
        ai = MediumAI('O')
    else:
        ai = MinimaxAI('O')
    
    game = TicTacToe()
    
    # Human goes first
    current_player = human
    
    while game.empty_squares():
        move = current_player.get_move(game)
        game.make_move(move, current_player.letter)
        
        print("\n" + "="*30)
        game.print_board()
        print("="*30 + "\n")
        
        if game.current_winner:
            if current_player == human:
                print("You win! 🎉")
            else:
                print("AI wins! 🤖")
            break
        
        current_player = ai if current_player == human else human
        
        if not game.empty_squares() and not game.current_winner:
            print("It's a draw! 🤝")
            break


class EasyAI:
    """Simple AI that makes random moves"""
    def __init__(self, letter):
        self.letter = letter
    
    def get_move(self, game):
        moves = game.available_moves()
        return random.choice(moves)


class MediumAI:
    """Medium difficulty AI that blocks wins"""
    def __init__(self, letter):
        self.letter = letter
        self.opponent_letter = 'X' if letter == 'O' else 'O'
    
    def get_move(self, game):
        # Try to win
        for move in game.available_moves():
            game.make_move(move, self.letter)
            if game.current_winner:
                game.board[move] = ' '
                game.current_winner = None
                return move
            game.board[move] = ' '
        
        # Block opponent win
        for move in game.available_moves():
            game.make_move(move, self.opponent_letter)
            if game.current_winner:
                game.board[move] = ' '
                game.current_winner = None
                return move
            game.board[move] = ' '
        
        # Take center if available
        if 4 in game.available_moves():
            return 4
        
        # Take corners
        corners = [0, 2, 6, 8]
        available_corners = [c for c in corners if c in game.available_moves()]
        if available_corners:
            return random.choice(available_corners)
        
        # Random move
        return random.choice(game.available_moves())


if __name__ == "__main__":
    print("="*40)
    print("     TIC-TAC-TOE WITH UNBEATABLE AI")
    print("="*40)
    
    while True:
        print("\nGame Modes:")
        print("1. Standard Mode (Human vs Unbeatable AI)")
        print("2. Difficulty Levels (Easy/Medium/Hard)")
        print("3. Quit")
        
        choice = input("\nChoose option (1-3): ")
        
        if choice == '1':
            play_game()
        elif choice == '2':
            play_with_difficulty()
        elif choice == '3':
            print("Thanks for playing! Goodbye!")
            break
        else:
            print("Invalid choice!")
        
        # Ask to play again
        play_again = input("\nPlay again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing! Goodbye!")
            break