import tkinter as tk
from tkinter import ttk, messagebox
import random
import importlib


class SRTFPage:
    def __init__(self, root, parent_page=None):
        self.root = root
        self.root.title("SRTF SCHEDULING SIMULATOR (Preemptive SJF)")
        self.root.geometry("1300x750")
        self.root.configure(bg="#2c3e50")

        # Store reference to main page module
        # self.main_page_module = main_page_module

        # Process storage and initial setup
        self.processes = []
        self.process_counter = 1
        self.colors = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12",
                       "#9b59b6", "#1abc9c", "#d35400", "#34495e"]

        self.create_widgets()
        # No default/demo processes now

    # ---------------- UI ----------------
    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#34495e", height=80)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        tk.Label(header_frame, text="SRTF SCHEDULING SIMULATOR (Preemptive SJF)",
                 font=("Arial", 24, "bold"), fg="white", bg="#34495e").pack(pady=10)

        # Back Button
        back_btn = tk.Button(header_frame, text="← Back", font=("Arial", 12, "bold"),
                             bg="#e67e22", fg="white", padx=10, pady=5, command=self.go_back)
        back_btn.place(x=10, y=20)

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

    # ---------------- Back Button Logic ----------------
    def go_back(self):
        if not self.main_page_module:
            # Import dynamically
            try:
                main_module = importlib.import_module("cpu_scheduler_gui")
            except ImportError:
                messagebox.showerror("Error", "cpu_schedular_gui.py not found!")
                return
        else:
            main_module = self.main_page_module

        # Destroy current window
        self.root.destroy()

        # Open MainPage from cpu_schedular_gui.py
        root2 = tk.Tk()
        app = main_module.MainPage(root2)
        root2.mainloop()

    # ---------------- Input Section ----------------
    def create_input_section(self, parent):
        tk.Label(parent, text="PROCESS INPUT", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        self.input_frame = tk.Frame(parent, bg="white", relief="groove", bd=2)
        self.input_frame.pack(pady=10, padx=20, fill="x")
        self.current_process_label = tk.Label(self.input_frame, text="Process P1",
                                              font=("Arial", 14, "bold"), bg="white")
        self.current_process_label.grid(row=0, column=0, columnspan=3, pady=10)

        fields_frame = tk.Frame(self.input_frame, bg="white")
        fields_frame.grid(row=1, column=0, columnspan=3, pady=10)

        # Arrival time
        self.arrival_frame = tk.Frame(fields_frame, bg="white")
        self.arrival_frame.pack(side="left", padx=10)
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

    # ---------------- Output Section ----------------
    def create_output_section(self, parent):
        notebook = ttk.Notebook(parent)
        notebook.pack(fill="both", expand=True)

        # Results Tab
        result_frame = tk.Frame(notebook, bg="white")
        notebook.add(result_frame, text="Results")
        columns = ("Process", "AT", "BT", "CT", "TAT", "WT", "RT")
        self.result_tree = ttk.Treeview(result_frame, columns=columns, show="headings", height=10)
        for col in columns:
            self.result_tree.heading(col, text=col)
            self.result_tree.column(col, width=80, anchor="center")
        self.result_tree.pack(fill="x", padx=10, pady=10)

        # Summary
        summary_title = tk.Label(result_frame, text="Summary", font=("Arial", 14, "bold"), bg="white")
        summary_title.pack(pady=(10, 5), anchor="w", padx=10)
        self.summary_label = tk.Label(result_frame, text="SUMMARY:\n• No data calculated yet.", font=("Arial", 12),
                                      bg="white", justify="left")
        self.summary_label.pack(pady=5, anchor="w", padx=10)

        # Gantt Tab
        gantt_tab_frame = tk.Frame(notebook, bg="white")
        notebook.add(gantt_tab_frame, text="Gantt Chart")
        tk.Label(gantt_tab_frame, text="Gantt Chart",
                 font=("Arial", 16, "bold"), bg="white").pack(pady=10)
        gantt_frame = tk.Frame(gantt_tab_frame, bg="white")
        gantt_frame.pack(fill="x", padx=10)
        self.gantt_scrollbar = tk.Scrollbar(gantt_frame, orient="horizontal")
        self.gantt_scrollbar.pack(side="bottom", fill="x")
        self.gantt_canvas = tk.Canvas(gantt_frame, bg="#ecf0f1", height=120, xscrollcommand=self.gantt_scrollbar.set)
        self.gantt_canvas.pack(side="top", fill="x")
        self.gantt_scrollbar.config(command=self.gantt_canvas.xview)
        tk.Label(gantt_tab_frame, text="Process Timeline",
                 font=("Arial", 14, "bold"), bg="white").pack(pady=10)
        timeline_cols = ("Process", "Start Time", "Completion Time", "Duration")
        self.timeline_tree = ttk.Treeview(gantt_tab_frame, columns=timeline_cols, show="headings", height=4)
        for col in timeline_cols:
            self.timeline_tree.heading(col, text=col)
            self.timeline_tree.column(col, width=120, anchor="center")
        self.timeline_tree.pack(fill="x", padx=10, pady=5)

        # Statistics Tab
        stats_frame = tk.Frame(notebook, bg="white")
        notebook.add(stats_frame, text="Statistics")
        tk.Label(stats_frame, text="SRTF SCHEDULING STATISTICS", font=("Arial", 16, "bold"), bg="white").pack(pady=10)
        self.stats_text = tk.Text(stats_frame, height=20, font=("Courier", 12), bd=0, padx=10, pady=10)
        self.stats_text.pack(fill="both", expand=True)

    # ---------------- Process Functions ----------------
    def add_process(self):
        try:
            bt = int(self.burst_entry.get())
            if bt <= 0: raise ValueError
        except:
            messagebox.showwarning("Warning", "Enter valid Burst Time!")
            return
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
        self.arrival_entry.delete(0, tk.END)
        self.arrival_entry.insert(0, "0")

    def generate_random(self):
        self.clear_all()
        for i in range(4):
            bt = random.randint(1, 15)
            at = random.randint(0, 10)
            pid = f"P{i + 1}"
            self.processes.append({"pid": pid, "at": at, "bt": bt})
            self.input_tree.insert("", "end", values=(pid, at, bt))
        self.process_counter = 5
        self.current_process_label.config(text=f"Process P{self.process_counter}")

    def clear_all(self):
        self.processes = []
        self.process_counter = 1
        self.input_tree.delete(*self.input_tree.get_children())
        self.result_tree.delete(*self.result_tree.get_children())
        self.timeline_tree.delete(*self.timeline_tree.get_children())
        self.summary_label.config(text="SUMMARY:\n• No data calculated yet.")
        self.stats_text.delete(1.0, tk.END)
        self.gantt_canvas.delete("all")
        self.current_process_label.config(text="Process P1")
        self.burst_entry.delete(0, tk.END)
        self.arrival_entry.delete(0, tk.END)
        self.arrival_entry.insert(0, "0")

    # ---------------- Calculation & Display ----------------
    def calculate(self):
        if not self.processes:
            messagebox.showerror("Error", "No processes to calculate!")
            return

        current_processes = sorted([p.copy() for p in self.processes], key=lambda x: x["at"])
        n = len(current_processes)
        rbt = [p["bt"] for p in current_processes]
        ct_map = {p["pid"]: 0 for p in current_processes}
        tat_map = {p["pid"]: 0 for p in current_processes}
        wt_map = {p["pid"]: 0 for p in current_processes}
        rt_map = {p["pid"]: -1 for p in current_processes}

        gantt_timeline = []
        time = 0
        processes_completed = 0
        current_running_idx = -1

        total_time_required = sum(rbt)

        while processes_completed < n and time < 2 * total_time_required + 1:
            min_rbt = float('inf')
            next_process_idx = -1
            for i in range(n):
                if current_processes[i]["at"] <= time and rbt[i] > 0:
                    if rbt[i] < min_rbt:
                        min_rbt = rbt[i]
                        next_process_idx = i
                    elif rbt[i] == min_rbt:
                        if next_process_idx == -1 or current_processes[i]["pid"] < current_processes[next_process_idx]["pid"]:
                            next_process_idx = i

            if next_process_idx == -1:
                next_arrival = float('inf')
                for i in range(n):
                    if rbt[i] > 0 and current_processes[i]["at"] > time:
                        next_arrival = min(next_arrival, current_processes[i]["at"])
                if next_arrival == float('inf'):
                    break
                time = next_arrival
                current_running_idx = -1
                continue

            if next_process_idx != current_running_idx:
                if current_running_idx != -1:
                    last_pid = current_processes[current_running_idx]["pid"]
                    if gantt_timeline and gantt_timeline[-1]["pid"] == last_pid:
                        gantt_timeline[-1]["end"] = time
                current_running_idx = next_process_idx
                current_pid = current_processes[current_running_idx]["pid"]
                if rt_map[current_pid] == -1:
                    rt_map[current_pid] = time - current_processes[current_running_idx]["at"]
                gantt_timeline.append({"pid": current_pid, "start": time, "end": time + 1})

            rbt[current_running_idx] -= 1
            time += 1
            current_pid = current_processes[current_running_idx]["pid"]
            if gantt_timeline and gantt_timeline[-1]["pid"] == current_pid:
                gantt_timeline[-1]["end"] = time

            if rbt[current_running_idx] == 0:
                processes_completed += 1
                completion_time = time
                ct_map[current_pid] = completion_time
                tat_map[current_pid] = completion_time - current_processes[current_running_idx]["at"]
                wt_map[current_pid] = tat_map[current_pid] - current_processes[current_running_idx]["bt"]
                current_running_idx = -1

        # Merge Gantt segments
        final_gantt_timeline = []
        if gantt_timeline:
            current_segment = gantt_timeline[0]
            for i in range(1, len(gantt_timeline)):
                next_segment = gantt_timeline[i]
                if next_segment["pid"] == current_segment["pid"]:
                    current_segment["end"] = next_segment["end"]
                else:
                    final_gantt_timeline.append(current_segment)
                    current_segment = next_segment
            final_gantt_timeline.append(current_segment)

        # Prepare display
        original_processes = [p.copy() for p in self.processes]
        calculated_results = []
        for p_original in original_processes:
            pid = p_original["pid"]
            p_original.update({
                "CT": ct_map[pid],
                "TAT": tat_map[pid],
                "WT": wt_map[pid],
                "RT": rt_map[pid] if rt_map[pid] != -1 else 0
            })
            calculated_results.append(p_original)

        self.display_results(calculated_results, final_gantt_timeline)

    # ---------------- Display Functions ----------------
    def display_results(self, calculated_results, final_gantt_timeline):
        self.result_tree.delete(*self.result_tree.get_children())
        self.timeline_tree.delete(*self.timeline_tree.get_children())

        total_wt = total_tat = total_rt = 0
        sorted_results = sorted(calculated_results, key=lambda x: x["pid"])
        for p_data in sorted_results:
            pid = p_data["pid"]
            self.result_tree.insert("", "end", values=(pid, p_data["at"], p_data["bt"],
                                                       p_data["CT"], p_data["TAT"], p_data["WT"], p_data["RT"]))
            total_wt += p_data["WT"]
            total_tat += p_data["TAT"]
            total_rt += p_data["RT"]

        total_time = final_gantt_timeline[-1]["end"] if final_gantt_timeline else 0
        n = len(calculated_results)
        avg_wt = total_wt / n
        avg_tat = total_tat / n
        avg_rt = total_rt / n

        self.summary_label.config(text=f"""SUMMARY:
• Average Waiting Time: {avg_wt:.2f}
• Average Turnaround Time: {avg_tat:.2f}
• Average Response Time: {avg_rt:.2f}
• Total Processes: {n}
• Total Time: {total_time}""")

        self.draw_gantt_chart(final_gantt_timeline, total_time)
        self.show_statistics(calculated_results, total_time)

    def draw_gantt_chart(self, gantt_timeline, total_time):
        self.gantt_canvas.delete("all")
        self.timeline_tree.delete(*self.timeline_tree.get_children())
        if not gantt_timeline:
            return

        bar_height = 40
        y1, y2 = 20, 60
        padding = 20
        unit_width = 40
        chart_width = padding * 2 + total_time * unit_width
        self.gantt_canvas.config(scrollregion=(0, 0, chart_width, 120))

        for i, seg in enumerate(gantt_timeline):
            x1 = padding + seg["start"] * unit_width
            x2 = padding + seg["end"] * unit_width
            color = self.colors[i % len(self.colors)]
            self.gantt_canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
            self.gantt_canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=seg["pid"], font=("Arial", 12, "bold"))

            self.timeline_tree.insert("", "end", values=(seg["pid"], seg["start"], seg["end"], seg["end"] - seg["start"]))

    def show_statistics(self, results, total_time):
        self.stats_text.delete(1.0, tk.END)
        results_sorted = sorted(results, key=lambda x: x["pid"])
        self.stats_text.insert(tk.END, f"{'PID':<6}{'AT':<6}{'BT':<6}{'CT':<6}{'TAT':<6}{'WT':<6}{'RT':<6}\n")
        self.stats_text.insert(tk.END, "-" * 50 + "\n")
        for p in results_sorted:
            self.stats_text.insert(tk.END, f"{p['pid']:<6}{p['at']:<6}{p['bt']:<6}{p['CT']:<6}{p['TAT']:<6}{p['WT']:<6}{p['RT']:<6}\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = SRTFPage(root)
    root.mainloop()
