import os
import requests


def get_extension(image_url: str) -> str:
    extensions: list[str] = ['.png', '.jpg', '.jpeg', '.gif']
    for ext in extensions:
        if ext in image_url:
            return ext
        
def download_image(image_url: str, name: str, folder: str = None):
    if ext:= get_extension(image_url):
      if folder:
          image_name: str = f'{folder}/{name}{ext}'
      else:
          image_name: str = f'{name}{ext}'
    else:
        raise Exception("Image extension could not be located...")
    
    #check if the name already exists
    if os.path.isfile(image_name):
        raise Exception("File name already exists.")
    
    #Download image
    try:
        image_content: bytes = requests.get(image_url).content
        with open(image_name, 'wb') as handler: #'wb' right bytes mode
          handler.write(image_content)
          print(f"Downloaded: '{image_name}' successfully!  ")
    except Exception as e:
        print(f"Error downloading image: {e}")  



if __name__ == "__main__":
  input_url: str = input("Enter the image URL: ")
  input_folder: str = input("What you want to name the image (without extension)?: ")
  print("Downloading...")
  download_image(input_url, input_folder)
