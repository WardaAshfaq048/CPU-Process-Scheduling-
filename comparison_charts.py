import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class ComparisonCharts:
    @staticmethod
    def create_comparison_chart(algorithms_data, frame):
        fig, axes = plt.subplots(2, 2, figsize=(12, 8))
        fig.suptitle('Scheduling Algorithms Comparison', fontsize=16)

        algorithms = list(algorithms_data.keys())
        metrics = ['avg_waiting', 'avg_turnaround', 'avg_response', 'throughput']
        metric_names = ['Avg Waiting Time', 'Avg Turnaround Time', 'Avg Response Time', 'Throughput']

        for idx, (metric, metric_name) in enumerate(zip(metrics, metric_names)):
            ax = axes[idx // 2, idx % 2]
            values = [algorithms_data[algo][metric] for algo in algorithms]

            bars = ax.bar(algorithms, values, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
            ax.set_title(metric_name)
            ax.set_ylabel('Time' if metric != 'throughput' else 'Processes/Time Unit')
            ax.grid(True, alpha=0.3)

            for bar, value in zip(bars, values):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width() / 2., height,
                        f'{value:.2f}', ha='center', va='bottom')

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)

        return canvas

    @staticmethod
    def create_gantt_chart(process_history, frame, title):
        fig, ax = plt.subplots(figsize=(10, 4))

        colors = plt.cm.tab20(np.linspace(0, 1, len(process_history)))

        y_ticks = []
        y_labels = []

        for i, (process, intervals) in enumerate(process_history.items()):
            for start, end in intervals:
                ax.barh(i, end - start, left=start, height=0.6, color=colors[i % len(colors)])
            y_ticks.append(i)
            y_labels.append(str(process))

        ax.set_yticks(y_ticks)
        ax.set_yticklabels(y_labels)
        ax.set_xlabel('Time')
        ax.set_title(f'Gantt Chart - {title}')
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)

        return canvas