import tkinter as tk
from gui import SchedulingGUI

def main():
    root = tk.Tk()
    app = SchedulingGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()