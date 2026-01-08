import tkinter as tk
from tkinter import messagebox

from roundrobin_page import RoundRobinPage


class MainPage:
    def __init__(self, root, welcome_page=None):
        self.root = root
        self.welcome_page = welcome_page
        self.root.title("Process Scheduling - Select Algorithm")
        self.root.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}")
        self.root.configure(bg="#1a3a5f")
        self.main_container = tk.Frame(self.root, bg="#1a3a5f")
        self.main_container.pack(fill="both", expand=True)
        self.create_algorithm_selection_page()

    def create_algorithm_selection_page(self):
        # Clear existing widgets in main_container
        for widget in self.main_container.winfo_children():
            widget.destroy()

        title_label = tk.Label(self.main_container, text="Select Scheduling Algorithm",
                               font=("Helvetica", 36, "bold"), fg="#f5f3f7", bg="#1a3a5f")
        title_label.pack(pady=(50, 20))

        algorithms = [
            ("First Come First Serve (FCFS)", "#EF476F"),
            ("Shortest Job First (SJF)", "#06D6A0"),
            ("Round Robin (RR)", "#118AB2"),
            ("Priority Scheduling", "#FFD166"),
            ("Shortest Remaining Time First (SRTF)", "#7209B7"),
            ("Compare All Algorithms", "#F72585")
        ]

        buttons_frame = tk.Frame(self.main_container, bg="#1a3a5f")
        buttons_frame.pack(expand=True)

        row, col = 0, 0
        for name, color in algorithms:
            if name.startswith("First Come First Serve"):
                btn = tk.Button(buttons_frame, text=name, font=("Helvetica", 16, "bold"),
                                bg=color, fg="white", activebackground=color, activeforeground="white",
                                padx=40, pady=30, relief="flat", cursor="hand2",
                                command=self.open_fcfs_page)
            elif name.startswith("Shortest Job First"):
                btn = tk.Button(buttons_frame, text=name, font=("Helvetica", 16, "bold"),
                                bg=color, fg="white", activebackground=color, activeforeground="white",
                                padx=40, pady=30, relief="flat", cursor="hand2",
                                command=self.open_sjf_page)
            elif name.startswith("Round Robin"):
                btn = tk.Button(buttons_frame, text=name, font=("Helvetica", 16, "bold"),
                                bg=color, fg="white", activebackground=color, activeforeground="white",
                                padx=40, pady=30, relief="flat", cursor="hand2",
                                command=self.open_rr_page)
            elif name.startswith("Priority Scheduling"):
                btn = tk.Button(buttons_frame, text=name, font=("Helvetica", 16, "bold"),
                                bg=color, fg="white", activebackground=color, activeforeground="white",
                                padx=40, pady=30, relief="flat", cursor="hand2",
                                command=self.open_priority_page)
            elif name.startswith("Shortest Remaining Time"):
                btn = tk.Button(buttons_frame, text=name, font=("Helvetica", 16, "bold"),
                                bg=color, fg="white", activebackground=color, activeforeground="white",
                                padx=40, pady=30, relief="flat", cursor="hand2",
                                command=self.open_srtf_page)
            else:  # Compare All Algorithms
                btn = tk.Button(buttons_frame, text=name, font=("Helvetica", 16, "bold"),
                                bg=color, fg="white", activebackground=color, activeforeground="white",
                                padx=40, pady=30, relief="flat", cursor="hand2",
                                command=self.open_mlq_page)

            btn.grid(row=row, column=col, padx=20, pady=20)
            col += 1
            if col > 1:
                col = 0
                row += 1

        # Back Button
        back_frame = tk.Frame(self.main_container, bg="#1a3a5f")
        back_frame.pack(side="bottom", pady=30)

        back_button = tk.Button(
            back_frame,
            text="Back to Home",
            font=("Helvetica", 14, "bold"),
            bg="#118ab2",
            fg="white",
            activebackground="#0f7a9f",
            padx=30,
            pady=10,
            relief="flat",
            command=self.go_back_to_welcome
        )
        back_button.pack()

    def clear_root(self):
        """Clear all widgets from root window"""
        for widget in self.root.winfo_children():
            widget.destroy()

    def open_fcfs_page(self):
        try:
            self.clear_root()
            from fcfs_page import FCFSPage
            FCFSPage(self.root, parent_page=self)
        except ImportError:
            messagebox.showerror("Error", "fcfs_page.py file nahi mil rahi!\nSame folder me rakho.")
            self.recreate_main_page()
        except Exception as e:
            messagebox.showerror("Error", f"FCFS Error: {str(e)}")
            self.recreate_main_page()

    def open_sjf_page(self):
        try:
            self.clear_root()
            from sjf import SJFPage
            SJFPage(self.root, parent_page=self)
        except ImportError:
            messagebox.showerror("Error", "sjf.py file nahi mil rahi!\nSame folder me rakho.")
            self.recreate_main_page()
        except Exception as e:
            messagebox.showerror("Error", f"SJF Error: {str(e)}")
            self.recreate_main_page()

    def open_srtf_page(self):
        try:
            self.clear_root()
            from srtf import SRTFPage
            SRTFPage(self.root, parent_page=self)
        except ImportError:
            messagebox.showerror("Error", "srtf.py file nahi mil rahi!\nSame folder me rakho.")
            self.recreate_main_page()
        except Exception as e:
            messagebox.showerror("Error", f"SRTF Error: {str(e)}")
            self.recreate_main_page()

    def open_priority_page(self):
        try:
            self.clear_root()
            from priorityqueue_page import PrioritySchedulingPage
            PrioritySchedulingPage(self.root, parent_page=self)
        except ImportError:
            messagebox.showerror("Error", "priorityqueue_page.py file nahi mil rahi!\nSame folder me rakho.")
            self.recreate_main_page()
        except Exception as e:
            messagebox.showerror("Error", f"Priority Error: {str(e)}")
            self.recreate_main_page()

    def open_rr_page(self):
        try:
            self.clear_root()
            from roundrobin_page import RoundRobinPage
            RoundRobinPage(self.root, parent_page=self)
        except ImportError:
            messagebox.showerror("Error", "roundrobin_page.py file nahi mil rahi!\nSame folder me rakho.")
            self.recreate_main_page()
        except Exception as e:
            messagebox.showerror("Error", f"RR Error: {str(e)}")
            self.recreate_main_page()

    def open_mlq_page(self):
        try:
            self.clear_root()
            from gui import SchedulingGUI
            SchedulingGUI(self.root, parent_page=self)
        except ImportError:
            messagebox.showerror("Error", "gui.py file nahi mil rahi!\nSame folder me rakho.")
            self.recreate_main_page()
        except Exception as e:
            messagebox.showerror("Error", f"MLQ Error: {str(e)}")
            self.recreate_main_page()

    def recreate_main_page(self):
        """Recreate the main page after error"""
        self.clear_root()
        self.__init__(self.root, self.welcome_page)

    def go_back_to_welcome(self):
        """Go back to welcome page"""
        try:
            self.clear_root()
            from welcome import WelcomePage
            WelcomePage(self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Cannot load welcome page: {str(e)}")

# For direct testing
if __name__ == "__main__":
    root = tk.Tk()
    app = MainPage(root)
    root.mainloop()