import tkinter as tk
from tkinter import ttk, messagebox
import random


class FCFSPage:
    def __init__(self, root, parent_page=None):
        self.root = root
        self.parent_page = parent_page
        self.root.title("FCFS Scheduling")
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
        header_frame = tk.Frame(self.root, bg="#34495e", height=80)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        tk.Label(header_frame, text="FCFS SCHEDULING SIMULATOR",
                 font=("Arial", 24, "bold"), fg="white", bg="#34495e").pack(pady=20)

        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        left_panel = tk.Frame(main_frame, bg="white", relief="ridge", bd=2)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))

        right_panel = tk.Frame(main_frame, bg="white", relief="ridge", bd=2)
        right_panel.pack(side="right", fill="both", expand=True, padx=(10, 0))

        self.create_input_section(left_panel)
        self.create_output_section(right_panel)

        if self.parent_page:
            back_btn = tk.Button(self.root, text="← Back", font=("Arial", 12),
                                 bg="#7f8c8d", fg="white", relief="raised",
                                 command=self.go_back)
            back_btn.place(x=20, y=20)

    def create_input_section(self, parent):
        tk.Label(parent, text="PROCESS INPUT", font=("Arial", 16, "bold"),
                 bg="white").pack(pady=10)

        option_frame = tk.Frame(parent, bg="white")
        option_frame.pack(pady=10)

        tk.Label(option_frame, text="Options:", font=("Arial", 12, "bold"),
                 bg="white").pack(side="left", padx=10)

        self.arrival_var = tk.BooleanVar(value=False)
        arrival_check = tk.Checkbutton(option_frame, text="Include Arrival Time",
                                       variable=self.arrival_var, font=("Arial", 12),
                                       bg="white", command=self.toggle_arrival_fields)
        arrival_check.pack(side="left", padx=10)

        ttk.Separator(parent, orient='horizontal').pack(fill='x', padx=20, pady=5)

        self.input_frame = tk.Frame(parent, bg="white", relief="groove", bd=2)
        self.input_frame.pack(pady=10, padx=20, fill="x")

        self.current_process_label = tk.Label(self.input_frame, text="Process P1",
                                              font=("Arial", 14, "bold"), bg="white")
        self.current_process_label.grid(row=0, column=0, columnspan=3, pady=10)

        fields_frame = tk.Frame(self.input_frame, bg="white")
        fields_frame.grid(row=1, column=0, columnspan=3, pady=10)

        self.arrival_frame = tk.Frame(fields_frame, bg="white")
        self.arrival_frame.pack(side="left", padx=10)

        self.arrival_label = tk.Label(self.arrival_frame, text="Arrival Time:",
                                      font=("Arial", 12), bg="white")
        self.arrival_label.pack(side="left", padx=5)

        self.arrival_entry = tk.Entry(self.arrival_frame, font=("Arial", 12), width=10)
        self.arrival_entry.pack(side="left", padx=5)
        self.arrival_entry.insert(0, "0")

        self.burst_frame = tk.Frame(fields_frame, bg="white")
        self.burst_frame.pack(side="left", padx=10)

        self.burst_label = tk.Label(self.burst_frame, text="Burst Time:",
                                    font=("Arial", 12), bg="white")
        self.burst_label.pack(side="left", padx=5)

        self.burst_entry = tk.Entry(self.burst_frame, font=("Arial", 12), width=10)
        self.burst_entry.pack(side="left", padx=5)
        self.burst_entry.insert(0, "")

        self.add_btn_frame = tk.Frame(fields_frame, bg="white")
        self.add_btn_frame.pack(side="left", padx=20)

        add_btn = tk.Button(self.add_btn_frame, text="Add New Process", font=("Arial", 12),
                            bg="#3498db", fg="white", padx=20, pady=5,
                            command=self.add_process)
        add_btn.pack()

        self.arrival_frame.pack_forget()

        ttk.Separator(parent, orient='horizontal').pack(fill='x', padx=20, pady=10)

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

        ttk.Separator(parent, orient='horizontal').pack(fill='x', padx=20, pady=10)

        table_frame = tk.Frame(parent, bg="white")
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        tk.Label(table_frame, text="Process Table", font=("Arial", 14, "bold"),
                 bg="white").pack(pady=5)

        self.create_input_table(table_frame)
        self.update_current_process_label()

    def create_input_table(self, parent):
        table_container = tk.Frame(parent, bg="white")
        table_container.pack(fill="both", expand=True)

        columns = ("Process", "Burst Time")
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
            self.update_table_columns(["Process", "Arrival Time", "Burst Time"])
        else:
            self.arrival_frame.pack_forget()
            self.update_table_columns(["Process", "Burst Time"])

    def update_table_columns(self, columns):
        for col in self.input_tree["columns"]:
            self.input_tree.heading(col, text="")

        self.input_tree["columns"] = columns
        for i, col in enumerate(columns):
            self.input_tree.heading(f"#{i + 1}", text=col)
            self.input_tree.column(f"#{i + 1}", width=120, anchor="center")

    def add_process(self):
        burst_time = self.burst_entry.get().strip()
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

        if self.use_arrival_time:
            arrival_time = self.arrival_entry.get().strip()
            if not arrival_time:
                arrival_time = "0"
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
        self.processes.append({"pid": pid, "at": at, "bt": bt})

        if self.use_arrival_time:
            self.input_tree.insert("", "end", values=(pid, at, bt))
        else:
            self.input_tree.insert("", "end", values=(pid, bt))

        self.process_counter += 1
        self.update_current_process_label()
        self.burst_entry.delete(0, tk.END)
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
            if self.use_arrival_time:
                at = random.randint(0, 10)
                self.processes.append({"pid": pid, "at": at, "bt": bt})
                self.input_tree.insert("", "end", values=(pid, at, bt))
            else:
                self.processes.append({"pid": pid, "at": 0, "bt": bt})
                self.input_tree.insert("", "end", values=(pid, bt))
        self.process_counter = 5
        self.update_current_process_label()

    def get_processes(self):
        return self.processes.copy()

    def create_output_section(self, parent):
        notebook = ttk.Notebook(parent)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        results_frame = tk.Frame(notebook, bg="white")
        notebook.add(results_frame, text="Results")

        results_table_frame = tk.Frame(results_frame, bg="white")
        results_table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        result_columns = ("Process", "AT", "BT", "CT", "TAT", "WT", "RT")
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

    def calculate(self):
        processes = self.get_processes()
        if not processes:
            messagebox.showerror("Error", "No processes to calculate! Add some processes first.")
            return

        if self.use_arrival_time:
            processes.sort(key=lambda x: (x["at"], int(x["pid"][1:])))
        else:
            processes.sort(key=lambda x: int(x["pid"][1:]))

        n = len(processes)
        ct = [0] * n
        tat = [0] * n
        wt = [0] * n
        rt = [0] * n
        start = [0] * n

        for i in range(n):
            start[i] = processes[i]["at"] if i == 0 else max(processes[i]["at"], ct[i - 1])
            ct[i] = start[i] + processes[i]["bt"]
            tat[i] = ct[i] - processes[i]["at"]
            wt[i] = tat[i] - processes[i]["bt"]
            rt[i] = start[i] - processes[i]["at"]

        for item in self.result_tree.get_children():
            self.result_tree.delete(item)

        for i in range(n):
            self.result_tree.insert("", "end", values=(
                processes[i]["pid"], processes[i]["at"], processes[i]["bt"],
                ct[i], tat[i], wt[i], rt[i]
            ))

        avg_wt = sum(wt) / n
        avg_tat = sum(tat) / n
        avg_rt = sum(rt) / n

        summary = f"""SUMMARY:
• Average Waiting Time: {avg_wt:.2f}
• Average Turnaround Time: {avg_tat:.2f}
• Average Response Time: {avg_rt:.2f}
• Total Processes: {n}
• Total Time: {ct[-1]}"""
        self.summary_label.config(text=summary)
        self.draw_gantt_chart(processes, start, ct)
        self.show_statistics(processes, wt, tat, rt, ct[-1])

    def draw_gantt_chart(self, processes, start_times, completion_times):
        for widget in self.gantt_inner_frame.winfo_children():
            widget.destroy()

        n = len(processes)
        if n == 0:
            return

        total_time = completion_times[-1]
        bar_height = 40
        bar_width = 800
        scale = bar_width / total_time if total_time > 0 else 1

        gantt_canvas = tk.Canvas(self.gantt_inner_frame, bg="white",
                                 height=bar_height + 60, width=bar_width + 20, highlightthickness=0)
        gantt_canvas.pack(padx=10, pady=10)

        for i in range(n):
            # Draw idle if CPU is idle
            if i > 0 and start_times[i] > completion_times[i - 1]:
                idle_x1 = completion_times[i - 1] * scale
                idle_x2 = start_times[i] * scale
                gantt_canvas.create_rectangle(idle_x1, 20, idle_x2, 20 + bar_height,
                                             fill="#95a5a6", outline="black", width=2)
                gantt_canvas.create_text((idle_x1 + idle_x2) / 2, 20 + bar_height / 2,
                                         text="IDLE", font=("Arial", 11, "bold"), fill="white")
                gantt_canvas.create_text(idle_x1, 20 + bar_height + 15,
                                         text=str(completion_times[i - 1]), font=("Arial", 10))

            x1 = start_times[i] * scale
            x2 = completion_times[i] * scale
            color = self.colors[i % len(self.colors)]

            gantt_canvas.create_rectangle(x1, 20, x2, 20 + bar_height,
                                         fill=color, outline="black", width=2)
            gantt_canvas.create_text((x1 + x2) / 2, 20 + bar_height / 2,
                                     text=processes[i]["pid"], font=("Arial", 11, "bold"), fill="white")
            gantt_canvas.create_text(x1, 20 + bar_height + 15, text=str(start_times[i]), font=("Arial", 10))
            if i == n - 1:
                gantt_canvas.create_text(x2, 20 + bar_height + 15, text=str(completion_times[i]), font=("Arial", 10))

        gantt_canvas.create_line(0, 20 + bar_height + 25, bar_width, 20 + bar_height + 25, width=2, fill="black")
        # Create process table below Gantt chart
        table_frame = tk.Frame(self.gantt_inner_frame, bg="white")
        table_frame.pack(pady=20)

        tk.Label(table_frame, text="Process Timeline", font=("Arial", 14, "bold"),
                 bg="white").pack(pady=(0, 10))

        # Create a table using Treeview
        timeline_columns = ("Process", "Start Time", "Completion Time", "Duration")
        timeline_tree = ttk.Treeview(table_frame, columns=timeline_columns,
                                     show="headings", height=n)

        for col in timeline_columns:
            timeline_tree.heading(col, text=col)
            timeline_tree.column(col, width=120, anchor="center")

        # Insert data
        for i in range(n):
            duration = completion_times[i] - start_times[i]
            timeline_tree.insert("", "end", values=(
                processes[i]["pid"],
                start_times[i],
                completion_times[i],
                duration
            ))

        timeline_tree.pack()

        # Update canvas scrollregion
        # self.gantt_inner_frame.update_idletasks()
        # self.gantt_canvas.configure(scrollregion=self.gantt_canvas.bbox("all"))
        self.gantt_inner_frame.update_idletasks()
        self.gantt_canvas.configure(scrollregion=self.gantt_canvas.bbox("all"))


    def show_statistics(self, processes, wt, tat, rt, total_time):
        n = len(processes)
        avg_wt = sum(wt) / n
        avg_tat = sum(tat) / n
        avg_rt = sum(rt) / n
        throughput = n / total_time if total_time > 0 else 0
        cpu_util = (sum(p["bt"] for p in processes) / total_time) * 100 if total_time > 0 else 0

        stats_text = f"""FCFS SCHEDULING STATISTICS
===========================

Process Count: {n}
Total Execution Time: {total_time}

AVERAGE TIMES:
• Waiting Time: {avg_wt:.2f}
• Turnaround Time: {avg_tat:.2f}
• Response Time: {avg_rt:.2f}

PERFORMANCE METRICS:
• Throughput: {throughput:.3f} processes/unit
• CPU Utilization: {cpu_util:.1f}%

INDIVIDUAL PROCESS WAITING TIMES:"""

        for i in range(n):
            stats_text += f"\n{processes[i]['pid']}: {wt[i]}"

        stats_text += f"\n\nMAX WAITING TIME: {max(wt)}"
        stats_text += f"\nMIN WAITING TIME: {min(wt)}"

        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(1.0, stats_text)

    def clear_all(self):
        self.processes = []
        self.process_counter = 1
        for item in self.input_tree.get_children():
            self.input_tree.delete(item)
        self.result_tree.delete(*self.result_tree.get_children())
        self.summary_label.config(text="No data calculated yet.")
        self.stats_text.delete(1.0, tk.END)
        for widget in self.gantt_inner_frame.winfo_children():
            widget.destroy()
        self.update_current_process_label()

    def go_back(self):
        self.root.destroy()


# -------------------- Main Program --------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = FCFSPage(root)
    root.mainloop()
