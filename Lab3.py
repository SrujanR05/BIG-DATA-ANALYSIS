import matplotlib.pyplot as plt
import pandas as pd
# Constants
TOTAL_DATA_TB = 250
SERVER_STORAGE_CAPACITY_TB = 4  # Capacity of each server unit
NUM_SERVERS_TRADITIONAL = 1
NUM_SERVERS_BIG_DATA = 5
# Assume a network speed for calculation: 1 Gbps (common high-speed internet/LAN)
# 1 Gbps = 125 MB/s
SPEED_MB_PER_SEC = 125 
TB_TO_MB = 1024 * 1024
def calculate_time_days(num_servers, total_data_tb, speed_mb_s):
    total_data_mb = total_data_tb * TB_TO_MB
    # Total effective speed = speed per server * number of servers
    effective_speed_mb_s = speed_mb_s * num_servers
    time_seconds = total_data_mb / effective_speed_mb_s
    time_days = time_seconds / (60 * 60 * 24)
    return time_days
# Calculations
days_traditional = calculate_time_days(NUM_SERVERS_TRADITIONAL, TOTAL_DATA_TB, SPEED_MB_PER_SEC)
days_big_data = calculate_time_days(NUM_SERVERS_BIG_DATA, TOTAL_DATA_TB, SPEED_MB_PER_SEC)
# Data for table and plot
data = {
    'Approach': ['Traditional', 'Big Data'],
    'Servers': [NUM_SERVERS_TRADITIONAL, NUM_SERVERS_BIG_DATA],
    'Total Data (TB)': [TOTAL_DATA_TB, TOTAL_DATA_TB],
    'Transfer Time (Days)': [round(days_traditional, 2), round(days_big_data, 2)]
}
df = pd.DataFrame(data)
df.to_csv('transfer_comparison.csv', index=False)
# Plotting
plt.figure(figsize=(10, 6))
bars = plt.bar(df['Approach'], df['Transfer Time (Days)'], color=['red', 'green'])
plt.ylabel('Time Taken (Days)')
plt.title(f'Data Transfer Comparison (250 TB) @ 1Gbps per server')
plt.grid(axis='y', linestyle='--', alpha=0.7)
# Add labels on top of bars
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 0.5, f'{yval} Days', ha='center', va='bottom', fontsize=12, fontweight='bold')
plt.savefig('transfer_comparison_plot.png')
print(df)