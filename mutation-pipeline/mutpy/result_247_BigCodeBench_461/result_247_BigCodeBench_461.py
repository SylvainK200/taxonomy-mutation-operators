def task_func(script_path: str, timeout=10) -> dict:
    import subprocess
    import psutil
    import time
    import os

    # Check if the script path exists
    if not os.path.exists(script_path):
        raise FileNotFoundError(f"The script path {script_path} does not exist.")

    # Initialize CPU and memory usage accumulators
    total_cpu_usage = 0.0
    total_memory_usage = 0

    # Start the subprocess to execute the script
    process = subprocess.Popen(['bash', script_path], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    try:
        # Monitor the process until it completes or the timeout is reached
        start_time = time.time()
        while True:
            # Check if the process has terminated
            if process.poll() is not None:
                break

            # Get the process info using psutil
            try:
                proc = psutil.Process(process.pid)
                # Accumulate CPU usage
                total_cpu_usage += proc.cpu_percent(interval=0.1)
                # Accumulate memory usage (RSS)
                total_memory_usage += proc.memory_info().rss
            except (psutil.NoSuchProcess, psutil.ZombieProcess):
                break

            # Check for timeout
            if time.time() - start_time > timeout:
                process.terminate()
                break

            # Sleep briefly to avoid excessive CPU usage in the monitoring loop
            time.sleep(0.1)

    finally:
        # Ensure the process is terminated
        if process.poll() is None:
            process.terminate()
            process.wait()

    # Return the accumulated CPU and memory usage
    return {
        'CPU Usage': total_cpu_usage,
        'Memory Usage': total_memory_usage
    }

# Example usage:
# resources = task_func('/path/to/script.sh')
# print(resources)