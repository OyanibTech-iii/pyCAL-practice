# 🧮 Modern GUI Calculator

A sleek, feature-rich calculator application built with Python and Tkinter, featuring a modern dark theme interface and comprehensive mathematical operations.

![Python](https://img.shields.io/badge/python-v3.6+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)

## ✨ Features

- **🎨 Modern Dark Theme**: Eye-friendly dark interface with color-coded buttons
- **➕ Basic Operations**: Addition, subtraction, multiplication, division
- **🔢 Advanced Functions**: Square root, percentage calculations, sign toggle
- **🛡️ Error Handling**: Robust error management for edge cases
- **📱 Responsive Design**: Clean, intuitive button layout
- **⚡ Real-time Display**: Instant visual feedback for all operations
- **🔄 Cross-platform**: Works on Windows, macOS, and Linux

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher
- Tkinter (usually comes with Python)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/modern-calculator.git
   cd modern-calculator
   ```

2. **Run the calculator**
   ```bash
   python calculator.py
   ```

That's it! No additional dependencies required.

## 🎯 Usage

### Basic Operations
- **Numbers (0-9)**: Click to input digits
- **Operators (+, −, ×, ÷)**: Perform arithmetic operations
- **Equals (=)**: Calculate and display result
- **Decimal (.)**: Add decimal point to numbers

### Advanced Functions
- **Clear (C)**: Reset calculator to initial state
- **Plus/Minus (±)**: Toggle between positive and negative numbers
- **Percentage (%)**: Convert current number to percentage
- **Square Root (√)**: Calculate square root of current number

### Example Calculations
```
Basic: 15 + 25 = 40
Decimal: 12.5 × 2 = 25
Percentage: 50% = 0.5
Square Root: √16 = 4
```

## 🎨 Interface

The calculator features a color-coded button system:

- **🔵 Blue**: Number buttons (0-9) and decimal point
- **🔴 Red**: Basic operators (+, −, ×, ÷)
- **🟢 Green**: Equals button
- **🟣 Purple**: Special functions (C, ±, %, √)

## 🛠️ Technical Details

### Architecture
- **Framework**: Python Tkinter
- **Design Pattern**: Object-Oriented Programming
- **GUI Layout**: Grid-based responsive design
- **Error Handling**: Try-catch blocks with user-friendly messages

### Key Components
- `Calculator` class: Main application logic
- `create_display()`: Display interface setup
- `create_buttons()`: Button layout and styling
- `calculate()`: Core calculation engine
- Error handling for division by zero and invalid operations

## 📁 Project Structure

```
modern-calculator/
│
├── calculator.py          # Main application file
├── README.md             # Project documentation
├── LICENSE               # MIT license
└── requirements.txt      # Dependencies (optional)
```

## 🔧 Customization

### Changing Colors
Modify the color variables in the `create_buttons()` method:

```python
number_color = '#34495e'    # Number buttons
operator_color = '#e74c3c'  # Operator buttons
special_color = '#9b59b6'   # Special function buttons
equals_color = '#27ae60'    # Equals button
```

### Adding New Functions
1. Add button to the `buttons` array
2. Create handler method
3. Add condition in `button_click()` method

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Ideas for Contributions
- Scientific calculator functions
- Memory operations (M+, M-, MR, MC)
- History/log functionality
- Keyboard input support
- Unit tests
- Themes and customization options

## 📝 Changelog

### v1.0.0 (Current)
- ✅ Basic arithmetic operations
- ✅ Modern dark theme UI
- ✅ Error handling
- ✅ Advanced functions (√, %, ±)
- ✅ Cross-platform compatibility

## 🐛 Known Issues

- Very large numbers may display in scientific notation
- No keyboard input support (planned for future release)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/oyanibtech-iii)
- Email: pacificooyanib@gmail.com

## 🙏 Acknowledgments

- Built with Python's Tkinter library
- Inspired by modern calculator designs
- Thanks to the Python community for excellent documentation

## 📊 Stats

![GitHub stars](https://img.shields.io/github/stars/yourusername/modern-calculator?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/modern-calculator?style=social)
![GitHub issues](https://img.shields.io/github/issues/yourusername/modern-calculator)

---

