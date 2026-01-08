import tkinter as tk
from tkinter import ttk, messagebox
import random


class PrioritySchedulingPage:
    def __init__(self, root, parent_page=None):
        self.root = root
        self.parent_page = parent_page
        self.root.title("Priority Scheduling")
        self.root.geometry("1300x750")
        self.root.configure(bg="#2c3e50")

        # Store processes
        self.processes = []
        self.process_counter = 1

        # Arrival time option (default: without arrival time)
        self.use_arrival_time = False

        # Colors for Gantt chart
        self.colors = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12",
                       "#9b59b6", "#1abc9c", "#d35400", "#34495e"]

        # Create UI
        self.create_widgets()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#34495e", height=80)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        tk.Label(header_frame, text="PRIORITY SCHEDULING SIMULATOR",
                 font=("Arial", 24, "bold"), fg="white", bg="#34495e").pack(pady=20)

        # Main Content
        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Left Panel - Input
        left_panel = tk.Frame(main_frame, bg="white", relief="ridge", bd=2)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))

        # Right Panel - Output
        right_panel = tk.Frame(main_frame, bg="white", relief="ridge", bd=2)
        right_panel.pack(side="right", fill="both", expand=True, padx=(10, 0))

        # Create input section
        self.create_input_section(left_panel)

        # Create output section
        self.create_output_section(right_panel)

        # Back button
        if self.parent_page:
            back_btn = tk.Button(self.root, text="← Back", font=("Arial", 12),
                                 bg="#7f8c8d", fg="white", relief="raised",
                                 command=self.go_back)
            back_btn.place(x=20, y=20)

    def create_input_section(self, parent):
        tk.Label(parent, text="PROCESS INPUT", font=("Arial", 16, "bold"),
                 bg="white").pack(pady=10)

        # Arrival Time Option Frame
        option_frame = tk.Frame(parent, bg="white")
        option_frame.pack(pady=10)

        tk.Label(option_frame, text="Options:", font=("Arial", 12, "bold"),
                 bg="white").pack(side="left", padx=10)

        self.arrival_var = tk.BooleanVar(value=False)
        arrival_check = tk.Checkbutton(option_frame, text="Include Arrival Time",
                                       variable=self.arrival_var, font=("Arial", 12),
                                       bg="white", command=self.toggle_arrival_fields)
        arrival_check.pack(side="left", padx=10)

        # Separator
        ttk.Separator(parent, orient='horizontal').pack(fill='x', padx=20, pady=5)

        # Current Process Input Frame
        self.input_frame = tk.Frame(parent, bg="white", relief="groove", bd=2)
        self.input_frame.pack(pady=10, padx=20, fill="x")

        # Current Process Label
        self.current_process_label = tk.Label(self.input_frame, text="Process P1",
                                              font=("Arial", 14, "bold"), bg="white")
        self.current_process_label.grid(row=0, column=0, columnspan=3, pady=10)

        # Frame for input fields
        fields_frame = tk.Frame(self.input_frame, bg="white")
        fields_frame.grid(row=1, column=0, columnspan=3, pady=10)

        # Arrival Time Input (initially hidden)
        self.arrival_frame = tk.Frame(fields_frame, bg="white")
        self.arrival_frame.pack(side="left", padx=10)

        self.arrival_label = tk.Label(self.arrival_frame, text="Arrival Time:",
                                      font=("Arial", 12), bg="white")
        self.arrival_label.pack(side="left", padx=5)

        self.arrival_entry = tk.Entry(self.arrival_frame, font=("Arial", 12), width=10)
        self.arrival_entry.pack(side="left", padx=5)
        self.arrival_entry.insert(0, "0")

        # Burst Time Input
        self.burst_frame = tk.Frame(fields_frame, bg="white")
        self.burst_frame.pack(side="left", padx=10)

        self.burst_label = tk.Label(self.burst_frame, text="Burst Time:",
                                    font=("Arial", 12), bg="white")
        self.burst_label.pack(side="left", padx=5)

        self.burst_entry = tk.Entry(self.burst_frame, font=("Arial", 12), width=10)
        self.burst_entry.pack(side="left", padx=5)
        self.burst_entry.insert(0, "")

        # Priority Input (always shown)
        self.priority_frame = tk.Frame(fields_frame, bg="white")
        self.priority_frame.pack(side="left", padx=10)

        self.priority_label = tk.Label(self.priority_frame, text="Priority (1=High):",
                                       font=("Arial", 12), bg="white")
        self.priority_label.pack(side="left", padx=5)

        self.priority_entry = tk.Entry(self.priority_frame, font=("Arial", 12), width=10)
        self.priority_entry.pack(side="left", padx=5)
        self.priority_entry.insert(0, "1")

        # Add Process Button
        self.add_btn_frame = tk.Frame(fields_frame, bg="white")
        self.add_btn_frame.pack(side="left", padx=20)

        add_btn = tk.Button(self.add_btn_frame, text="Add New Process", font=("Arial", 12),
                            bg="#3498db", fg="white", padx=20, pady=5,
                            command=self.add_process)
        add_btn.pack()

        # Initially hide arrival time fields
        self.arrival_frame.pack_forget()

        # Separator
        ttk.Separator(parent, orient='horizontal').pack(fill='x', padx=20, pady=10)

        # Control Buttons Frame
        btn_frame = tk.Frame(parent, bg="white")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Generate Random (4 Processes)", font=("Arial", 12),
                  bg="#3498db", fg="white", padx=20, pady=5,
                  command=self.generate_random).pack(side="left", padx=5)

        tk.Button(btn_frame, text="Clear All", font=("Arial", 12),
                  bg="#e74c3c", fg="white", padx=20, pady=5,
                  command=self.clear_all).pack(side="left", padx=5)

        tk.Button(btn_frame, text="Calculate", font=("Arial", 14, "bold"),
                  bg="#2ecc71", fg="white", padx=30, pady=8,
                  command=self.calculate).pack(side="left", padx=5)

        # Separator
        ttk.Separator(parent, orient='horizontal').pack(fill='x', padx=20, pady=10)

        # Process Table Frame
        table_frame = tk.Frame(parent, bg="white")
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        tk.Label(table_frame, text="Process Table", font=("Arial", 14, "bold"),
                 bg="white").pack(pady=5)

        self.create_input_table(table_frame)

        # Initialize with first process
        self.update_current_process_label()

    def create_input_table(self, parent):
        table_container = tk.Frame(parent, bg="white")
        table_container.pack(fill="both", expand=True)

        # Default: no arrival time => Process, Burst, Priority
        columns = ("Process", "Burst Time", "Priority")
        self.input_tree = ttk.Treeview(table_container, columns=columns, show="headings", height=12)

        for col in columns:
            self.input_tree.heading(col, text=col)
            self.input_tree.column(col, width=120, anchor="center")

        y_scrollbar = ttk.Scrollbar(table_container, orient="vertical", command=self.input_tree.yview)
        x_scrollbar = ttk.Scrollbar(table_container, orient="horizontal", command=self.input_tree.xview)
        self.input_tree.configure(yscrollcommand=y_scrollbar.set, xscrollcommand=x_scrollbar.set)

        self.input_tree.grid(row=0, column=0, sticky="nsew")
        y_scrollbar.grid(row=0, column=1, sticky="ns")
        x_scrollbar.grid(row=1, column=0, sticky="ew")

        table_container.grid_rowconfigure(0, weight=1)
        table_container.grid_columnconfigure(0, weight=1)

    def toggle_arrival_fields(self):
        self.use_arrival_time = self.arrival_var.get()

        if self.use_arrival_time:
            self.arrival_frame.pack(side="left", padx=10, before=self.burst_frame)
            self.update_table_columns(["Process", "Arrival Time", "Burst Time", "Priority"])
        else:
            self.arrival_frame.pack_forget()
            self.update_table_columns(["Process", "Burst Time", "Priority"])

    def update_table_columns(self, columns):
        self.input_tree["columns"] = columns
        for col in columns:
            self.input_tree.heading(col, text=col)
            self.input_tree.column(col, width=120, anchor="center")

        # Clear and re-insert existing processes to match columns
        for item in self.input_tree.get_children():
            self.input_tree.delete(item)

        for p in self.processes:
            if self.use_arrival_time:
                self.input_tree.insert("", "end", values=(p["pid"], p["at"], p["bt"], p["pr"]))
            else:
                self.input_tree.insert("", "end", values=(p["pid"], p["bt"], p["pr"]))

    def add_process(self):
        burst_time = self.burst_entry.get().strip()
        priority = self.priority_entry.get().strip()

        if not burst_time:
            messagebox.showwarning("Warning", "Please enter burst time!")
            return

        try:
            bt = int(burst_time)
            if bt <= 0:
                messagebox.showwarning("Warning", "Burst time must be positive!")
                return
        except ValueError:
            messagebox.showwarning("Warning", "Burst time must be a number!")
            return

        try:
            pr = int(priority)
            if pr <= 0:
                messagebox.showwarning("Warning", "Priority must be a positive integer (1 = highest).")
                return
        except ValueError:
            messagebox.showwarning("Warning", "Priority must be a number!")
            return

        # Arrival time if enabled
        if self.use_arrival_time:
            arrival_time = self.arrival_entry.get().strip() or "0"
            try:
                at = int(arrival_time)
                if at < 0:
                    messagebox.showwarning("Warning", "Arrival time cannot be negative!")
                    return
            except ValueError:
                messagebox.showwarning("Warning", "Arrival time must be a number!")
                return
        else:
            at = 0

        pid = f"P{self.process_counter}"
        self.processes.append({"pid": pid, "at": at, "bt": bt, "pr": pr})

        if self.use_arrival_time:
            self.input_tree.insert("", "end", values=(pid, at, bt, pr))
        else:
            self.input_tree.insert("", "end", values=(pid, bt, pr))

        self.process_counter += 1
        self.update_current_process_label()

        self.burst_entry.delete(0, tk.END)
        self.priority_entry.delete(0, tk.END)
        self.priority_entry.insert(0, "1")
        if self.use_arrival_time:
            self.arrival_entry.delete(0, tk.END)
            self.arrival_entry.insert(0, "0")

        self.burst_entry.focus()

    def update_current_process_label(self):
        self.current_process_label.config(text=f"Process P{self.process_counter}")

    def generate_random(self):
        self.clear_all()

        for i in range(4):
            pid = f"P{i + 1}"
            bt = random.randint(1, 15)
            pr = random.randint(1, 10)  # 1 highest
            if self.use_arrival_time:
                at = random.randint(0, 10)
                self.processes.append({"pid": pid, "at": at, "bt": bt, "pr": pr})
                self.input_tree.insert("", "end", values=(pid, at, bt, pr))
            else:
                self.processes.append({"pid": pid, "at": 0, "bt": bt, "pr": pr})
                self.input_tree.insert("", "end", values=(pid, bt, pr))

        self.process_counter = 5
        self.update_current_process_label()

    def get_processes(self):
        return self.processes.copy()

    def create_output_section(self, parent):
        notebook = ttk.Notebook(parent)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Results Tab
        results_frame = tk.Frame(notebook, bg="white")
        notebook.add(results_frame, text="Results")

        results_table_frame = tk.Frame(results_frame, bg="white")
        results_table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        result_columns = ("Process", "PR", "AT", "BT", "CT", "TAT", "WT", "RT")
        self.result_tree = ttk.Treeview(results_table_frame, columns=result_columns,
                                        show="headings", height=12)
        for col in result_columns:
            self.result_tree.heading(col, text=col)
            self.result_tree.column(col, width=80, anchor="center")

        y_scrollbar = ttk.Scrollbar(results_table_frame, orient="vertical", command=self.result_tree.yview)
        x_scrollbar = ttk.Scrollbar(results_table_frame, orient="horizontal", command=self.result_tree.xview)
        self.result_tree.configure(yscrollcommand=y_scrollbar.set, xscrollcommand=x_scrollbar.set)

        self.result_tree.grid(row=0, column=0, sticky="nsew")
        y_scrollbar.grid(row=0, column=1, sticky="ns")
        x_scrollbar.grid(row=1, column=0, sticky="ew")

        results_table_frame.grid_rowconfigure(0, weight=1)
        results_table_frame.grid_columnconfigure(0, weight=1)

        # Summary
        summary_frame = tk.Frame(results_frame, bg="white")
        summary_frame.pack(fill="x", padx=10, pady=10)

        tk.Label(summary_frame, text="Summary", font=("Arial", 14, "bold"),
                 bg="white").pack(anchor="w", pady=5)

        self.summary_label = tk.Label(summary_frame, text="No data calculated yet.",
                                      font=("Arial", 11), bg="white",
                                      justify="left", anchor="w", wraplength=500)
        self.summary_label.pack(fill="x", pady=5)

        # Gantt Chart Tab
        gantt_frame = tk.Frame(notebook, bg="white")
        notebook.add(gantt_frame, text="Gantt Chart")

        gantt_container = tk.Frame(gantt_frame, bg="white")
        gantt_container.pack(fill="both", expand=True, padx=20, pady=20)

        gantt_canvas_frame = tk.Frame(gantt_container, bg="white")
        gantt_canvas_frame.pack(fill="both", expand=True)

        self.gantt_canvas = tk.Canvas(gantt_canvas_frame, bg="white", highlightthickness=0)
        gantt_scrollbar = ttk.Scrollbar(gantt_canvas_frame, orient="horizontal", command=self.gantt_canvas.xview)
        self.gantt_canvas.configure(xscrollcommand=gantt_scrollbar.set)

        self.gantt_canvas.pack(side="top", fill="both", expand=True)
        gantt_scrollbar.pack(side="bottom", fill="x")

        self.gantt_inner_frame = tk.Frame(self.gantt_canvas, bg="white")
        self.gantt_canvas.create_window((0, 0), window=self.gantt_inner_frame, anchor="nw")

        # Statistics Tab
        stats_frame = tk.Frame(notebook, bg="white")
        notebook.add(stats_frame, text="Statistics")

        tk.Label(stats_frame, text="Statistics", font=("Arial", 14, "bold"),
                 bg="white").pack(pady=10)

        stats_text_frame = tk.Frame(stats_frame, bg="white")
        stats_text_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.stats_text = tk.Text(stats_text_frame, height=15, font=("Arial", 11),
                                  wrap="word", bg="#f8f9fa", relief="flat")
        scrollbar = ttk.Scrollbar(stats_text_frame, orient="vertical", command=self.stats_text.yview)
        self.stats_text.configure(yscrollcommand=scrollbar.set)

        self.stats_text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    # ----------------- Priority Scheduling (Non-Preemptive) -----------------
    def _priority_schedule(self, processes):
        """
        Returns scheduled list + start_times + completion_times using:
        - If arrival time enabled: non-preemptive priority among arrived.
        - Else: sort by (priority, pid).
        Tie-breaking when arrival enabled: (priority, arrival, pid)
        """
        if not processes:
            return [], [], []

        # Make copy
        procs = [dict(p) for p in processes]

        if not self.use_arrival_time:
            procs.sort(key=lambda p: (p["pr"], p["pid"]))
            start_times = []
            completion_times = []
            t = 0
            for p in procs:
                start_times.append(t)
                t += p["bt"]
                completion_times.append(t)
            return procs, start_times, completion_times

        # Arrival-time enabled: simulate time
        procs.sort(key=lambda p: (p["at"], p["pid"]))
        remaining = procs[:]
        scheduled = []
        start_times = []
        completion_times = []

        t = 0
        while remaining:
            # available processes
            available = [p for p in remaining if p["at"] <= t]

            if not available:
                # CPU idle until next arrival
                next_arrival = min(p["at"] for p in remaining)
                start_times.append(t)
                completion_times.append(next_arrival)
                scheduled.append({"pid": "IDLE", "pr": "", "bt": next_arrival - t, "at": t})
                t = next_arrival
                available = [p for p in remaining if p["at"] <= t]

            # pick highest priority (lowest number), then earlier arrival, then pid
            available.sort(key=lambda p: (p["pr"], p["at"], p["pid"]))
            p = available[0]

            start_times.append(t)
            t += p["bt"]
            completion_times.append(t)

            scheduled.append(p)
            remaining.remove(p)

        return scheduled, start_times, completion_times

    def calculate(self):
        processes = self.get_processes()
        if not processes:
            messagebox.showerror("Error", "No processes to calculate! Add some processes first.")
            return

        scheduled, start, ct = self._priority_schedule(processes)
        n = len(scheduled)

        tat = [0] * n
        wt = [0] * n
        rt = [0] * n

        for i in range(n):
            at = scheduled[i]["at"] if self.use_arrival_time else 0
            tat[i] = ct[i] - at
            wt[i] = tat[i] - scheduled[i]["bt"]
            rt[i] = start[i] - at

        # Fill result table
        for item in self.result_tree.get_children():
            self.result_tree.delete(item)

        for i in range(n):
            pid = scheduled[i]["pid"]
            if pid != "IDLE":
                self.result_tree.insert("", "end", values=(
                    pid, scheduled[i]["pr"],
                    scheduled[i]["at"] if self.use_arrival_time else 0,
                    scheduled[i]["bt"], ct[i], tat[i], wt[i], rt[i]
                ))

        avg_wt = sum(wt[i] for i in range(n) if scheduled[i]["pid"] != "IDLE") / len([p for p in scheduled if p["pid"] != "IDLE"])
        avg_tat = sum(tat[i] for i in range(n) if scheduled[i]["pid"] != "IDLE") / len([p for p in scheduled if p["pid"] != "IDLE"])
        avg_rt = sum(rt[i] for i in range(n) if scheduled[i]["pid"] != "IDLE") / len([p for p in scheduled if p["pid"] != "IDLE"])

        summary = f"""SUMMARY:
• Average Waiting Time: {avg_wt:.2f}
• Average Turnaround Time: {avg_tat:.2f}
• Average Response Time: {avg_rt:.2f}
• Total Processes: {len([p for p in scheduled if p["pid"] != "IDLE"])}
• Total Time: {ct[-1]}"""
        self.summary_label.config(text=summary)

        self.draw_gantt_chart(scheduled, start, ct)
        self.show_statistics(scheduled, wt, tat, rt, ct[-1])

    # ----------------- Gantt Chart -----------------
    def draw_gantt_chart(self, processes, start_times, completion_times):
        for widget in self.gantt_inner_frame.winfo_children():
            widget.destroy()

        n = len(processes)
        if n == 0:
            return

        total_time = completion_times[-1]

        header_frame = tk.Frame(self.gantt_inner_frame, bg="white")
        header_frame.pack(pady=(0, 10))

        tk.Label(header_frame, text="Gantt Chart", font=("Arial", 16, "bold"),
                 bg="white").pack()

        bars_frame = tk.Frame(self.gantt_inner_frame, bg="white", relief="solid", bd=1)
        bars_frame.pack(pady=10)

        bar_height = 40
        bar_width = 600

        scale = (bar_width / total_time) if total_time > 0 else 1

        bars_canvas = tk.Canvas(bars_frame, bg="white", height=bar_height + 40,
                                width=bar_width + 20, highlightthickness=0)
        bars_canvas.pack(padx=10, pady=10)

        for i in range(n):
            x1 = start_times[i] * scale
            x2 = completion_times[i] * scale
            y1 = 20
            y2 = y1 + bar_height
            pid = processes[i]["pid"]
            color = self.colors[i % len(self.colors)] if pid != "IDLE" else "#7f8c8d"

            bars_canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black", width=2)
            bar_center_x = (x1 + x2) / 2
            bars_canvas.create_text(bar_center_x, (y1 + y2) / 2,
                                    text=pid,
                                    font=("Arial", 11, "bold"), fill="white")

            bars_canvas.create_text(x1, y2 + 15, text=str(start_times[i]), font=("Arial", 10))
            if i == n - 1:
                bars_canvas.create_text(x2, y2 + 15, text=str(completion_times[i]), font=("Arial", 10))

        self.gantt_inner_frame.update_idletasks()
        self.gantt_canvas.configure(scrollregion=self.gantt_canvas.bbox("all"))

    # ----------------- Statistics -----------------
    def show_statistics(self, processes, wt, tat, rt, total_time):
        n = len([p for p in processes if p["pid"] != "IDLE"])
        total_exec_time = total_time
        if n == 0:
            return

        avg_wt = sum(wt[i] for i in range(len(processes)) if processes[i]["pid"] != "IDLE") / n
        avg_tat = sum(tat[i] for i in range(len(processes)) if processes[i]["pid"] != "IDLE") / n
        avg_rt = sum(rt[i] for i in range(len(processes)) if processes[i]["pid"] != "IDLE") / n
        throughput = n / total_exec_time if total_exec_time > 0 else 0
        cpu_util = (sum(p["bt"] for p in processes if p["pid"] != "IDLE") / total_exec_time) * 100 if total_exec_time > 0 else 0

        stats_text = f"""PRIORITY SCHEDULING STATISTICS (Non-Preemptive)
===========================

Process Count: {n}
Total Execution Time: {total_exec_time}

AVERAGE TIMES:
• Waiting Time: {avg_wt:.2f}
• Turnaround Time: {avg_tat:.2f}
• Response Time: {avg_rt:.2f}

PERFORMANCE METRICS:
• Throughput: {throughput:.3f} processes/unit
• CPU Utilization: {cpu_util:.1f}%

INDIVIDUAL PROCESS WAITING TIMES:"""

        for i in range(len(processes)):
            if processes[i]["pid"] != "IDLE":
                stats_text += f"\n{processes[i]['pid']}: {wt[i]}"

        stats_text += f"\n\nMAX WAITING TIME: {max([wt[i] for i in range(len(processes)) if processes[i]['pid'] != 'IDLE'])}"
        stats_text += f"\nMIN WAITING TIME: {min([wt[i] for i in range(len(processes)) if processes[i]['pid'] != 'IDLE'])}"

        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(1.0, stats_text)

    def clear_all(self):
        self.processes = []
        self.process_counter = 1

        for item in self.input_tree.get_children():
            self.input_tree.delete(item)

        self.burst_entry.delete(0, tk.END)
        self.priority_entry.delete(0, tk.END)
        self.priority_entry.insert(0, "1")
        if self.use_arrival_time:
            self.arrival_entry.delete(0, tk.END)
            self.arrival_entry.insert(0, "0")

        for item in self.result_tree.get_children():
            self.result_tree.delete(item)

        for widget in self.gantt_inner_frame.winfo_children():
            widget.destroy()

        self.summary_label.config(text="No data calculated yet.")
        self.stats_text.delete(1.0, tk.END)
        self.update_current_process_label()

    def go_back(self):
        if self.parent_page:
            for widget in self.root.winfo_children():
                widget.destroy()
            self.parent_page.__init__(self.root, self.parent_page.welcome_page)


if __name__ == "__main__":
    root = tk.Tk()
    app = PrioritySchedulingPage(root)
    root.mainloop()
