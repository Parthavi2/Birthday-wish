import tkinter as tk
import random
import time
import threading

# ---------------------- SETUP ----------------------
root = tk.Tk()
root.title("🎉 Happy Birthday Dear 🎉")
root.configure(bg="#ffe6f0")
root.attributes('-fullscreen', True)  # Fullscreen

# Fonts
HEADER_FONT = ("Comic Sans MS", 40, "bold")
STICKER_FONT = ("Segoe UI Emoji", 30)
MESSAGE_FONT = ("Helvetica", 20, "italic")
EMO_FONT = ("Georgia", 16)

# ---------------------- CANVAS + HEART ----------------------
canvas = tk.Canvas(root, bg="#ffe6f0", highlightthickness=0)
canvas.pack(fill="both", expand=True)

def draw_heart(x, y, size, color="#ff3385"):
    points = []
    for t in range(0, 360, 1):
        angle = t * 3.14159 / 180
        x_ = size * 16 * (pow((sin := __import__("math").sin)(angle), 3))
        y_ = -size * (13 * __import__("math").cos(angle) -
                      5 * __import__("math").cos(2 * angle) -
                      2 * __import__("math").cos(3 * angle) -
                      __import__("math").cos(4 * angle))
        points.append((x + x_, y + y_))
    canvas.create_polygon(points, fill=color, outline="black")

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

draw_heart(screen_width // 2, screen_height // 2 - 100, 10)

# ---------------------- HEADER + MESSAGE ----------------------

header = tk.Label(root, text="🎉 Happy Birthday Dear 🎉", font=HEADER_FONT,
                  bg="#ffe6f0", fg="#e60073")
header.place(relx=0.5, rely=0.1, anchor="center")

wish = tk.Label(root, text="💖 Wishing you love, laughter, and lots of cake! 💖",
                font=MESSAGE_FONT, bg="#ffe6f0", fg="#cc0066")
wish.place(relx=0.5, rely=0.2, anchor="center")

# ---------------------- EMOTIONAL MESSAGE ----------------------

emotional_text = (
    "💌 Dear ,\n\n"
    "On this special day, may you be reminded of how deeply you're loved and appreciated. 🌷\n"
    "You've touched the lives of so many with your kind heart, bright smile, and unshakable spirit. ✨\n"
    "Keep dreaming, keep shining, and never stop being YOU. 💫\n\n"
    "Here's to the memories we cherish and the beautiful moments yet to come. 🥂\n\n"
    "With all my love,\n"
    "💖 Your Well-Wisher 💖"
)

emotional_label = tk.Label(root, text=emotional_text, font=EMO_FONT,
                           bg="#ffe6f0", fg="#993366", justify="center", wraplength=900)
emotional_label.place(relx=0.5, rely=0.7, anchor="center")

# ---------------------- FLOATING STICKERS ----------------------

stickers = ["🎈", "🎁", "🎂", "✨", "💖", "🌸", "🎊"]
floating_labels = []

def create_floating_sticker():
    x = random.randint(50, screen_width - 50)
    emoji = random.choice(stickers)
    lbl = tk.Label(root, text=emoji, font=STICKER_FONT, bg="#ffe6f0")
    lbl.place(x=x, y=screen_height)
    floating_labels.append(lbl)

def animate_stickers():
    while True:
        create_floating_sticker()
        time.sleep(0.5)

def move_stickers():
    while True:
        for lbl in floating_labels:
            try:
                current_y = lbl.winfo_y()
                lbl.place(y=current_y - 5)
                if current_y < -30:
                    lbl.destroy()
                    floating_labels.remove(lbl)
            except:
                pass
        time.sleep(0.05)

# ---------------------- THREADS ----------------------

threading.Thread(target=animate_stickers, daemon=True).start()
threading.Thread(target=move_stickers, daemon=True).start()

# ---------------------- EXIT WITH ESC ----------------------

def exit_app(event):
    root.destroy()

root.bind("<Escape>", exit_app)

# ---------------------- START APP ----------------------
root.mainloop()
