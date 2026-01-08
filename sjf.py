import tkinter as tk
from tkinter import ttk, messagebox
import random


class SJFPage:
    def __init__(self, root, parent_page=None):
        self.root = root
        self.root.title("SJF SCHEDULING SIMULATOR")
        self.root.geometry("1300x750")
        self.root.configure(bg="#2c3e50")

        # Process storage and initial setup
        self.processes = []
        self.process_counter = 1
        self.use_arrival_time = False
        self.colors = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12",
                       "#9b59b6", "#1abc9c", "#d35400", "#34495e"]

        self.create_widgets()

        # --- Default Input for Demonstration ---
        self.default_processes = [
            {"pid": "P1", "at": 0, "bt": 8},
            {"pid": "P2", "at": 0, "bt": 12},
            {"pid": "P3", "at": 0, "bt": 6},
            {"pid": "P4", "at": 0, "bt": 15}
        ]
        self.load_default_processes()

    # ---------------- UI ----------------
    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#34495e", height=80)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        tk.Label(header_frame, text="SJF SCHEDULING SIMULATOR",
                 font=("Arial", 24, "bold"), fg="white", bg="#34495e").pack(pady=20)

        main_frame = tk.Frame(self.root, bg="#ecf0f1")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Left Panel (Input)
        left_panel = tk.Frame(main_frame, bg="white", relief="ridge", bd=2)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        self.create_input_section(left_panel)

        # Right Panel (Output)
        right_panel = tk.Frame(main_frame, bg="white", relief="ridge", bd=2)
        right_panel.pack(side="right", fill="both", expand=True, padx=(10, 0))
        self.create_output_section(right_panel)



    def create_input_section(self, parent):
        tk.Label(parent, text="PROCESS INPUT", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        # Options (Arrival Time Checkbox)
        option_frame = tk.Frame(parent, bg="white")
        option_frame.pack(pady=10)
        tk.Label(option_frame, text="Options:", font=("Arial", 12, "bold"), bg="white").pack(side="left", padx=10)
        self.arrival_var = tk.BooleanVar(value=False)
        tk.Checkbutton(option_frame, text="Include Arrival Time",
                       variable=self.arrival_var, font=("Arial", 12),
                       bg="white", command=self.toggle_arrival_fields).pack(side="left", padx=10)

        # Input Frame
        self.input_frame = tk.Frame(parent, bg="white", relief="groove", bd=2)
        self.input_frame.pack(pady=10, padx=20, fill="x")
        self.current_process_label = tk.Label(self.input_frame, text="Process P1",
                                              font=("Arial", 14, "bold"), bg="white")
        self.current_process_label.grid(row=0, column=0, columnspan=3, pady=10)

        fields_frame = tk.Frame(self.input_frame, bg="white")
        fields_frame.grid(row=1, column=0, columnspan=3, pady=10)

        # Arrival time (Initially hidden)
        self.arrival_frame = tk.Frame(fields_frame, bg="white")
        self.arrival_label = tk.Label(self.arrival_frame, text="Arrival Time:", font=("Arial", 12), bg="white")
        self.arrival_label.pack(side="left", padx=5)
        self.arrival_entry = tk.Entry(self.arrival_frame, font=("Arial", 12), width=10)
        self.arrival_entry.pack(side="left", padx=5)
        self.arrival_entry.insert(0, "0")

        # Burst time
        self.burst_frame = tk.Frame(fields_frame, bg="white")
        self.burst_frame.pack(side="left", padx=10)
        self.burst_label = tk.Label(self.burst_frame, text="Burst Time:", font=("Arial", 12), bg="white")
        self.burst_label.pack(side="left", padx=5)
        self.burst_entry = tk.Entry(self.burst_frame, font=("Arial", 12), width=10)
        self.burst_entry.pack(side="left", padx=5)

        # Add button
        add_btn = tk.Button(fields_frame, text="Add New Process", font=("Arial", 12),
                            bg="#3498db", fg="white", padx=20, pady=5, command=self.add_process)
        add_btn.pack(side="left", padx=20)

        self.arrival_frame.pack_forget()

        # Control buttons
        btn_frame = tk.Frame(parent, bg="white")
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Generate Random (4 Processes)", font=("Arial", 12),
                  bg="#3498db", fg="white", padx=20, pady=5, command=self.generate_random).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Clear All", font=("Arial", 12),
                  bg="#e74c3c", fg="white", padx=20, pady=5, command=self.clear_all).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Calculate", font=("Arial", 14, "bold"),
                  bg="#2ecc71", fg="white", padx=30, pady=8, command=self.calculate).pack(side="left", padx=5)

        # Process Table (Input Display)
        table_frame = tk.Frame(parent, bg="white")
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)
        tk.Label(table_frame, text="Process Table", font=("Arial", 14, "bold"), bg="white").pack(pady=5)
        columns = ("Process", "Arrival Time", "Burst Time")
        self.input_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)
        for col in columns:
            self.input_tree.heading(col, text=col)
            self.input_tree.column(col, width=100, anchor="center")
        self.input_tree.pack(fill="both", expand=True)

    def create_output_section(self, parent):
        # Notebook
        notebook = ttk.Notebook(parent)
        notebook.pack(fill="both", expand=True)

        # --- Results Tab ---
        result_frame = tk.Frame(notebook, bg="white")
        notebook.add(result_frame, text="Results")
        columns = ("Process", "AT", "BT", "CT", "TAT", "WT", "RT")
        self.result_tree = ttk.Treeview(result_frame, columns=columns, show="headings", height=10)
        for col in columns:
            self.result_tree.heading(col, text=col)
            self.result_tree.column(col, width=80, anchor="center")
        self.result_tree.pack(fill="x", padx=10, pady=10)
        summary_title = tk.Label(result_frame, text="Summary", font=("Arial", 14, "bold"), bg="white")
        summary_title.pack(pady=(10, 5), anchor="w", padx=10)
        self.summary_label = tk.Label(result_frame, text="SUMMARY:\n• No data calculated yet.", font=("Arial", 12),
                                      bg="white", justify="left")
        self.summary_label.pack(pady=5, anchor="w", padx=10)

        # --- Gantt Chart Tab (Scrollable) ---
        gantt_tab_frame = tk.Frame(notebook, bg="white")
        notebook.add(gantt_tab_frame, text="Gantt Chart")
        tk.Label(gantt_tab_frame, text="Gantt Chart", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        canvas_frame = tk.Frame(gantt_tab_frame)
        canvas_frame.pack(fill="x", padx=10)
        self.gantt_canvas = tk.Canvas(canvas_frame, bg="#ecf0f1", height=100)
        h_scroll = tk.Scrollbar(canvas_frame, orient="horizontal", command=self.gantt_canvas.xview)
        self.gantt_canvas.configure(xscrollcommand=h_scroll.set)
        self.gantt_canvas.pack(side="top", fill="x", expand=True)
        h_scroll.pack(side="bottom", fill="x")

        # Timeline Table
        tk.Label(gantt_tab_frame, text="Process Timeline", font=("Arial", 14, "bold"), bg="white").pack(pady=10)
        timeline_cols = ("Process", "Start Time", "Completion Time", "Duration")
        self.timeline_tree = ttk.Treeview(gantt_tab_frame, columns=timeline_cols, show="headings", height=4)
        for col in timeline_cols:
            self.timeline_tree.heading(col, text=col)
            self.timeline_tree.column(col, width=100, anchor="center")
        self.timeline_tree.pack(fill="x", padx=10, pady=5)

        # --- Statistics Tab ---
        stats_frame = tk.Frame(notebook, bg="white")
        notebook.add(stats_frame, text="Statistics")
        tk.Label(stats_frame, text="SJF SCHEDULING STATISTICS", font=("Arial", 16, "bold"), bg="white").pack(pady=10)
        self.stats_text = tk.Text(stats_frame, height=20, font=("Courier", 12), bd=0, padx=10, pady=10)
        self.stats_text.pack(fill="both", expand=True)

    # ---------------- Input Handling ----------------
    def toggle_arrival_fields(self):
        self.use_arrival_time = self.arrival_var.get()
        if self.use_arrival_time:
            self.arrival_frame.pack(side="left", padx=10, before=self.burst_frame)
        else:
            self.arrival_frame.pack_forget()
        self.clear_all(clear_input_only=True)

    def load_default_processes(self):
        for p in self.default_processes:
            self.processes.append(p)
            self.input_tree.insert("", "end", values=(p["pid"], p["at"], p["bt"]))
            self.process_counter += 1
        self.current_process_label.config(text=f"Process P{self.process_counter}")

    def add_process(self):
        try:
            bt = int(self.burst_entry.get())
            if bt <= 0: raise ValueError
        except:
            messagebox.showwarning("Warning", "Enter valid Burst Time!")
            return

        at = 0
        if self.use_arrival_time:
            try:
                at = int(self.arrival_entry.get())
                if at < 0: raise ValueError
            except:
                messagebox.showwarning("Warning", "Enter valid Arrival Time!")
                return

        pid = f"P{self.process_counter}"
        self.processes.append({"pid": pid, "at": at, "bt": bt})
        self.input_tree.insert("", "end", values=(pid, at, bt))
        self.process_counter += 1
        self.current_process_label.config(text=f"Process P{self.process_counter}")
        self.burst_entry.delete(0, tk.END)
        if self.use_arrival_time:
            self.arrival_entry.delete(0, tk.END)
            self.arrival_entry.insert(0, "0")

    def generate_random(self):
        self.clear_all()
        for i in range(4):
            bt = random.randint(1, 15)
            at = random.randint(0, 10) if self.use_arrival_time else 0
            pid = f"P{i + 1}"
            self.processes.append({"pid": pid, "at": at, "bt": bt})
            self.input_tree.insert("", "end", values=(pid, at, bt))
        self.process_counter = 5
        self.current_process_label.config(text=f"Process P{self.process_counter}")

    def clear_all(self, clear_input_only=False):
        self.processes = []
        self.process_counter = 1
        self.input_tree.delete(*self.input_tree.get_children())
        if not clear_input_only:
            self.result_tree.delete(*self.result_tree.get_children())
            self.timeline_tree.delete(*self.timeline_tree.get_children())
            self.summary_label.config(text="SUMMARY:\n• No data calculated yet.")
            self.stats_text.delete(1.0, tk.END)
            self.gantt_canvas.delete("all")
        self.current_process_label.config(text="Process P1")
        self.burst_entry.delete(0, tk.END)
        if self.use_arrival_time:
            self.arrival_entry.delete(0, tk.END)
            self.arrival_entry.insert(0, "0")

    # ---------------- SJF Calculation ----------------
    def calculate(self):
        if not self.processes:
            messagebox.showerror("Error", "No processes to calculate!")
            return

        current_processes = sorted([p.copy() for p in self.processes], key=lambda x: x["at"])
        n = len(current_processes)
        completed = [False] * n

        ct_map = {}; tat_map = {}; wt_map = {}; rt_map = {}; start_map = {}
        gantt_timeline = []

        time = 0
        executed_count = 0

        while executed_count < n:
            available = [i for i in range(n) if not completed[i] and current_processes[i]["at"] <= time]

            if not available:
                gantt_timeline.append({"pid": "IDLE", "start": time, "end": time + 1})
                time += 1
                continue

            idx = min(available, key=lambda i: (current_processes[i]["bt"], current_processes[i]["pid"]))

            start_time = max(time, current_processes[idx]["at"])
            completion_time = start_time + current_processes[idx]["bt"]
            pid = current_processes[idx]["pid"]

            start_map[pid] = start_time
            ct_map[pid] = completion_time
            tat_map[pid] = completion_time - current_processes[idx]["at"]
            wt_map[pid] = tat_map[pid] - current_processes[idx]["bt"]
            rt_map[pid] = start_time - current_processes[idx]["at"]

            gantt_timeline.append({"pid": pid, "start": start_time, "end": completion_time})

            completed[idx] = True
            time = completion_time
            executed_count += 1

        self.display_results(current_processes, ct_map, tat_map, wt_map, rt_map, start_map, gantt_timeline)

    # ---------------- Display Results ----------------
    def display_results(self, processes, ct_map, tat_map, wt_map, rt_map, start_map, gantt_timeline):
        self.result_tree.delete(*self.result_tree.get_children())
        self.timeline_tree.delete(*self.timeline_tree.get_children())

        total_wt = sum(wt_map.values())
        total_tat = sum(tat_map.values())
        total_rt = sum(rt_map.values())
        n = len(processes)
        avg_wt = total_wt / n
        avg_tat = total_tat / n
        avg_rt = total_rt / n
        total_time = max(ct_map.values())

        sorted_pids = sorted([p["pid"] for p in processes])
        for pid in sorted_pids:
            p_data = next(p for p in processes if p["pid"] == pid)
            self.result_tree.insert("", "end", values=(pid, p_data["at"], p_data["bt"],
                                                       ct_map[pid], tat_map[pid], wt_map[pid], rt_map[pid]))
        self.summary_label.config(text=f"""SUMMARY:
• Average Waiting Time: {avg_wt:.2f}
• Average Turnaround Time: {avg_tat:.2f}
• Average Response Time: {avg_rt:.2f}
• Total Processes: {n}
• Total Time: {total_time}""")

        self.draw_gantt_chart(gantt_timeline, total_time)
        self.show_statistics(processes, wt_map, tat_map, rt_map, total_time)

    # ---------------- Gantt Chart Drawing ----------------
    def draw_gantt_chart(self, gantt_timeline, total_time):
        self.gantt_canvas.delete("all")
        self.timeline_tree.delete(*self.timeline_tree.get_children())
        if not gantt_timeline: return

        bar_height = 40
        y1, y2 = 20, 60
        padding = 10

        min_unit_width = 40
        canvas_width = max(total_time * min_unit_width, 800)
        self.gantt_canvas.config(scrollregion=(0, 0, canvas_width, 100))
        unit_width = canvas_width / total_time

        for i, item in enumerate(gantt_timeline):
            x1 = padding + item["start"] * unit_width
            x2 = padding + item["end"] * unit_width

            if item["pid"] == "IDLE":
                color = "#7f8c8d"
                text_color = "black"
            else:
                color_index = int(item["pid"][1:]) - 1
                color = self.colors[color_index % len(self.colors)]
                text_color = "white"

            self.gantt_canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
            self.gantt_canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=item["pid"], fill=text_color,
                                          font=("Arial", 10, "bold"))
            self.gantt_canvas.create_text(x1, y2 + 15, text=str(item["start"]), anchor="n")
            if i == len(gantt_timeline) - 1:
                self.gantt_canvas.create_text(x2, y2 + 15, text=str(item["end"]), anchor="n")

            self.timeline_tree.insert("", "end", values=(item["pid"], item["start"], item["end"],
                                                         item["end"] - item["start"]))

    # ---------------- Statistics ----------------
    def show_statistics(self, processes, wt_map, tat_map, rt_map, total_time):
        n = len(processes)
        total_burst_time = sum(p["bt"] for p in processes)
        avg_wt = sum(wt_map.values()) / n
        avg_tat = sum(tat_map.values()) / n
        avg_rt = sum(rt_map.values()) / n
        throughput = n / total_time if total_time > 0 else 0
        cpu_util = (total_burst_time / total_time * 100) if total_time > 0 else 0

        stats_output = f"""SJF SCHEDULING STATISTICS
{'-'*30}
Process Count: {n}
Total Execution Time: {total_time}

AVERAGE TIMES:
• Waiting Time: {avg_wt:.2f}
• Turnaround Time: {avg_tat:.2f}
• Response Time: {avg_rt:.2f}

PERFORMANCE METRICS:
• Throughput: {throughput:.3f} processes/unit
• CPU Utilization: {cpu_util:.1f}%

INDIVIDUAL PROCESS WAITING TIMES:
"""
        sorted_pids = sorted(wt_map.keys())
        for pid in sorted_pids:
            stats_output += f"• {pid}: {wt_map[pid]}\n"

        stats_output += f"\nMAX WAITING TIME: {max(wt_map.values())}\nMIN WAITING TIME: {min(wt_map.values())}\n"
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(1.0, stats_output)


# ---------------- Run ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = SJFPage(root)
    root.mainloop()
