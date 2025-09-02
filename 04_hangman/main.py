from random import choice

def run_game():
  word: str = choice(["python", "java", "kotlin", "javascript"])
  username: str = input("Enter your name: ")
  print(f"Welcome {username}! Let's play Hangman.")
  # The game logic will go here
  #Setup
  guessed: str = ""
  tries: int = 3

  while tries > 0:
     blanks: int = 0
     print("Word: ", end="")
     for char in word:
         if char in guessed:
             print(char, end="")
         else:
             print("_", end="")
             blanks += 1
     print() # Add a newline for better readability

     if blanks == 0:
         print(f"Congratulations {username}! You've guessed the word: {word}")
         break

     guess: str = input("Guess a letter: ")
     if guess in guessed:
         print("You've already guessed that letter.")
     elif guess in word:
         print("Good guess!")
     else:
         print("Wrong guess.")
         tries -= 1
     guessed += guess

if __name__ == '__main__':
    run_game()