from random import randint

lower_num, higher_num = 1, 10
random_number: int = randint(lower_num, higher_num)
print(f"Guess number between {lower_num} and {higher_num} ")

guesses = 0
while guesses < 5:
  try:
    user_guess = int(input(f"Enter your guess ({lower_num}-{higher_num}): "))
  except ValueError:
    print("Invalid input. Please enter a number.")
    continue

  if user_guess == random_number:
    print("Congratulations! You guessed the number.")
    break
  elif user_guess < random_number:
    print("Too low! Try again.")
  else:
    print("Too high! Try again.")
  
  guesses += 1

