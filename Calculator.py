# calculator.py
# Simple GUI calculator: + - * /
# Works with Python 3 (tkinter must be available — it is on most installs)

import tkinter as tk
from tkinter import messagebox

def parse_number(entry):
    """Try to parse float from an Entry widget. Raises ValueError if invalid."""
    s = entry.get().strip()
    if s == "":
        raise ValueError("Empty input")
    return float(s)

def calculate(op):
    """Perform the calculation based on op: '+', '-', '*', '/'."""
    try:
        a = parse_number(entry_a)
        b = parse_number(entry_b)
        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        elif op == "/":
            if b == 0:
                raise ZeroDivisionError("Division by zero")
            res = a / b
        else:
            raise ValueError("Unknown operation")
        result_var.set(f"{res}")
    except ValueError:
        messagebox.showerror("Input error", "Please enter valid numbers in both fields.")
        result_var.set("")
    except ZeroDivisionError:
        messagebox.showerror("Math error", "Cannot divide by zero.")
        result_var.set("")

def clear_all():
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    result_var.set("")
    entry_a.focus_set()

# --- Build UI ---
root = tk.Tk()
root.title("Cute Calculator 💖")
root.resizable(False, False)
pad = 8

frame = tk.Frame(root, padx=pad, pady=pad)
frame.pack()

# Input A
tk.Label(frame, text="Number A:").grid(row=0, column=0, sticky="e")
entry_a = tk.Entry(frame, width=18)
entry_a.grid(row=0, column=1, columnspan=3, padx=(4,0))
entry_a.insert(0, "")  # blank initially

# Input B
tk.Label(frame, text="Number B:").grid(row=1, column=0, sticky="e")
entry_b = tk.Entry(frame, width=18)
entry_b.grid(row=1, column=1, columnspan=3, padx=(4,0))
entry_b.insert(0, "")

# Operation buttons
btn_add = tk.Button(frame, text="+  Add", width=10, command=lambda: calculate("+"))
btn_sub = tk.Button(frame, text="-  Subtract", width=10, command=lambda: calculate("-"))
btn_mul = tk.Button(frame, text="×  Multiply", width=10, command=lambda: calculate("*"))
btn_div = tk.Button(frame, text="÷  Divide", width=10, command=lambda: calculate("/"))

btn_add.grid(row=2, column=0, pady=(10,0))
btn_sub.grid(row=2, column=1, pady=(10,0))
btn_mul.grid(row=2, column=2, pady=(10,0))
btn_div.grid(row=2, column=3, pady=(10,0))

# Result display
tk.Label(frame, text="Result:").grid(row=3, column=0, sticky="e", pady=(12,0))
result_var = tk.StringVar(value="")
result_label = tk.Entry(frame, textvariable=result_var, state="readonly", width=24, justify="center")
result_label.grid(row=3, column=1, columnspan=3, pady=(12,0))

# Clear and Quit
btn_clear = tk.Button(frame, text="Clear", width=10, command=clear_all)
btn_quit  = tk.Button(frame, text="Quit", width=10, command=root.destroy)
btn_clear.grid(row=4, column=1, pady=(10,0))
btn_quit.grid(row=4, column=2, pady=(10,0))

# Keyboard bindings: Enter triggers Add by default, Ctrl+<op> shortcuts
root.bind("<Return>", lambda e: calculate("+"))
root.bind("<Control-1>", lambda e: calculate("+"))
root.bind("<Control-2>", lambda e: calculate("-"))
root.bind("<Control-3>", lambda e: calculate("*"))
root.bind("<Control-4>", lambda e: calculate("/"))
root.bind("<Escape>", lambda e: root.destroy())

# Nice focus
entry_a.focus_set()

# Run the GUI loop
root.mainloop()
