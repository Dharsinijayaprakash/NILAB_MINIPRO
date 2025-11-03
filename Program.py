import subprocess
import platform
import psutil
import time
import matplotlib.pyplot as plt

def run_command(command):
    try:
        output = subprocess.check_output(command, shell=True, text=True)
        return output
    except subprocess.CalledProcessError:
        return "Error executing command."

def ping_host(host):
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = f"ping {param} 4 {host}"
    print(f"\n--- Pinging {host} ---")
    print(run_command(command))

def trace_route(host):
    command = "tracert" if platform.system().lower() == 'windows' else f"traceroute {host}"
    print(f"\n--- Tracing Route to {host} ---")
    print(run_command(command))

def show_connections():
    print("\n--- Active Network Connections ---")
    print(run_command("netstat -an"))

def monitor_network_usage(duration=10):
    print("\n--- Monitoring Network Usage ---")
    bytes_sent_start = psutil.net_io_counters().bytes_sent
    bytes_recv_start = psutil.net_io_counters().bytes_recv
    time.sleep(duration)
    bytes_sent_end = psutil.net_io_counters().bytes_sent
    bytes_recv_end = psutil.net_io_counters().bytes_recv
    sent_rate = (bytes_sent_end - bytes_sent_start) / duration / 1024
    recv_rate = (bytes_recv_end - bytes_recv_start) / duration / 1024
    print(f"Upload Speed: {sent_rate:.2f} KB/s | Download Speed: {recv_rate:.2f} KB/s")
    return sent_rate, recv_rate

# Example execution flow
if __name__ == "__main__":
    ping_host("google.com")
    trace_route("google.com")
    show_connections()
    monitor_network_usage()
