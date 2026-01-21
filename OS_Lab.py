class Process:
    def __init__(self, pid, arrival_time, burst_time):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.finish_time = 0
        self.turnaround_time = 0
        self.waiting_time = 0

def get_user_input():
    processes = []
    print("CPU SCHEDULING SIMULATOR (FCFS & SJF)")
    try:
        n = int(input("Enter number of processes: "))
        for i in range(n):
            print(f"Enter details for Process {i+1}:")
            pid = f"P{i+1}" 
            at = int(input("- Arrival Time: "))
            bt = int(input("- Burst Time: "))
            processes.append(Process(pid, at, bt))
        print("[Data entered successfully! Press Enter to calculate...]")
        input()
        return processes
    except ValueError:
        print("Invalid input. Please enter integers only.")
        return []

def calculate_stats(process):
    process.turnaround_time = process.finish_time - process.arrival_time
    process.waiting_time = process.turnaround_time - process.burst_time

def display_results(mode_name, processes, execution_order):
    print(f"\nMode: {mode_name}")
    print(f"Process Execution Order: {'->'.join(execution_order)}")
    
    print(f"{'Process':<10} {'Arrival':<10} {'Burst':<10} {'Finish':<10} {'Turnaround':<12} {'Waiting':<10}")
    
    total_turnaround = 0
    total_waiting = 0
    
   
    display_list = sorted(processes, key=lambda x: int(x.pid[1:]))

    for p in display_list:
        print(f"{p.pid:<10} {p.arrival_time:<10} {p.burst_time:<10} {p.finish_time:<10} {p.turnaround_time:<12} {p.waiting_time:<10}")
        total_turnaround += p.turnaround_time
        total_waiting += p.waiting_time
        
    avg_turnaround = total_turnaround / len(processes)
    avg_waiting = total_waiting / len(processes)
    
    print(f"[{mode_name} Summary]")
    print(f"Average Turnaround Time: {avg_turnaround:.2f}")
    print(f"Average Waiting Time: {avg_waiting:.2f}")
    print("-" * 60)

def fcfs_scheduling(input_processes):
    processes = [Process(p.pid, p.arrival_time, p.burst_time) for p in input_processes]
    
    processes.sort(key=lambda x: x.arrival_time)
    
    current_time = 0
    execution_order = []
    
    for p in processes:
        if current_time < p.arrival_time:
            current_time = p.arrival_time
        current_time += p.burst_time
        p.finish_time = current_time
        calculate_stats(p)
        execution_order.append(p.pid)
        
    display_results("First-Come First-Served (FCFS)", processes, execution_order)

def sjf_scheduling(input_processes):
    processes = [Process(p.pid, p.arrival_time, p.burst_time) for p in input_processes]
    n = len(processes)
    completed = 0
    current_time = 0
    execution_order = []
    
    is_completed = [False] * n
    
    while completed < n:
        idx = -1
        min_burst = float('inf')
        
        found_candidate = False
        
        for i in range(n):
            if (processes[i].arrival_time <= current_time and not is_completed[i]):
                if processes[i].burst_time < min_burst:
                    min_burst = processes[i].burst_time
                    idx = i
                    found_candidate = True
                elif processes[i].burst_time == min_burst:
                    if processes[i].arrival_time < processes[idx].arrival_time:
                        idx = i
                        
        if found_candidate:
            p = processes[idx]
            current_time += p.burst_time
            p.finish_time = current_time
            calculate_stats(p)
            execution_order.append(p.pid)
            
            is_completed[idx] = True
            completed += 1
        else:
            current_time += 1
            
    display_results("Shortest Job First (SJF) - Non Preemptive", processes, execution_order)

if __name__ == "__main__":
    data = get_user_input()
    if data:
        fcfs_scheduling(data)
        sjf_scheduling(data)