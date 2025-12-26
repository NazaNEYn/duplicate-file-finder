import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

folders_to_skip = ["__pycache__", ".git", "node_modules"]


def find_duplicates():
    folder_path = folder_entry.get()

    if not os.path.isdir(folder_path):
        messagebox.showerror("Invalid Path", "Please select a valid folder.")
        return

    files_dict = {}

    for current_folder, subfolders, files in os.walk(folder_path):

        # Skip unwanted folders
        for folder in subfolders[:]:
            if folder in folders_to_skip:
                subfolders.remove(folder)

        # Process files
        for file in files:
            full_path = os.path.join(current_folder, file)

            if file in files_dict:
                files_dict[file].append(full_path)
            else:
                files_dict[file] = [full_path]

    # Display results
    output_box.delete("1.0", tk.END)

    found = False
    for file_name, paths in files_dict.items():
        if len(paths) > 1:
            found = True
            output_box.insert(tk.END, f"{file_name} ({len(paths)} copies):\n")
            for path in paths:
                output_box.insert(tk.END, f"  - {path}\n")
            output_box.insert(tk.END, "\n")

    if not found:
        output_box.insert(tk.END, "No duplicate files found.")


def browse_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        folder_entry.delete(0, tk.END)
        folder_entry.insert(0, folder_selected)


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Duplicate File Finder")
root.geometry("700x500")

tk.Label(root, text="Select Folder:").pack(pady=5)

folder_entry = tk.Entry(root, width=80)
folder_entry.pack(pady=5)

tk.Button(root, text="Browse", command=browse_folder).pack(pady=5)
tk.Button(root, text="Scan for Duplicates", command=find_duplicates).pack(pady=10)

output_box = scrolledtext.ScrolledText(root, width=85, height=20)
output_box.pack(pady=10)

root.mainloop()
