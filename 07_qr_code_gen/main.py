import qrcode

class MyQR: 
  def __init__(self, size: int, padding: int):
    self.qr = qrcode.QRCode(
        version=size,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=padding,
    )

  def create_qr(self, file_name: str, fg: str, bg: str):
    user_input: str = input("Enter the data for the QR code (URL, text, etc.): ")
    try:
      self.qr.add_data(user_input)
      self.qr.make(fit=True)
      img = self.qr.make_image(fill_color=fg, back_color=bg)
      img.save(file_name)
      print(f"QR code created successfully! {file_name}")
    except Exception as e:
      print(f"Error creating QR code: {e}")

def main():
    qr_generator = MyQR(size=1, padding=4)
    qr_generator.create_qr("qr_code.png", fg="yellow", bg="blue")

if __name__ == "__main__":
    main()

