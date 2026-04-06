import tkinter as tk
from tkinter import messagebox

def calculate_tax():
    try:
        actual_value = float(entry_actual.get())
        if actual_value < 0:
            raise ValueError("Value cannot be negative")
        
        assessment_value = actual_value * 0.60
        property_tax = (assessment_value / 100) * 0.64
        
        label_assessment.config(text=f"Assessment Value: ${assessment_value:.2f}")
        label_tax.config(text=f"Property Tax: ${property_tax:.2f}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid positive number for the actual value.")

# Create the main window
root = tk.Tk()
root.title("Property Tax Calculator")
root.geometry("300x200")

# Label and entry for actual value
label_actual = tk.Label(root, text="Enter Actual Value of Property:")
label_actual.pack(pady=10)

entry_actual = tk.Entry(root)
entry_actual.pack()

# Button to calculate
button_calculate = tk.Button(root, text="Calculate", command=calculate_tax)
button_calculate.pack(pady=10)

# Labels for results
label_assessment = tk.Label(root, text="Assessment Value: $0.00")
label_assessment.pack()

label_tax = tk.Label(root, text="Property Tax: $0.00")
label_tax.pack()

# Run the application
root.mainloop()