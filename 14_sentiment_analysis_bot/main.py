from textblob import TextBlob
from dataclasses import dataclass



@dataclass
class Mood:
    emoji: str
    sentiment: float

def get_mood(input_text: str, *, sensitivity: float) -> Mood:
    polarity: float = TextBlob(input_text).sentiment.polarity
    friendly_threshold: float = sensitivity
    hostile_threshold: float = -sensitivity

    if polarity >= friendly_threshold:
      return Mood(emoji="😊", sentiment=polarity)
    elif polarity <= hostile_threshold:
      return Mood(emoji="😢", sentiment=polarity)
    else:
      return Mood(emoji="😐", sentiment=polarity)
    
def run_bot():
    print("Enter some text to get a sentiment analysis back: ")
    while True:
       user_input: str = input("You: ")
       mood: Mood = get_mood(user_input, sensitivity=0.6)
       print(f"Bot: {mood.emoji} (sentiment: {mood.sentiment:.2f})")
       
if __name__ == "__main__":
    run_bot()