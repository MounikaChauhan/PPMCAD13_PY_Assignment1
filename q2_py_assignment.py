import psutil
import time

# CPU usage threshold (in percentage)
CPU_THRESHOLD = 80  

def monitor_cpu_usage():
    print("Monitoring CPU usage... (Press Ctrl+C to stop)")

    try:
        while True:
            # Get CPU usage percentage
            cpu_usage = psutil.cpu_percent(interval=1)  

            # Check if usage exceeds threshold
            if cpu_usage > CPU_THRESHOLD:
                print(f"Alert! CPU usage exceeds threshold: {cpu_usage}%")
            #else:
            #    print("Current CPU usgae: ",cpu_usage)

            # Small delay before next check
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
    except Exception as e:
        print(f"An error occurred while monitoring CPU: {e}")

if __name__ == "__main__":
    monitor_cpu_usage()
