import copy
from queue import Queue, PriorityQueue
from typing import List
from process import Process


class SchedulingAlgorithms:
    def __init__(self, processes: List[Process],parent_page=None):
        self.processes = copy.deepcopy(processes)
        self.original_processes = copy.deepcopy(processes)

    def reset_processes(self):
        self.processes = copy.deepcopy(self.original_processes)

    def calculate_metrics(self, executed_processes):
        total_waiting = 0
        total_turnaround = 0
        total_response = 0

        for proc in executed_processes:
            proc.turnaround_time = proc.completion_time - proc.arrival_time
            proc.waiting_time = proc.turnaround_time - proc.burst_time
            total_waiting += proc.waiting_time
            total_turnaround += proc.turnaround_time
            if proc.response_time is not None:
                total_response += proc.response_time

        avg_waiting = total_waiting / len(executed_processes)
        avg_turnaround = total_turnaround / len(executed_processes)
        avg_response = total_response / len(executed_processes)

        return {
            'avg_waiting': avg_waiting,
            'avg_turnaround': avg_turnaround,
            'avg_response': avg_response,
            'throughput': len(executed_processes) / executed_processes[-1].completion_time if executed_processes else 0
        }

    def fcfs(self):
        self.reset_processes()
        ready_queue = sorted(self.processes, key=lambda x: x.arrival_time)
        current_time = 0
        executed_processes = []

        while ready_queue:
            process = ready_queue.pop(0)
            if current_time < process.arrival_time:
                current_time = process.arrival_time

            if process.response_time is None:
                process.response_time = current_time - process.arrival_time

            process.start_time = current_time
            current_time += process.burst_time
            process.completion_time = current_time
            executed_processes.append(process)

        return executed_processes, self.calculate_metrics(executed_processes)

    def sjf(self):
        self.reset_processes()
        processes = sorted(self.processes, key=lambda x: x.arrival_time)
        ready_queue = []
        current_time = 0
        executed_processes = []
        i = 0

        while i < len(processes) or ready_queue:
            while i < len(processes) and processes[i].arrival_time <= current_time:
                ready_queue.append(processes[i])
                i += 1

            if not ready_queue:
                current_time = processes[i].arrival_time
                continue

            ready_queue.sort(key=lambda x: x.burst_time)
            process = ready_queue.pop(0)

            if process.response_time is None:
                process.response_time = current_time - process.arrival_time

            process.start_time = current_time
            current_time += process.burst_time
            process.completion_time = current_time
            executed_processes.append(process)

        return executed_processes, self.calculate_metrics(executed_processes)

    def round_robin(self, time_quantum=2):
        self.reset_processes()
        processes = sorted(self.processes, key=lambda x: x.arrival_time)
        ready_queue = Queue()
        current_time = 0
        executed_processes = []
        i = 0

        while i < len(processes) or not ready_queue.empty():
            while i < len(processes) and processes[i].arrival_time <= current_time:
                ready_queue.put(processes[i])
                i += 1

            if ready_queue.empty():
                if i < len(processes):
                    current_time = processes[i].arrival_time
                    ready_queue.put(processes[i])
                    i += 1

            if not ready_queue.empty():
                process = ready_queue.get()

                if process.response_time is None:
                    process.response_time = current_time - process.arrival_time

                if process.remaining_time > time_quantum:
                    if process.start_time is None:
                        process.start_time = current_time
                    process.execution_history.append((current_time, current_time + time_quantum))
                    current_time += time_quantum
                    process.remaining_time -= time_quantum

                    while i < len(processes) and processes[i].arrival_time <= current_time:
                        ready_queue.put(processes[i])
                        i += 1

                    ready_queue.put(process)
                else:
                    if process.start_time is None:
                        process.start_time = current_time
                    process.execution_history.append((current_time, current_time + process.remaining_time))
                    current_time += process.remaining_time
                    process.remaining_time = 0
                    process.completion_time = current_time
                    executed_processes.append(process)

        return executed_processes, self.calculate_metrics(executed_processes)

    def priority_scheduling(self):
        self.reset_processes()
        processes = sorted(self.processes, key=lambda x: x.arrival_time)
        ready_queue = []
        current_time = 0
        executed_processes = []
        i = 0

        while i < len(processes) or ready_queue:
            while i < len(processes) and processes[i].arrival_time <= current_time:
                ready_queue.append(processes[i])
                i += 1

            if not ready_queue:
                current_time = processes[i].arrival_time
                continue

            ready_queue.sort(key=lambda x: x.priority)
            process = ready_queue.pop(0)

            if process.response_time is None:
                process.response_time = current_time - process.arrival_time

            process.start_time = current_time
            current_time += process.burst_time
            process.completion_time = current_time
            executed_processes.append(process)

        return executed_processes, self.calculate_metrics(executed_processes)