from flask import Flask, render_template
import psutil
import socket
import os
import configparser
import subprocess

app = Flask(__name__)

# Read config.ini
config = configparser.ConfigParser()
config.read("config.ini")

# Get settings
ip_address = config.get("SETTINGS", "IP", fallback="127.0.0.1")
check_powerpnt = config.getboolean("SETTINGS", "POWERPNT", fallback=False)
check_excel = config.getboolean("SETTINGS", "EXCEL", fallback=False)
check_cpu = config.getboolean("SETTINGS", "CPU", fallback=True)
check_memory = config.getboolean("SETTINGS", "MEMORY", fallback=True)
check_disk = config.getboolean("SETTINGS", "DISK", fallback=True)
check_net = config.getboolean("SETTINGS", "NET", fallback=True)
check_ttl = config.getboolean("SETTINGS", "TTL", fallback=True)

def get_ttl(ip):
    try:
        output = subprocess.check_output(["ping", "-n", "1", ip], universal_newlines=True)
        for line in output.split("\n"):
            if "TTL=" in line:
                ttl = int(line.strip().split("TTL=")[-1])
                return ttl
    except Exception:
        return None

def check_app_running(app_name):
    for proc in psutil.process_iter(['name']):
        if proc.info['name'] and app_name.lower() in proc.info['name'].lower():
            return True
    return False

@app.route("/")
def dashboard():
    hostname = socket.gethostname()

    cpu = psutil.cpu_percent(interval=1) if check_cpu else None
    memory = psutil.virtual_memory().percent if check_memory else None
    disk = psutil.disk_usage('/').percent if check_disk else None
    ttl_value = get_ttl(ip_address) if check_ttl else None

    # Color logic (Only green and red)
    cpu_color = "green" if cpu is not None and cpu < 80 else "red"
    memory_color = "green" if memory is not None and memory < 80 else "red"
    disk_color = "green" if disk is not None and disk < 80 else "red"
    ttl_color = "green" if ttl_value is not None and ttl_value > 30 else "red"

    net_status = "green" if check_net and ttl_value else "red"

# App checks
    sfc_status = "green" if check_powerpnt and check_app_running("POWERPNT.EXE") else "red"
    fl_status = "green" if check_excel and check_app_running("EXCEL.EXE") else "red"


    return render_template("dashboard.html",
        pc_name=hostname,
        ip_address=ip_address,
        cpu=cpu,
        memory=memory,
        disk=disk,
        ttl_value=ttl_value,
        cpu_color=cpu_color,
        memory_color=memory_color,
        disk_color=disk_color,
        ttl_color=ttl_color,
        net_status=net_status,
        sfc_status=sfc_status,
        fl_status=fl_status
    )

if __name__ == "__main__":
    app.run(debug=True)
