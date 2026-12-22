import tkinter as tk
import sys
from pathlib import Path
from tkinter import font, ttk
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[2]
sys.path.insert(0, str(SCRIPT_DIR))
sys.path.insert(0, str(PROJECT_ROOT))

from Module1 import create_frame, create_label
from tools import collect_health

def main():
    root = tk.Tk()

    root.title("Dashboard")
    root.geometry("480x480")
    root.resizable(False, False)

    # Frames
    mainfrm = create_frame(root, padding=20, column=0, row=0)
    diskfrm = create_frame(mainfrm, padding=10, column=0, row=2)
    mem_frm = create_frame(mainfrm, padding=10, column=0, row=1)
    cpu_frm = create_frame(mainfrm, padding=10, column=0, row=0)
    cpu_temp_label = create_label(cpu_frm, text="CPU Temperature: Loading...", column=0, row=0)
    cpu_usage_label = create_label(cpu_frm, text="CPU Usage: Loading...", column=0, row=1)
    mem_usage_label = create_label(mem_frm, text="Memory Usage: Loading...", column=0, row=0)
    disk_usage_label = create_label(diskfrm, text="Disk Usage: Loading...", column=0, row=0)

    def refresh_health():
        value = collect_health()
        cpu_temp = "Unavailable" if value["cpu_temp"] is None else f'{value["cpu_temp"]:.1f} C'
        cpu_temp_label.configure(text=f"CPU Temperature: {cpu_temp}")
        cpu_usage_label.configure(text=f'CPU Usage: {value["cpu_usage"]:.1f}%')
        mem_usage_label.configure(text=f'Memory Usage: {value["mem_perc"]:.1f}%')
        disk_usage_label.configure(text=f'Disk Usage: {value["disk_perc"]:.1f}%')
        root.after(5000, refresh_health)

    root.after(0, refresh_health)

    # Config
    root.columnconfigure(0, weight=1)
    root.rowconfigure(1, weight=1)
    root.rowconfigure(0, weight=1)
    root.configure(bg="black")

    style = ttk.Style(root)
    style.configure("TFrame", background="black")
    style.configure("TLabel", background="black", foreground="white", font=("Helvetica", 24))
    

    root.mainloop()

if __name__ == "__main__":
    main()

