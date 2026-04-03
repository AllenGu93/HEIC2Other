# Calculator

This project contains three calculator implementations:

## 1. Command-line Calculator (`calculator.py`)

A simple interactive calculator that runs in the terminal.

### Features:
- Basic arithmetic operations: `+`, `-`, `*`, `/`
- Interactive input
- Error handling for invalid inputs
- Exit with 'quit' command

### Usage:
```bash
python3 calculator.py
```

## 2. Graphical Calculator (`calculator_gui.py`)

A calculator with graphical user interface built using Tkinter.

### Features:
- Visual buttons for digits (0-9) and operators (+, -, *, /)
- Decimal point support
- Clear (C) button
- Keyboard support
- Error handling (division by zero, etc.)

### Usage:
```bash
# If you have Tkinter installed with your Python:
python3 calculator_gui.py

# On macOS, if you get Tkinter errors, try using system Python:
/usr/bin/python3 calculator_gui.py
```

### Requirements:
- Python 3.x
- Tkinter (usually included with Python standard library)

### Troubleshooting Tkinter on macOS:
If you see `ModuleNotFoundError: No module named '_tkinter'`:
1. **Use system Python** (recommended):
   ```bash
   /usr/bin/python3 calculator_gui.py
   ```
2. **Install Tkinter for Homebrew Python**:
   ```bash
   brew install python-tk
   ```
3. **Use the web calculator** (no installation needed):
   Open `calculator_web.html` in your browser.

## 3. Web Calculator (`calculator_web.html`)

A modern, responsive web-based calculator that runs in any browser.

### Features:
- Beautiful, modern UI with gradient background
- Responsive design (works on mobile and desktop)
- Calculation history
- Keyboard support
- Visual feedback on button hover
- Error handling (division by zero, etc.)

### Usage:
1. Open `calculator_web.html` in your web browser
2. Use mouse/touch or keyboard to calculate

### Keyboard shortcuts:
- Digits: 0-9
- Operators: +, -, *, /
- Decimal: .
- Equals: Enter or =
- Clear: Escape or C
- Backspace: Backspace key

## Running the Calculators

1. Make sure you have Python 3 installed:
   ```bash
   python3 --version
   ```

2. Run the desired calculator:
   ```bash
   # Command-line version
   python3 calculator.py

   # Graphical version (if Tkinter is available)
   python3 calculator_gui.py

   # Graphical version with system Python (macOS)
   /usr/bin/python3 calculator_gui.py
   ```

3. Web calculator (no Python needed):
   - Double-click `calculator_web.html` or open it in your browser

## Notes
- The graphical calculator supports keyboard input:
  - Digits: 0-9
  - Operators: +, -, *, /
  - Decimal: .
  - Equals: Enter or =
  - Clear: C
  - Backspace: Backspace key

- The web calculator provides the best user experience with no installation required.

---

# HEIC to PNG Converter

A web-based tool for converting Apple HEIC images to PNG format with maximum information retention.

## Quick Start

1. Install dependencies:
   ```bash
   # macOS
   brew install libheif
   pip install -r requirements.txt
   ```

2. Run the converter:
   ```bash
   python3 app.py
   ```

3. Open browser to `http://localhost:5000`

For detailed instructions, see [README_HEIC.md](README_HEIC.md)

## Features
- Web interface with drag & drop support
- Multiple conversion methods (pyheif, heif-convert, ImageMagick)
- Automatic file cleanup
- Maximum quality preservation