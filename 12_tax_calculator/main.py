import customtkinter as ctk # type: ignore

class TaxCalculator():
    def __init__(self):
        self.window = ctk.CTk()
        self.window.title("Tax Calculator")
        self.window.geometry("400x300")
        self.window.resizable(False, False)

        #Intialize our wndow
        self.padding: dict = { 'padx': 10, 'pady': 10 }

        # Income label and entry
        self.income_label = ctk.CTkLabel(self.window, text="Enter your income:")
        self.income_label.grid(row=0, column=0, padx=self.padding['padx'], pady=self.padding['pady'])

        self.income_entry = ctk.CTkEntry(self.window)
        self.income_entry.grid(row=0, column=1, padx=self.padding['padx'], pady=self.padding['pady'])

        # Tax label and entry
        self.tax_label = ctk.CTkLabel(self.window, text="Enter your tax rate:")
        self.tax_label.grid(row=1, column=0, padx=self.padding['padx'], pady=self.padding['pady'])

        self.tax_entry = ctk.CTkEntry(self.window)
        self.tax_entry.grid(row=1, column=1, padx=self.padding['padx'], pady=self.padding['pady'])

        # Result label and entry
        self.result_label = ctk.CTkLabel(self.window, text="Tax Result:")
        # self.result_label.grid(row=2, column=0, columnspan=2, padx=self.padding['padx'], pady=self.padding['pady'])
        self.result_label.grid(row=2, column=0, padx=self.padding['padx'], pady=self.padding['pady']) 
        self.result_entry = ctk.CTkEntry(self.window)
        self.result_entry.grid(row=2, column=1, padx=self.padding['padx'], pady=self.padding['pady'])

        self.calculate_button = ctk.CTkButton(self.window, text="Calculate Tax", command=self.calculate_tax)
        self.calculate_button.grid(row=3, column=0, columnspan=2, padx=self.padding['padx'], pady=self.padding['pady'])

        #AI
        # self.result_entry.configure(state='readonly')
        # self.result_entry.insert(0, "0")
        # self.result_label = ctk.CTkLabel(self.window, text="")
        # self.result_label.grid(row=2, column=0, columnspan=2, padx=self.padding['padx'], pady=self.padding['pady'])

    def update_result(self, text: str):
        # self.result_entry.configure(state='normal')
        self.result_entry.delete(0, ctk.END)
        self.result_entry.insert(0, text)


    def calculate_tax(self):
      try: 
        income = float(self.income_entry.get())
        tax: float = float(self.tax_entry.get())
        self.update_result(f"{income * (tax / 100):,.2f}")
        # self.result_label.configure(text=f"Your tax is: {tax}")
      except ValueError:
        self.update_result('Invalid input. Please enter numeric values.')

    def run(self):
        self.window.mainloop()
        
    
##Add log messages
##Add extra functionality

if __name__ == "__main__":
    app = TaxCalculator()
    app.run()
