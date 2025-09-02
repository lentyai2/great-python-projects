from model import Prediction
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error
from sklearn.model_selection import train_test_split


def make_prediction(inputs: list[float], outputs: list[float], input_value: float, plot: bool = False) -> Prediction:
  if len(inputs) != len(outputs):
    raise Exception('Inputs and outputs must have the same length')
  
  # Create a dataframe for our data
  df = pd.DataFrame({'input': inputs, 'output': outputs})

  # Reshape the data using Numpy (X: Inputs, y: Outputs)
  x = np.array(df['input']).reshape(-1, 1)
  y = np.array(df['output']).reshape(-1, 1)

  # Split data into training model
  train_X, test_X, train_Y, test_Y = train_test_split(x, y, test_size=0.2, random_state=0)

  # Initialize the model and test it
  model = LinearRegression()
  model.fit(train_X, train_Y)

  # Prediction
  y_prediction = model.predict([[input_value]])
  y_line = model.predict(x)

  # Testing fpr accuracy
  y_test_prediction = model.predict(test_X)

  # Plot
  if plot:
    display_plot(inputs=x, outputs=y, y_line=y_line)

  return Prediction(value=y_prediction[0][0], 
                    r2_score=r2_score(test_Y, y_test_prediction), 
                    slope=model.coef_[0][0], 
                    intercept=model.intercept_[0], 
                    mean_absolute_error=mean_absolute_error(test_Y, y_test_prediction))

def display_plot(inputs: list[float], outputs: list[float], y_line) -> None:      
    plt.scatter(inputs, outputs, s=12)
    plt.xlabel("Inputs")
    plt.ylabel("Outputs")
    plt.plot(inputs, y_line, color='red')
    plt.show()


if __name__ == "__main__":
  # Create some sample data
  years: list[int] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
  earnings: list[int] = [1000, 800, 2000, 1500, 3400, 3700, 4000, 3800, 5000, 4800]
  my_input: int = 15

  # Create a prediction
  prediction: Prediction = make_prediction(inputs=years, outputs=earnings, input_value=my_input, plot=True)
  print('Input:', my_input)
  print(prediction)