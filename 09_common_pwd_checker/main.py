def check_password(password: str) -> None:
  with (open('passwords.text', 'r')) as file:
    common_passwords: list[str] = file.read().splitlines()
    print(common_passwords)
    if password.lower() in common_passwords:
      print(f"The password '{password}' is common and insecure.")
    else:
      print(f"The password '{password}' is not common.")

def main():
  user_password: str = input("Enter a password to check: ")
  check_password(user_password)

if __name__ == "__main__":
  main()

  