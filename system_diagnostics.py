import psutil
import platform
import datetime
import socket

def get_size(bytes):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024

def print_header(title):
    print("\n" + "=" * 50)
    print(f" {title}")
    print("=" * 50)

def system_info():
    print_header("SYSTEM INFORMATION")
    uname = platform.uname()
    print(f" OS : {uname.system} {uname.release}")
    print(f" Machine : {uname.machine}")
    print(f" Processor : {uname.processor}")
    print(f" Hostname : {socket.gethostname()}")
    print(f" Report Time : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

def cpu_info():
    print_header("CPU USAGE")
    print(f" Physical Cores : {psutil.cpu_count(logical=False)}")
    print(f" Logical Cores : {psutil.cpu_count(logical=True)}")
    print(f" Current Frequency : {psutil.cpu_freq().current:.2f} MHz")
    print(f" Max Frequency : {psutil.cpu_freq().max:.2f} MHz")
    print(f" CPU Usage : {psutil.cpu_percent(interval = 1)}%")
    print("\n Per-Core Usage:")
    for i, pct in enumerate(psutil.cpu_percent(percpu = True, interval=1)):
        bar = "█" * int(pct / 5) + "░" * (20 - int(pct / 5))
        print(f" Core {i+1}  [{bar}] {pct}%")

def memory_info():
    print_header("MEMORY (RAM) USAGE")
    vm = psutil.virtual_memory()
    sw = psutil.swap_memory()
    print(f" Total RAM : {get_size(vm.total)}")
    print(f" Used RAM : {get_size(vm.used)} {vm.percent}%")
    print(f" Available RAM : {get_size(vm.available)} {vm.percent}")
    bar = "█" * int(vm.percent / 5) + "░" * (20 - int(vm.percent / 5))
    print(f" RAM Usage: [{bar}] {vm.percent}%")
    print(f"\n Total Swap : {get_size(sw.total)}")
    print(f" Used Swap : {get_size(sw.used)} {sw.percent}%")
    if sw.percent > 85:
        print("\n WARNING: High RAM Usage Detected!")

def disk_info():
    print_header("DISK USAGE")
    partitions = psutil.disk_partitions()
    for p in partitions:
        try:
            usage = psutil.disk_usage(p.mountpoint)
            print(f" Mount Point : {p.mountpoint}")
            print(f" File System : {p.fstype}")
            print(f" Total Space : {get_size(usage.total)}")
            print(f" Used Space : {get_size(usage.used)} {usage.percent}%")
            print(f" Free Space : {get_size(usage.free)} {100 - usage.percent:.1f}%")
            bar = "█" * int(usage.percent / 5) + "░" * (20 - int(usage.percent / 5))
            print(f" Usage  : [{bar}] {usage.percent}%")
            if usage.percent > 90:
                print(f" WARNING: High Disk Usage Detected!")
        except PermissionError:
            continue

def network_info():
    print_header("NETWORK USAGE")
    net_io = psutil.net_io_counters()
    print(f" Bytes Sent : {get_size(net_io.bytes_sent)}")
    print(f" Bytes Received : {get_size(net_io.bytes_recv)}")
    print(f" Packets Sent : {net_io.packets_sent:,}")
    print(f" Packets Received : {net_io.packets_recv:,}")
    print(f" Errors In : {net_io.errin:,}")
    print(f" Errors Out : {net_io.errout:,}")
    print("\n Network Interfaces:")
    for iface, addrs in psutil.net_if_addrs().items():
        for addr in addrs:
            if str(addr.family) == 'AddressFamily.AF_INET':
                print(f" {iface}: {addr.address}")

def top_processes():
    print_header("TOP RUNNING PROCESSES")
    procs = []
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            procs.append(p.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    procs = sorted(procs, key=lambda x: x["cpu_percent"], reverse=True)
    print(f" {'PID':<8} {'Name':<20} {'CPU%':<8} {'MEM%':<8}")
    print(f" {'---'*8} {'---'*25} {'---'*8} {'---'*8}")
    for p in procs:
        print(f" {p['pid']:<8} {p['name'][:24]:<25} {p['cpu_percent']:<8.1f} {p['memory_percent']:.1f}%")

def health_summary():
    print_header("HEALTH SUMMARY")
    vm = psutil.virtual_memory()
    cpu = psutil.cpu_percent(interval=1)
    disk = psutil.disk_usage('/').percent
    issues = []
    if cpu > 80:
        issues.append(f"High CPU Usage: {cpu}%")
    if vm.percent > 85:
        issues.append(f"High RAM Usage: {vm.percent}%")
    if disk > 90:
        issues.append(f"Low Disk Usage: {disk}% used")
    if issues:
        print("Issues Detected:")
        for i in issues:
            print(f"     - {i}")
    else:
        print(" System is healthy. No critical issues found.")
    print("\n" + "=" * 50)
    print(" Diagnostic Report Complete")
    print("=" * 50 + "\n")

if __name__ == "__main__":
    print("\n SysDiag - System Diagnostics Tool")
    print(" Built by Geetesh")
    system_info()
    cpu_info()
    memory_info()
    disk_info()
    network_info()
    top_processes()
    health_summary()
