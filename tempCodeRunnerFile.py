import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        self.root.configure(bg='#2c3e50')
        
        # Variables
        self.current = ""
        self.previous = ""
        self.operation = ""
        
        # Create display
        self.create_display()
        
        # Create buttons
        self.create_buttons()
    
    def create_display(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg='#2c3e50')
        display_frame.pack(pady=10, padx=10, fill='x')
        
        # Display entry
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        self.display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=('digital-7', 20, 'bold'),  # Digital-style monospace font
            justify='right',
            state='readonly',
            bg='#ecf0f1',  # Light background
            fg='black',    # Black text
            bd=0,
            highlightthickness=2,
            highlightcolor='#3498db'
        )
        self.display.pack(fill='x', ipady=10)
    
    def create_buttons(self):
        # Button frame
        button_frame = tk.Frame(self.root, bg='#2c3e50')
        button_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Button layout
        buttons = [
            ['C', '±', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '−'],
            ['1', '2', '3', '+'],
            ['√', '0', '.', '=']
        ]
        
        # Button colors
        number_color = '#34495e'
        operator_color = '#e74c3c'
        special_color = '#9b59b6'
        equals_color = '#27ae60'
        
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '.']:
                    color = number_color
                elif text in ['+', '−', '×', '÷']:
                    color = operator_color
                elif text == '=':
                    color = equals_color
                else:
                    color = special_color
                
                btn = tk.Button(
                    button_frame,
                    text=text,
                    font=('Arial', 16, 'bold'),
                    bg=color,
                    fg='white',
                    bd=0,
                    activebackground=self.lighten_color(color),
                    activeforeground='white',
                    command=lambda t=text: self.button_click(t)
                )
                
                # Make 0 button span two columns
                if text == '0':
                    btn.grid(row=i, column=j, columnspan=2, sticky='nsew', padx=2, pady=2)
                    button_frame.grid_columnconfigure(j, weight=1)
                    button_frame.grid_columnconfigure(j+1, weight=1)
                else:
                    btn.grid(row=i, column=j, sticky='nsew', padx=2, pady=2)
                    button_frame.grid_columnconfigure(j, weight=1)
                
                button_frame.grid_rowconfigure(i, weight=1)
    
    def lighten_color(self, color):
        """Lighten a hex color for active state"""
        color_map = {
            '#34495e': '#4a5f7a',
            '#e74c3c': '#ec7063',
            '#9b59b6': '#af7ac5',
            '#27ae60': '#52c882'
        }
        return color_map.get(color, color)
    
    def button_click(self, text):
        try:
            if text.isdigit() or text == '.':
                self.handle_number(text)
            elif text in ['+', '−', '×', '÷']:
                self.handle_operator(text)
            elif text == '=':
                self.calculate()
            elif text == 'C':
                self.clear()
            elif text == '±':
                self.toggle_sign()
            elif text == '%':
                self.percentage()
            elif text == '√':
                self.square_root()
        except Exception as e:
            messagebox.showerror("Error", "Invalid operation")
            self.clear()
    
    def handle_number(self, num):
        if self.current == "0" and num != '.':
            self.current = num
        elif num == '.' and '.' in self.current:
            return  # Don't add multiple decimal points
        else:
            self.current += num
        self.update_display()
    
    def handle_operator(self, op):
        if self.current == "":
            return
        
        if self.previous != "" and self.operation != "":
            self.calculate()
        
        self.previous = self.current
        self.current = ""
        self.operation = op
    
    def calculate(self):
        if self.previous == "" or self.current == "" or self.operation == "":
            return
        
        try:
            prev = float(self.previous)
            curr = float(self.current)
            
            if self.operation == '+':
                result = prev + curr
            elif self.operation == '−':
                result = prev - curr
            elif self.operation == '×':
                result = prev * curr
            elif self.operation == '÷':
                if curr == 0:
                    messagebox.showerror("Error", "Cannot divide by zero")
                    self.clear()
                    return
                result = prev / curr
            
            # Format result
            if result == int(result):
                self.current = str(int(result))
            else:
                self.current = str(round(result, 10))
                # Remove trailing zeros
                if '.' in self.current:
                    self.current = self.current.rstrip('0').rstrip('.')
            
            self.previous = ""
            self.operation = ""
            self.update_display()
            
        except Exception as e:
            messagebox.showerror("Error", "Invalid calculation")
            self.clear()
    
    def clear(self):
        self.current = "0"
        self.previous = ""
        self.operation = ""
        self.update_display()
    
    def toggle_sign(self):
        if self.current and self.current != "0":
            if self.current.startswith('-'):
                self.current = self.current[1:]
            else:
                self.current = '-' + self.current
            self.update_display()
    
    def percentage(self):
        if self.current:
            try:
                result = float(self.current) / 100
                if result == int(result):
                    self.current = str(int(result))
                else:
                    self.current = str(result)
                self.update_display()
            except ValueError:
                messagebox.showerror("Error", "Invalid number")
    
    def square_root(self):
        if self.current:
            try:
                num = float(self.current)
                if num < 0:
                    messagebox.showerror("Error", "Cannot calculate square root of negative number")
                    return
                result = math.sqrt(num)
                if result == int(result):
                    self.current = str(int(result))
                else:
                    self.current = str(round(result, 10))
                    if '.' in self.current:
                        self.current = self.current.rstrip('0').rstrip('.')
                self.update_display()
            except ValueError:
                messagebox.showerror("Error", "Invalid number")
    
    def update_display(self):
        # Limit display length
        display_text = self.current if self.current else "0"
        if len(display_text) > 12:
            try:
                # Try scientific notation for very large numbers
                num = float(display_text)
                display_text = f"{num:.6e}"
            except:
                display_text = display_text[:12]
        
        self.display_var.set(display_text)

def main():
    root = tk.Tk()
    calculator = Calculator(root)
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()