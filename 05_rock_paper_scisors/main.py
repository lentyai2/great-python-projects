import random
import sys

class RPS:
  def __init__(self):
      self.moves = {"rock": "👊", "paper": "✋", "scissors": "✌️"}
      self.valid_moves = list(self.moves.keys())

  def play(self):
      user_move: str = input(f"Enter your move ({', '.join(self.valid_moves)}): ").lower()
      if user_move not in self.valid_moves:
          print("Invalid move. Please try again.")
          return self.play()

      computer_move: str = random.choice(self.valid_moves)
      print(f"Computer chose: {computer_move}")

      

  def display_moves(self, user_move: str, computer_move: str):
      print('----')
      print(f"You chose: {self.moves[user_move]}")
      print(f"Computer chose: {self.moves[computer_move]}")
      print('----')

  def check_move(self, user_move: str, computer_move: str):
      if user_move == computer_move:
          print("It's a tie!")
      elif (user_move == "rock" and computer_move == "scissors") or \
           (user_move == "paper" and computer_move == "rock") or \
           (user_move == "scissors" and computer_move == "paper"):
          print("You win!")
      else:
          print("You lose!")

if __name__ == "__main__":
    game = RPS()
    game.play()