from tkinter import Label, Tk
from tkinter import ttk


def create_label(frm, text, column, row):
    try:
        label = Label(
            frm,   
            text=text,
            background="black",
            fg="white",
            font=("Helvetica", 24),
              )
        label.grid(column=column, row=row)
        return label
    except Exception as e:
        print(f"An error occurred: {e}")



def create_button(frm, text, column, row, command=None):
    try:
        if command is None:
            button = ttk.Button(frm, text=text)
        else:
            button = ttk.Button(frm, text=text, command=command) # Invoke the command associated with the button and return its result when clicked
        button.grid(column=column, row=row)
    except Exception as e:
        print(f"An error occurred: {e}")



def create_frame(frm, padding, column, row):
    try:
        frame = ttk.Frame(frm, padding=padding)
        frame.grid(column=column, row=row)
        return frame
    except Exception as e:
        print(f"An error occurred: {e}")



