from flask import Flask, request
from random import randint, choice
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    phrases: list[str] = ["Hello, World!", "Welcome to the API", "Enjoy your stay!"]
    return {"message": choice(phrases), 'date': datetime.now().isoformat()}

@app.route('/api/random')
def random_number():
    number_input = request.args.get('number', default=1, type=int)
    text_input = request.args.get('text', default='default text', type=str)

    if isinstance(number_input, int) and number_input > 0:
        return {
            'input': number_input,
            'text': text_input,
            'random': randint(0, number_input),
            'date': datetime.now().isoformat()
        }
    else:
        return {'Error': 'Invalid input - enter only numbers'}


@app.route('/api/coinflip')
def coin_flip():
    return {"result": choice(["heads", "tails"])}

@app.route('/api/datetime')
def current_datetime():
    return {"datetime": datetime.now().isoformat()}

if __name__ == '__main__':
    app.run(debug=True)
    