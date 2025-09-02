import random

def roll_dice(amount: int =2) -> list[int]:
  if amount <= 0:
    raise ValueError("Amount of dice must be greater than zero.")
  
  rolls: list[int] = []
  for i in range(amount):
    random_roll: int = random.randint(1, 6)
    rolls.append(random_roll)
  return rolls

def main():
  
  while True:
    try:
      user_input: str = input("How many dice do you want to roll? (or 'q' to quit): ")
      if user_input.lower() == 'q':
        break
      num_dice: int = int(user_input)
      results: list[int] = roll_dice(num_dice)
      print(f"Rolled {num_dice} dice: {results}")
    except ValueError as e:
      print(f"Invalid input: {e}")

# if __name__ == '__main__':
main()