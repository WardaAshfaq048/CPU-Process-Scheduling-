import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from scheduling_algorithms import SchedulingAlgorithms
from comparison_charts import ComparisonCharts
from process import Process


class SchedulingGUI:
    def __init__(self, root,parent_page=None):
        self.parent_page = parent_page
        self.root = root
        self.root.title("Process Scheduling Simulator")
        self.root.geometry("1400x900")

        self.processes = []
        self.process_counter = 1

        self.setup_ui()

    def setup_ui(self):
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Tab 1: Input Processes
        self.input_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.input_frame, text="Input Processes")
        self.create_input_tab()

        # Tab 2: Comparison Results
        self.results_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.results_frame, text="Comparison Results")

        # Tab 3: Individual Algorithms
        self.individual_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.individual_frame, text="Individual Algorithms")

        # Tab 4: Gantt Charts
        self.gantt_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.gantt_frame, text="Gantt Charts")

    def create_input_tab(self):
        # Process input controls
        input_control_frame = ttk.Frame(self.input_frame)
        input_control_frame.pack(fill='x', padx=10, pady=10)

        ttk.Label(input_control_frame, text="Arrival Time:").grid(row=0, column=0, padx=5, pady=5)
        self.arrival_entry = ttk.Entry(input_control_frame, width=10)
        self.arrival_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(input_control_frame, text="Burst Time:").grid(row=0, column=2, padx=5, pady=5)
        self.burst_entry = ttk.Entry(input_control_frame, width=10)
        self.burst_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(input_control_frame, text="Priority:").grid(row=0, column=4, padx=5, pady=5)
        self.priority_entry = ttk.Entry(input_control_frame, width=10)
        self.priority_entry.grid(row=0, column=5, padx=5, pady=5)

        ttk.Button(input_control_frame, text="Add Process",
                   command=self.add_process).grid(row=0, column=6, padx=10, pady=5)

        ttk.Button(input_control_frame, text="Generate Random Processes",
                   command=self.generate_random_processes).grid(row=0, column=7, padx=10, pady=5)

        # Processes list
        list_frame = ttk.Frame(self.input_frame)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)

        columns = ('PID', 'Arrival', 'Burst', 'Priority')
        self.process_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=10)

        for col in columns:
            self.process_tree.heading(col, text=col)
            self.process_tree.column(col, width=100)

        self.process_tree.pack(fill='both', expand=True)

        # Buttons frame
        button_frame = ttk.Frame(self.input_frame)
        button_frame.pack(fill='x', padx=10, pady=10)

        ttk.Button(button_frame, text="Clear All",
                   command=self.clear_all).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Run Comparison",
                   command=self.run_comparison).pack(side='right', padx=5)

        # Display area
        self.process_display = scrolledtext.ScrolledText(self.input_frame, height=10)
        self.process_display.pack(fill='both', expand=True, padx=10, pady=10)

    def add_process(self):
        try:
            arrival = int(self.arrival_entry.get())
            burst = int(self.burst_entry.get())
            priority = int(self.priority_entry.get())

            if burst <= 0:
                messagebox.showerror("Error", "Burst time must be positive")
                return

            process = Process(self.process_counter, arrival, burst, priority)
            self.processes.append(process)

            self.process_tree.insert('', 'end', values=(f"P{self.process_counter}", arrival, burst, priority))
            self.process_display.insert('end',
                                        f"P{self.process_counter}: Arrival={arrival}, Burst={burst}, Priority={priority}\n")

            self.process_counter += 1
            self.arrival_entry.delete(0, 'end')
            self.burst_entry.delete(0, 'end')
            self.priority_entry.delete(0, 'end')

        except ValueError:
            messagebox.showerror("Error", "Please enter valid integers")

    def generate_random_processes(self):
        import random
        self.clear_all()

        num_processes = random.randint(5, 8)
        for i in range(num_processes):
            arrival = random.randint(0, 10)
            burst = random.randint(1, 10)
            priority = random.randint(1, 5)

            process = Process(i + 1, arrival, burst, priority)
            self.processes.append(process)

            self.process_tree.insert('', 'end', values=(f"P{i + 1}", arrival, burst, priority))
            self.process_display.insert('end', f"P{i + 1}: Arrival={arrival}, Burst={burst}, Priority={priority}\n")

        self.process_counter = num_processes + 1

    def clear_all(self):
        self.processes.clear()
        for item in self.process_tree.get_children():
            self.process_tree.delete(item)
        self.process_display.delete(1.0, 'end')
        self.process_counter = 1

    def run_comparison(self):
        if not self.processes:
            messagebox.showerror("Error", "Please add some processes first")
            return

        # Clear previous results
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        for widget in self.individual_frame.winfo_children():
            widget.destroy()
        for widget in self.gantt_frame.winfo_children():
            widget.destroy()

        # Create scheduler
        scheduler = SchedulingAlgorithms(self.processes)

        # Run all algorithms
        results = {}
        algorithms = {
            'FCFS': scheduler.fcfs,
            'SJF': scheduler.sjf,
            'Round Robin': lambda: scheduler.round_robin(time_quantum=2),
            'Priority': scheduler.priority_scheduling
        }

        # Store gantt chart data
        gantt_data = {}

        for algo_name, algo_func in algorithms.items():
            executed_processes, metrics = algo_func()
            results[algo_name] = metrics

            # Prepare gantt chart data
            process_history = {}
            for proc in executed_processes:
                if algo_name == 'Round Robin':
                    intervals = proc.execution_history
                else:
                    intervals = [(proc.start_time, proc.completion_time)]
                process_history[proc] = intervals

            gantt_data[algo_name] = process_history

        # Display comparison results
        self.show_comparison_results(results)

        # Display individual algorithm results
        self.show_individual_results(results)

        # Display gantt charts
        self.show_gantt_charts(gantt_data)

        # Switch to results tab
        self.notebook.select(1)

    def show_comparison_results(self, results):
        # Create comparison chart
        ComparisonCharts.create_comparison_chart(results, self.results_frame)

    def show_individual_results(self, results):
        # Create tabs for each algorithm
        algo_notebook = ttk.Notebook(self.individual_frame)
        algo_notebook.pack(fill='both', expand=True, padx=10, pady=10)

        for algo_name, metrics in results.items():
            frame = ttk.Frame(algo_notebook)
            algo_notebook.add(frame, text=algo_name)

            # Create table
            tree = ttk.Treeview(frame, columns=('Metric', 'Value'), show='headings', height=5)
            tree.heading('Metric', text='Metric')
            tree.heading('Value', text='Value')
            tree.column('Metric', width=200)
            tree.column('Value', width=150)

            for metric_name, value in metrics.items():
                metric_display = metric_name.replace('_', ' ').title()
                tree.insert('', 'end', values=(metric_display, f"{value:.4f}"))

            tree.pack(fill='both', expand=True, padx=10, pady=10)

    def show_gantt_charts(self, gantt_data):
        gantt_notebook = ttk.Notebook(self.gantt_frame)
        gantt_notebook.pack(fill='both', expand=True, padx=10, pady=10)

        for algo_name, process_history in gantt_data.items():
            frame = ttk.Frame(gantt_notebook)
            gantt_notebook.add(frame, text=algo_name)

            ComparisonCharts.create_gantt_chart(process_history, frame, algo_name)