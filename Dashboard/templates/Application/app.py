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
    value = collect_health()
    
    mainfrm = create_frame(root, padding=20, column=0, row=0)
    diskfrm = create_frame(mainfrm, padding=10, column=0, row=2)
    mem_frm = create_frame(mainfrm, padding=10, column=0, row=1)
    cpu_frm = create_frame(mainfrm, padding=10, column=0, row=0)
    create_label(cpu_frm, text="CPU Temperature: "+ str(value["cpu_temp"]), column=0, row=0)
    create_label(cpu_frm, text="CPU Usage: "+ str(value["cpu_usage"]), column=0, row=1)
    create_label(mem_frm, text="Memory Usage: "+ str(value["mem_perc"]), column=0, row=0)
    create_label(diskfrm, text="Disk Usage: "+ str(value["disk_perc"]), column=0, row=0)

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

