from difflib import get_close_matches

def get_best_match(user_question: str, questions: list[str]) -> str | None:
    questions: list[str] = [q.lower() for q in questions]
    matches: list[str] = get_close_matches(user_question.lower(), questions, n=1, cutoff=0.6)
    return matches[0] if matches else None

def chatbot(knowledge: dict[str, str]) -> None:
    while True:
        user_input: str = input("You: ")
        best_match: str | None = get_best_match(user_input, knowledge.keys())
        if answer := knowledge.get(best_match):
          print(f"Bot: {answer}")
        else:
          print("Bot: I'm sorry, I don't understand.")

if __name__ == "__main__":
  brain: dict = {'hello': 'Hey there!',
                   'how are you?': 'I am good, thanks!',
                   'do you know what the time is?': 'Not at all!',
                   'what time is it?': 'No clue!',
                   'what can you do?': 'I can answer questions!',
                   'ok': 'Great.'}

  chatbot(knowledge=brain)