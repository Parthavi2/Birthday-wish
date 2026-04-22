# Birthday Wish GUI Application

## Overview
This project is a Python-based graphical user interface application developed using Tkinter. It displays a full-screen animated birthday greeting with visual elements such as a heart shape, floating stickers, and a personalized emotional message.

The application demonstrates GUI design, animation handling using threading, and basic graphical rendering using mathematical plotting.

---

## Features
- Full-screen birthday greeting interface  
- Custom heart shape drawn using mathematical equations  
- Floating animated stickers (balloons, gifts, cake, etc.)  
- Personalized emotional message display  
- Smooth animation using multithreading  
- Keyboard interaction (Escape key to exit)  
- Visually appealing color theme and layout  

---

## System Architecture

User  
→ GUI Window Initialization  
→ Canvas Rendering (Heart Shape)  
→ Text and Message Display  
→ Animation Threads (Sticker Generation + Movement)  
→ Continuous UI Update Loop  

---

## Tech Stack
- Programming Language: Python  
- GUI Framework: Tkinter  
- Concepts Used:
  - Multithreading  
  - Event Handling  
  - Mathematical Graphics Rendering  

---

## Project Structure
```
birthday-app/
│── main.py
│── README.md
```

---

## Installation and Setup

### Step 1: Ensure Python is Installed
Check Python version:
```
python --version
```

### Step 2: Run the Application
```
python main.py
```

---

## Controls

- Escape Key: Exit the application  

---

## Working Description

### GUI Initialization
The application launches in full-screen mode with a soft background theme. Labels and canvas elements are positioned using relative placement.

### Heart Shape Rendering
A heart shape is drawn at the center using parametric equations with sine and cosine functions.

### Animated Stickers
- Stickers (balloons, gifts, etc.) are generated randomly at the bottom of the screen  
- They move upward continuously  
- Once out of view, they are removed from memory  

### Multithreading
Two separate threads handle:
- Sticker generation  
- Sticker movement  

This ensures smooth animation without blocking the main UI.

### Message Display
A structured emotional message is displayed with proper formatting and alignment.

---

## Customization

You can modify:
- Message text inside the `emotional_text` variable  
- Background colors and fonts  
- Sticker types by editing the `stickers` list  
- Animation speed by adjusting time intervals  

---

## Future Enhancements
- Add background music support  
- Include clickable interactive elements  
- Allow user input for personalized messages  
- Export greeting as a video or GIF  
- Add theme selection (dark/light/custom)  

---

## Notes
- The application runs in full-screen mode for better visual experience  
- Press Escape to exit the application  
- Ensure system supports Unicode characters for proper emoji rendering  

---

## Author
Developed as a Python GUI project demonstrating animation, threading, and graphical rendering.

---

## Contribution
Contributions are welcome. Fork the repository and submit pull requests for improvements or additional features.
