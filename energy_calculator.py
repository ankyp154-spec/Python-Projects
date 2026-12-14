import tkinter as tk
from tkinter import messagebox

def calculate_bill():
    try:
        units = float(units_entry.get())

        if units < 0:
            messagebox.showerror("Error", "Units cannot be negative.")
            return

        if units <= 100:
            bill = units * 0.12
        elif units <= 300:
            bill = 100 * 0.12 + (units - 100) * 0.15
        else:
            bill = 100 * 0.12 + 200 * 0.15 + (units - 300) * 0.20

        result_label.config(text=f"Energy Bill: ${bill:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for units.")
root = tk.Tk()
root.title("Energy Bill Calculator")
root.geometry("500x500")

unit_label = tk.Label(root, text="Enter Energy Units (kWh):")
unit_label.pack(pady=10)

units_entry = tk.Entry(root)
units_entry.pack(pady=5)

calculate_button = tk.Button(root, text="Calculate Bill", command=calculate_bill)
calculate_button.pack(pady=10)

result_label = tk.Label(root, text="Energy Bill: $0.00")
result_label.pack(pady=20)

root.mainloop()
