import tkinter as tk
from tkinter import messagebox

# Global variable to hold the current input string displayed on the screen
current_expression = ""
input_field = None # This will be the Entry widget (the calculator screen)

def button_click(item):
    """
    Handles button clicks (numbers and operators).
    Updates the global expression string and the display.
    """
    global current_expression
    current_expression = current_expression + str(item)
    
    # Update the display field
    input_field.delete(0, tk.END)
    input_field.insert(0, current_expression)

def clear_input():
    """Clears the display and the current expression."""
    global current_expression
    current_expression = ""
    input_field.delete(0, tk.END)

def backspace():
    """Removes the last character from the current expression."""
    global current_expression
    
    # Use string slicing to remove the last character
    current_expression = current_expression[:-1]
    
    # Update the display field
    input_field.delete(0, tk.END)
    input_field.insert(0, current_expression)

def calculate_result():
    """Evaluates the mathematical expression and displays the result."""
    global current_expression
    try:
        # Use Python's built-in eval() function to calculate the result
        result = str(eval(current_expression))
        
        # Display the result
        input_field.delete(0, tk.END)
        input_field.insert(0, result)
        
        # Set the result as the new current expression for chained calculations
        current_expression = result
        
    except Exception:
        # The safety net: This prevents the whole app from crashing on bad input
        messagebox.showerror("Error", "Invalid calculation. Press C to start over.")
        clear_input()


# Main GUI Setup (Code runs directly here)

# Create the main window
root = tk.Tk()
root.title("Simple Python Calculator By Anmol")
# FIX: Increased the height from 350 to 400 pixels to ensure the last row of buttons is visible.
root.geometry("250x400") 
root.resizable(False, False)
root.configure(bg='#f0f0f0') # Light gray background

# --- 1. Display/Input Field (Entry) ---
input_field = tk.Entry(
    root, 
    font=('Arial', 18), 
    bd=5, 
    relief=tk.SUNKEN,
    justify='right', 
    bg="white", 
    fg="black"
)
# Use pack() with fill=tk.X to make it span the width
input_field.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

# --- 2. Button Frame (Container for buttons) ---
button_frame = tk.Frame(root, bg='#f0f0f0')
button_frame.pack()

# --- 3. Button Layout (Using simple grid inside the frame) ---

# Define the buttons: (text, row, col, button_color, columnspan)
# Note: The 'C' and 'DEL' buttons now have a columnspan of 2 to share the width
buttons = [
    ('7', 1, 0, '#e0e0e0', 1), ('8', 1, 1, '#e0e0e0', 1), ('9', 1, 2, '#e0e0e0', 1), ('/', 1, 3, '#ffa000', 1),
    ('4', 2, 0, '#e0e0e0', 1), ('5', 2, 1, '#e0e0e0', 1), ('6', 2, 2, '#e0e0e0', 1), ('*', 2, 3, '#ffa000', 1),
    ('1', 3, 0, '#e0e0e0', 1), ('2', 3, 1, '#e0e0e0', 1), ('3', 3, 2, '#e0e0e0', 1), ('-', 3, 3, '#ffa000', 1),
    ('0', 4, 0, '#e0e0e0', 1), ('.', 4, 1, '#e0e0e0', 1), ('=', 4, 2, '#4CAF50', 1), ('+', 4, 3, '#ffa000', 1),
    ('C', 5, 0, '#f44336', 2),  
    ('DEL', 5, 2, '#f44336', 2) 
]

# Configure grid columns to expand evenly inside the frame
for i in range(4):
    button_frame.grid_columnconfigure(i, weight=1)

# Loop through the list and create buttons
for (text, row, col, btn_color, col_span) in buttons:
    
    # Determine the command
    if text == '=':
        command = calculate_result
    elif text == 'C':
        command = clear_input
    elif text == 'DEL':
        command = backspace # Connects the DEL button to the new backspace function
    else:
        # Use lambda to pass the button text to button_click
        command = lambda t=text: button_click(t)

    # Create the Button widget
    btn = tk.Button(
        button_frame, # Place the button inside the button_frame
        text=text, 
        padx=15, 
        pady=15, 
        font=('Arial', 14, 'bold'),
        command=command,
        bg=btn_color,
        fg='black' if btn_color == '#e0e0e0' else 'white',
        relief=tk.RAISED,
        bd=1
    )
    
    # Place the button using grid inside the frame
    btn.grid(row=row, column=col, columnspan=col_span, sticky="nsew", padx=3, pady=3)

# Start the main event loop
root.mainloop()