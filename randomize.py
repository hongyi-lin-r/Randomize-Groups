import random
import tkinter as tk
from tkinter import messagebox


def get_main_group(group, sep):
    if not sep:
        sep = None
    return group.split(sep)[0].strip()


def valid_match(randomized_group, original_group, sep: str):
    assert len(randomized_group) == len(original_group), "Length of input and output is different."
    for i in range(len(randomized_group)):
        print("\t", randomized_group[i], ":", original_group[i])
        if get_main_group(randomized_group[i], sep) == get_main_group(original_group[i], sep):
            return False
    return True


def controlled_shuffle(input_groups, sep):
    groups = input_groups.copy()
    random.shuffle(groups)
    attempts = 0
    while not valid_match(groups, input_groups, sep):
        print(f"Attempts: {attempts}")
        random.shuffle(groups)
        attempts += 1
        if attempts > 10_000:  # prevent infinite loops
            raise RuntimeError("Unable to find valid shuffle after many attempts.")
    return groups

def run_shuffle():
    # Remove duplicates by set
    raw_lines = input_text.get(1.0, tk.END).strip().splitlines()
    sep = sep_entry.get().strip()
    input_group = sorted([x for x in set(raw_lines) if x])

    if len(raw_lines) != len(input_group):
        messagebox.showinfo(
            "Warning!",
            "Duplicates or empty lines were found and removed."
        )
        input_text.delete(1.0, tk.END)
        input_text.insert(tk.END, "\n".join(input_group))

    try:
        shuffled_group = controlled_shuffle(input_group, sep)
        result = "\n".join(shuffled_group)
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, result)
    except RuntimeError as e:
        messagebox.showerror("Error", str(e))

def copy_to_clipboard():
    result = result_text.get(1.0, tk.END).strip()
    if not result:
        messagebox.showinfo("Info", "No result to copy.")
        return
    window.clipboard_clear()
    window.clipboard_append(result)
    window.update()
    messagebox.showinfo("Copied", "The result has been copied to clipboard.")

def create_window():
    global window, input_text, result_text, sep_entry

    window = tk.Tk()
    window.title("Randomize Groups")
    window.geometry("320x420")

    tk.Label(
        window, 
        text="The Input and Output should be seperated by line."
    ).pack(pady=10)

    # Separator input
    sep_frame = tk.Frame(window)
    sep_frame.pack(pady=5)
    tk.Label(sep_frame, text="Separator: ").pack(side=tk.LEFT)
    sep_entry = tk.Entry(sep_frame, width=5)
    sep_entry.insert(0, "-")
    sep_entry.pack(side=tk.LEFT)
    tk.Label(sep_frame, text='(default is space)').pack(side=tk.LEFT)

    # Frame for input/output columns
    frame = tk.Frame(window)
    frame.pack(pady = 5)

    col_height, col_width = 15, 12

    # Input column
    input_frame = tk.Frame(frame)
    input_frame.pack(side=tk.LEFT, padx=10)
    tk.Label(input_frame, text="Enter Groups").pack(pady=5)
    input_text = tk.Text(input_frame, height=col_height, width=col_width)
    input_text.pack(pady=5)

    # Output column
    output_frame = tk.Frame(frame)
    output_frame.pack(side=tk.LEFT, padx=10)
    tk.Label(output_frame, text="Output Groups").pack(pady=5)
    result_text = tk.Text(output_frame, height=col_height, width=col_width, state=tk.NORMAL)
    result_text.pack(pady=5)

    # Button
    btn_h = 1
    btn_w = 20
    btn_randomize = tk.Button(window, 
                              text="Randomize Groups", 
                              command=run_shuffle,
                              height=btn_h,
                              width=btn_w)
    btn_randomize.pack(pady=3)

    btn_copy = tk.Button(window, 
                         text="Copy Result", 
                         command=copy_to_clipboard,
                         height=btn_h,
                         width=btn_w)
    btn_copy.pack(pady=3)

    window.geometry("300x400")
    window.mainloop()

if __name__ == "__main__":
    create_window()