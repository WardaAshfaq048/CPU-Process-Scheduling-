import tkinter as tk
from tkinter import ttk, messagebox

class CompareAlgorithmsPage:
    def __init__(self, root, parent_page=None):
        self.root = root
        self.parent_page = parent_page
        self.root.title("Compare CPU Scheduling Algorithms")
        self.root.geometry("1300x750")
        self.root.configure(bg="#2c3e50")

        self.selected_algorithms = {
            "FCFS": tk.BooleanVar(),
            "SJF": tk.BooleanVar(),
            "SRTF": tk.BooleanVar(),
            "PRIORITY": tk.BooleanVar(),
            "RR": tk.BooleanVar()
        }

        self.processes = []
        self.process_counter = 1

        self.create_ui()

    # ---------------- UI ----------------
    def create_ui(self):
        # Back Button
        if self.parent_page:
            tk.Button(self.root, text="← Back", font=("Arial", 12),
                      bg="#7f8c8d", fg="white",
                      command=self.go_back).place(x=20, y=20)

        tk.Label(self.root, text="COMPARE CPU SCHEDULING ALGORITHMS",
                 font=("Arial", 24, "bold"),
                 bg="#2c3e50", fg="white").pack(pady=20)

        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.create_algorithm_panel(main_frame)
        self.create_process_panel(main_frame)
        self.create_result_panel(main_frame)

    # ---------------- ALGORITHM SELECTION ----------------
    def create_algorithm_panel(self, parent):
        frame = tk.Frame(parent, bg="white", bd=2, relief="ridge")
        frame.pack(side="left", fill="y", padx=10)

        tk.Label(frame, text="Select Algorithms",
                 font=("Arial", 14, "bold"), bg="white").pack(pady=10)

        for algo, var in self.selected_algorithms.items():
            tk.Checkbutton(frame, text=algo,
                           variable=var,
                           font=("Arial", 12),
                           bg="white").pack(anchor="w", padx=20)

    # ---------------- PROCESS INPUT ----------------
    def create_process_panel(self, parent):
        frame = tk.Frame(parent, bg="white", bd=2, relief="ridge")
        frame.pack(side="left", fill="both", expand=True, padx=10)

        tk.Label(frame, text="Process Input",
                 font=("Arial", 14, "bold"), bg="white").pack(pady=10)

        entry_frame = tk.Frame(frame, bg="white")
        entry_frame.pack(pady=5)

        self.at_entry = self.create_labeled_entry(entry_frame, "Arrival")
        self.bt_entry = self.create_labeled_entry(entry_frame, "Burst")
        self.pr_entry = self.create_labeled_entry(entry_frame, "Priority")

        tk.Button(frame, text="Add Process",
                  bg="#3498db", fg="white",
                  font=("Arial", 12),
                  command=self.add_process).pack(pady=5)

        columns = ("Process", "AT", "BT", "Priority")
        self.process_table = ttk.Treeview(frame, columns=columns, show="headings", height=8)

        for col in columns:
            self.process_table.heading(col, text=col)
            self.process_table.column(col, width=100, anchor="center")

        self.process_table.pack(fill="x", padx=10, pady=10)

    def create_labeled_entry(self, parent, text):
        frame = tk.Frame(parent, bg="white")
        frame.pack(side="left", padx=5)
        tk.Label(frame, text=text, bg="white").pack()
        entry = tk.Entry(frame, width=8)
        entry.pack()
        return entry

    # ---------------- RESULTS ----------------
    def create_result_panel(self, parent):
        frame = tk.Frame(parent, bg="white", bd=2, relief="ridge")
        frame.pack(side="right", fill="both", expand=True, padx=10)

        tk.Label(frame, text="Comparison Result",
                 font=("Arial", 14, "bold"), bg="white").pack(pady=10)

        self.result_text = tk.Text(frame, height=18, font=("Arial", 11))
        self.result_text.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Button(frame, text="COMPARE",
                  bg="#2ecc71", fg="white",
                  font=("Arial", 14, "bold"),
                  command=self.compare_algorithms).pack(pady=10)

    # ---------------- LOGIC ----------------
    def add_process(self):
        at = self.at_entry.get()
        bt = self.bt_entry.get()
        pr = self.pr_entry.get() or "-"

        if not at or not bt:
            messagebox.showerror("Error", "Arrival and Burst required")
            return

        pid = f"P{self.process_counter}"
        self.processes.append({"pid": pid, "at": int(at), "bt": int(bt), "pr": pr})
        self.process_table.insert("", "end", values=(pid, at, bt, pr))

        self.process_counter += 1
        self.at_entry.delete(0, tk.END)
        self.bt_entry.delete(0, tk.END)
        self.pr_entry.delete(0, tk.END)

    def compare_algorithms(self):
        selected = [a for a, v in self.selected_algorithms.items() if v.get()]
        if len(selected) < 2:
            messagebox.showwarning("Warning", "Select at least two algorithms")
            return

        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, "ALGORITHM COMPARISON\n\n")

        # Placeholder logic (you will connect real functions)
        best_algo = None
        best_wt = float("inf")

        for algo in selected:
            avg_wt = len(self.processes) * 2  # replace with real calc
            self.result_text.insert(tk.END, f"{algo} → Avg WT: {avg_wt}\n")

            if avg_wt < best_wt:
                best_wt = avg_wt
                best_algo = algo

        self.result_text.insert(tk.END, f"\n🏆 BEST ALGORITHM: {best_algo}")

    def go_back(self):
        self.root.destroy()


# ---------- TEST ----------
if __name__ == "__main__":
    root = tk.Tk()
    CompareAlgorithmsPage(root)
    root.mainloop()
