import itertools
import string
import time

def common_guess(word: str) -> str | None:
  with open('words.text', 'r') as words:
    word_list: list[str] = words.read().splitlines()
    # for w in word_list:
    #   if w == word:
    #     return w
  for i, match in enumerate(word_list, start=1):
    if match == word:
      return f'Common match found: {match} (#{i})'

def brute_force_guess(word: str, length: int, digits: bool = False, symbols: bool = False) -> str | None:

  charset = string.ascii_lowercase
  if digits:
    charset += string.digits
  if symbols:
    charset += string.punctuation

  attempts = 0
  for attempt in itertools.product(charset, repeat=length):
    guess = ''.join(attempt)
    attempts += 1
    if guess == word:
      return f'Brute force match found: {guess} (Attempts: {attempts})'

  return None

def main():
  print("Searching...")
  password: str  = 'abc123'
  start_time: float = time.perf_counter()
  if common_match:=common_guess(password):
    print(common_match)
  else:
    for i in range(3,6):
      if brute_force_match:=brute_force_guess(password, i, digits=True, symbols=False):
        print(brute_force_match)
        break
    if brute_force_match:=brute_force_guess(password, len(password), digits=True, symbols=False):
      print(brute_force_match)
    else: 
      print("No match found.")

  end_time: float = time.perf_counter()
  print(f"Total time taken: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
  main()
