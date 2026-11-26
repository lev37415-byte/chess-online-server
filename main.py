import tkinter as tk
from app.controller import ChessGameController


if __name__ == "__main__":
    root = tk.Tk()
    app = ChessGameController(root)
    root.mainloop()
