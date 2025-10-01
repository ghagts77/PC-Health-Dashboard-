import tkinter as tk
from tkinter import messagebox
import configparser
import pystray
from PIL import Image, ImageDraw
import threading
import sys
import ctypes
from ctypes import wintypes

GWL_EXSTYLE = -20
WS_EX_TOOLWINDOW = 0x00000080
WS_EX_APPWINDOW = 0x00040000

icon = None

def save_config():
    ip = ip_entry.get().strip()
    if not ip:
        messagebox.showerror("Error", "IP address cannot be empty.")
        return

    config = configparser.ConfigParser()
    config['SETTINGS'] = {
        'IP': ip,
        'POWERPNT': str(powerpnt_var.get()),
        'EXCEL': str(excel_var.get()),
        'CPU': str(cpu_var.get()),
        'MEMORY': str(memory_var.get()),
        'DISK': str(disk_var.get()),
        'NET': str(net_var.get()),
        'TTL': str(ttl_var.get())
    }

    with open("config.ini", "w") as configfile:
        config.write(configfile)

    messagebox.showinfo("Saved", "Configuration saved successfully!")
    hide_window()  # Hide after save, back to tray

def create_image():
    image = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.ellipse((16, 16, 48, 48), fill="green")
    return image

def on_open(icon_obj, item):
    icon_obj.visible = False
    root.after(0, show_window)

def on_exit(icon_obj, item):
    icon_obj.stop()
    root.destroy()
    sys.exit()

def start_tray_icon():
    global icon
    if icon is not None:
        return
    image = create_image()
    menu = pystray.Menu(
        pystray.MenuItem("Open", on_open),
        pystray.MenuItem("Exit", on_exit)
    )
    icon = pystray.Icon("PC Configurator", image, "PC Configurator", menu)
    threading.Thread(target=icon.run, daemon=True).start()

def remove_taskbar_icon(window):
    hwnd = wintypes.HWND(ctypes.windll.user32.GetParent(window.winfo_id()))
    ex_style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
    # Remove WS_EX_APPWINDOW, add WS_EX_TOOLWINDOW (hide from taskbar)
    ex_style = (ex_style & ~WS_EX_APPWINDOW) | WS_EX_TOOLWINDOW
    ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, ex_style)

def add_taskbar_icon(window):
    hwnd = wintypes.HWND(ctypes.windll.user32.GetParent(window.winfo_id()))
    ex_style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
    # Add WS_EX_APPWINDOW, remove WS_EX_TOOLWINDOW (show on taskbar)
    ex_style = (ex_style | WS_EX_APPWINDOW) & ~WS_EX_TOOLWINDOW
    ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, ex_style)

def hide_window():
    root.withdraw()
    remove_taskbar_icon(root)
    root.update()  # <-- force update here
    if icon:
        icon.visible = True
    else:
        start_tray_icon()

def show_window():
    root.deiconify()
    add_taskbar_icon(root)
    root.update()  # <-- force update here
    root.after(0, lambda: root.focus_force())
    if icon:
        icon.visible = False



root = tk.Tk()
root.title("PC Monitor Configurator")
root.geometry("400x300")
root.resizable(False, False)

tk.Label(root, text="IP ADDRESS:").pack(pady=5)
ip_entry = tk.Entry(root, width=30)
ip_entry.pack()

checkbox_frame = tk.Frame(root)
checkbox_frame.pack(pady=10)

powerpnt_var = tk.BooleanVar()
excel_var = tk.BooleanVar()
cpu_var = tk.BooleanVar()
memory_var = tk.BooleanVar()
disk_var = tk.BooleanVar()
net_var = tk.BooleanVar()
ttl_var = tk.BooleanVar()

tk.Checkbutton(checkbox_frame, text="POWERPNT", variable=powerpnt_var).grid(row=0, column=0, sticky='w')
tk.Checkbutton(checkbox_frame, text="EXCEL", variable=excel_var).grid(row=0, column=1, sticky='w')
tk.Checkbutton(checkbox_frame, text="CPU", variable=cpu_var).grid(row=1, column=0, sticky='w')
tk.Checkbutton(checkbox_frame, text="MEMORY", variable=memory_var).grid(row=1, column=1, sticky='w')
tk.Checkbutton(checkbox_frame, text="DISK", variable=disk_var).grid(row=2, column=0, sticky='w')
tk.Checkbutton(checkbox_frame, text="NET", variable=net_var).grid(row=2, column=1, sticky='w')
tk.Checkbutton(checkbox_frame, text="TTL", variable=ttl_var).grid(row=3, column=0, sticky='w')

tk.Button(root, text="Save", command=save_config).pack(pady=10)

root.protocol("WM_DELETE_WINDOW", hide_window)  # On window close, hide to tray

hide_window()  # Start hidden in tray
start_tray_icon()

root.mainloop()
