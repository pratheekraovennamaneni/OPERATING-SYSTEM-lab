# Multilevel Queue CPU Scheduling

system_queue = []
user_queue = []

n = int(input("Enter number of processes: "))

# Read process details
for i in range(n):
    pid = "P" + str(i + 1)

    print("\nProcess:", pid)
    bt = int(input("Enter Burst Time: "))
    pt = int(input("Enter Type (1-System, 2-User): "))

    if pt == 1:
        system_queue.append([pid, bt, "System"])
    else:
        user_queue.append([pid, bt, "User"])

# System processes have higher priority
ready_queue = system_queue + user_queue

time = 0
total_wt = 0
total_tat = 0

# Display scheduling order
print("\nScheduling Order:")
print(" -> ".join(p[0] for p in ready_queue))

print("\nPID\tType\tBT\tWT\tTAT")

# FCFS scheduling
for process in ready_queue:
    pid, bt, pt = process

    wt = time
    tat = wt + bt

    print(f"{pid}\t{pt}\t{bt}\t{wt}\t{tat}")

    total_wt += wt
    total_tat += tat

    time += bt

# Calculate average times
print("\nAverage Waiting Time:", total_wt / n)
print("Average Turnaround Time:", total_tat / n)
