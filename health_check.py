### health_check.py
import socket
import psutil
import subprocess
from database import insert_health_data

def is_online():
    try:
        subprocess.check_output(["ping", "-n", "1", "8.8.8.8"], stderr=subprocess.DEVNULL)
        return "Online"
    except:
        return "Offline"

def get_color(usage):
    if usage > 90:
        return "red"
    elif usage > 80:
        return "orange"
    else:
        return "green"

def is_app_running(app_keywords):
    for proc in psutil.process_iter(['name']):
        try:
            if any(keyword.lower() in proc.info['name'].lower() for keyword in app_keywords):
                return True
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
    return False

def get_current_pc_health():
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    net_status = is_online()

    hostname = "Prajjwal"
    ip = "192.168.141.136"  # Optional: Use your IP manually if you want

    chrome_status = "green" if is_app_running(["chrome"]) else "red"
    explorer_status = "green" if is_app_running(["explorer"]) else "red"
    whatsapp_status = "green" if is_app_running(["whatsapp"]) else "red"

    insert_health_data(cpu, memory, disk, net_status)

    return {
        'pc_name': hostname,
        'ip': ip,
        'cpu_color': get_color(cpu),
        'memory_color': get_color(memory),
        'disk_color': get_color(disk),
        'net_color': "red" if net_status == "Online" else "green",
        'chrome_color': chrome_status,
        'explorer_color': explorer_status,
        'whatsapp_color': whatsapp_status
    }