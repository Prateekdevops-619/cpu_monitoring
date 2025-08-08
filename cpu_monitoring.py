import psutil
import time

# Threshold in percentage
THRESHOLD = 80  

def monitor_cpu():
    print("Monitoring CPU usage...\n")
    try:
        while True:
            # Get CPU usage percentage
            usage = psutil.cpu_percent(interval=1)
            
            if usage > THRESHOLD :
                print(f"Alert! CPU usage exceeds threshold: {usage}%")
            
            else:
                 print(f"CPU Usage: {usage}%") 

            # Interval of 1 second
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
    except Exception as e:
        print(f"An error occurred: {e}")


monitor_cpu()
