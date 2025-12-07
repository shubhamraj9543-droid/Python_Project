import tkinter as tk
import random

class SimpleDice:
    def __init__(self, root):
        self.root = root
        root.title("Simple Dice Roller")
        root.geometry("300x350")
        root.config(bg="white")

        self.canvas = tk.Canvas(root, width=200, height=200, bg="white", highlightthickness=0)
        self.canvas.pack(pady=20)

        self.dice_value = 1    
        self.draw_dice(self.dice_value)

        self.btn = tk.Button(root, text="Roll Dice", font=("Arial", 16, "bold"),
                             command=self.start_roll, bg="#333", fg="white")
        self.btn.pack(pady=10)

        self.rolling = False

    def draw_dice(self, value):
        self.canvas.delete("all")

        self.canvas.create_rectangle(30, 30, 170, 170, outline="black", width=4)

        pip_positions = {
            1: [(100, 100)],
            2: [(70, 70), (130, 130)],
            3: [(70, 70), (100, 100), (130, 130)],
            4: [(70, 70), (130, 70), (70, 130), (130, 130)],
            5: [(70, 70), (130, 70), (100, 100), (70, 130), (130, 130)],
            6: [(70, 70), (130, 70), (70, 100), (130, 100), (70, 130), (130, 130)]
        }

        for x, y in pip_positions[value]:
            self.canvas.create_oval(x-8, y-8, x+8, y+8, fill="black")

    def start_roll(self):
        if self.rolling:
            return

        self.rolling = True
        self.roll_animation(15)   

    def roll_animation(self, frames_left):
        if frames_left == 0:
            value = random.randint(1, 6)
            self.draw_dice(value)
            self.rolling = False
            return

    
        value = random.randint(1, 6)
        self.draw_dice(value)


        self.root.after(80, lambda: self.roll_animation(frames_left - 1))


root = tk.Tk()
app = SimpleDice(root)
root.mainloop() 